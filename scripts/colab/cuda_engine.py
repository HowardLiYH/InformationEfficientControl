"""GPU inference boundary. CEM draws, top-k, elite updates and PushT stay on CPU."""
import numpy as np
import torch
import engine
import runtime
from pusht_runtime import HistoryCostEvaluator, effective, load_graph, load_model, transform
from prior import FrozenPrior


def restore_reference_action_precision():
    """Emulate NumPy 1.x scalar promotion after the source float32 action scaling."""
    from pymunk.vec2d import Vec2d
    if int(np.__version__.split(".")[0]) < 2:
        return
    source_add = Vec2d.__add__
    def add(self, other):
        if isinstance(other, np.ndarray) and other.dtype == np.float32:
            other = other.astype(np.float64)
        return source_add(self, other)
    Vec2d.__add__ = add


class GPUCost:
    def __init__(self, model, graph, clock):
        self.graph = graph
        self.objective = graph
        self.impl = HistoryCostEvaluator(model, graph)
        self.clock = clock

    def get_cost(self, info, actions):
        # Each CEM population shares observed pixels. Transfer the single observation.
        if "_cuda" not in info:
            info["_cuda"] = {k: v[:, :1].cuda().expand(*v.shape) for k, v in info.items()}
        device_info = info["_cuda"]
        self.impl.objective = self.objective
        def run():
            a = torch.from_numpy(effective(actions.numpy())).cuda()
            cost = self.impl.get_cost(device_info, a)
            predicted = device_info["predicted_emb"].cpu()
            self.last = predicted[0, :, -1].numpy().copy()
            info["predicted_emb"] = predicted
            return cost.cpu()
        return self.clock(run)


class GPUPrior(FrozenPrior):
    def encode(self, image):
        t = transform(image[None]).cuda()
        return self.model.projector(self.model.encoder(t, interpolate_pos_encoding=True).last_hidden_state[:, 0]).cpu()


class GPUEngine(engine.Engine):
    def __init__(self):
        restore_reference_action_precision()
        self.gpu_seconds = 0.
        self.model = load_model().cuda()
        self.ngc = load_graph().cuda()
        self.cost = GPUCost(self.model, self.ngc, self.timed)
        self.prior = GPUPrior(self.model)
        prior_encode = self.prior.encode
        self.prior.encode = lambda image: self.timed(lambda: prior_encode(image))
        # Preserve the CPU interface expected by the frozen physical evaluators.
        engine.encode = runtime.encode = self.encode_images
        engine.ngc_scores = runtime.ngc_scores = self.graph_scores

    def timed(self, fn):
        start, end = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
        start.record()
        result = fn()
        end.record()
        end.synchronize()
        self.gpu_seconds += start.elapsed_time(end)/1000
        return result

    def encode_images(self, model, images):
        def run():
            return np.concatenate([model.encode({"pixels": transform(np.asarray(images[i:i+16]))[:, None].cuda()})["emb"][:, 0].cpu().numpy()
                                   for i in range(0, len(images), 16)])
        return self.timed(run)

    def graph_scores(self, graph, z, goal):
        def run():
            return graph({"predicted_emb": torch.as_tensor(z, device="cuda")[None, :, None],
                          "goal_emb": torch.as_tensor(goal, device="cuda")[None, None]}).cpu().numpy()[0]
        return self.timed(run)
