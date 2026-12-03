"""Draw the first population of the frozen D0 development U/442 CEM query."""
import os
import sys
import time
start=time.process_time()
import numpy as np
import torch
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
g=torch.Generator().manual_seed(442)
plans=torch.randn(1,300,5,10,generator=g)
plans[:,0]=0
np.savez_compressed(sys.argv[1],plans=plans.numpy(),rng_after=g.get_state().numpy())
print(time.process_time()-start)
