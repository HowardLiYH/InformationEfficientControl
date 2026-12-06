# InformationEfficientControl — Ground-up tutorial

Yuhao Li · Michael (Kokoro am_michael) · 50:45 · 10 chapters · 1080p / 30 fps

An illustrated walkthrough of the completed study. Worked examples and schematic diagrams are explicitly distinguished from saved experimental evidence. No new experiments were run for this production.

Captions use measured sentence boundaries; balanced phrase chunks inside long sentences use proportional text timing rather than forced word alignment. The video includes burned captions and a selectable English subtitle track, with matching SRT and WebVTT files.

## Chapters

- 0:00 — [The question: can the controller still finish?](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-01.mp4)
- 2:57 — [Construct the task and define success](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-02.mp4)
- 8:12 — [From pixels to a latent planning score](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-03.mp4)
- 13:19 — [Search, guidance and repeated replanning](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-04.mp4)
- 18:49 — [Define policy-conditioned continuation value](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-05.mp4)
- 24:21 — [Design the two-bank comparison](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-06.mp4)
- 28:01 — [Selection bias and uncertainty, step by step](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-07.mp4)
- 34:58 — [Reconstruct the measured results](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-08.mp4)
- 40:41 — [Interpret controls, resource costs and limitations](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-09.mp4)
- 45:32 — [Connect the mathematics to control-oriented world models](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-10.mp4)

## 1. The question: can the controller still finish?

Source: Final paper: scientific question and discussion

### 0:00 — A good-looking endpoint is only the beginning

Worked illustration • not a new physical experiment

$$
\text{predict}\ \longrightarrow\ \text{act}\ \longrightarrow\ \text{observe again}
$$

Welcome to Information Efficient Control, a ground-up walkthrough of Yuhao Li’s completed study. Imagine pushing a T-shaped block toward a target. One push brings the block closer but leaves the pusher on an awkward side. Another makes less immediate progress but allows a useful next contact. Which action is better depends on what the controller can do afterward.

$$
\text{terminal similarity}\quad\text{versus}\quad\text{remaining-task success}
$$

The main question is whether a planner’s score at the end of a short imagined sequence agrees with the chance of completing the remaining task. We will build every object carefully: the simulated task, the latent model, the search, the continuation experiment, and the uncertainty. The diagrams are explanatory schematics. They are not newly generated robot or simulator trials.

### 0:59 — What this project actually contributes

Worked illustration • not a new physical experiment

$$
\text{frozen model}+\text{existing planners}+\text{paired assessment}
$$

The final research contribution is an empirical diagnosis using an existing frozen world model and established planning components. It is not a newly trained world model or a validated superior controller. Keeping these components fixed makes a more focused question possible: what consequence follows from changing one decision at the same physical context?

$$
\text{observed gains}\ \not\Rightarrow\ \text{reliable average benefit}
$$

The completed study found useful alternative actions in several contexts. Its average continuation-selector improvement remained statistically inconclusive. That is part of the story, not a footnote. We will reconstruct the positive point estimate and its interval so that you can see why those two statements are consistent.

### 1:53 — The research map and its precedents

Worked illustration • not a new physical experiment

$$
\text{LeWM}\to\text{NGC}\to\text{PRISM}\to\text{continuation study}
$$

LeWorldModel supplies the visual encoder and predictive dynamics. Neighborhood Graph Cost supplies a geometric way to score terminal embeddings. PRISM supplies the released action prior used to initialize guided search. The present project adapts those published components and asks a separate question about later task completion. It does not claim to have invented any of these components.

$$
\text{MPC}\quad\text{rollout}\quad\text{reachability}\quad\text{value equivalence}
$$

Model predictive control, rollout methods, probabilistic reachability, and value equivalence provide the conceptual foundations. They explain why the continuation policy and decision objective matter. Their general theory does not automatically certify this particular learned model or this experiment. The transcript links the exact research snapshot, code, papers, and existing mathematical audit.


## 2. Construct the task and define success

Source: Final methods; continuation_study/inputs.py; pusht_runtime.py

### 2:57 — State, image and action are different objects

Worked illustration • not a new physical experiment

$$
x_t\xrightarrow{\mathrm{render}}o_t,\qquad u_t\in[-1,1]^2
$$

The physical simulator has a state x at native time t. It renders an image o that the controller can observe. A native action u contains two bounded command coordinates. The model’s input image is not the physical state itself. Contact, motion history, and the simulator’s internal state matter when we restore a counterfactual.

$$
s_t=(p_x,p_y,b_x,b_y,\theta)\in\mathbb R^5
$$

For evaluation, the visible pose summary contains the pusher’s two coordinates, the block’s two coordinates, and the block angle. This five-number summary is useful for defining the native success test. Do not confuse it with every internal variable needed for exact physical restoration, or with the much larger learned latent vector.

### 3:52 — Where the experimental examples come from

Worked illustration • not a new physical experiment

$$
\text{source episode}:\quad o_j\longrightarrow o_{j+100}
$$

These are not independent Gaussian regression examples like the synthetic Learning Allocation benchmark. Tasks come from the released Push T trajectory data. The published construction pairs a starting observation with a goal observation one hundred native actions later in the same source episode. The goal is the target configuration represented by that image.

$$
\text{start}=j,\quad\text{goal}=j+100,\quad T=200
$$

The demonstration offset defines the start and goal pair. It is not the controller’s planning horizon and not its evaluation deadline. The controller gets up to two hundred native actions to reach the goal. Extended sources use a predeclared random choice among starts that pass the same nontrivial-task eligibility test.

$$
\text{goal image is allowed; future demonstration commands are not}
$$

The planner may receive the goal image, because this is a goal-conditioned task. It does not receive the demonstrated future action sequence as an answer. The encoder, graph, normalization and prior have historical training exposure. Separating evaluation source roles here does not certify that the released checkpoints never encountered these source trajectories.

### 5:14 — Position discrepancy: calculate all four coordinates

Worked illustration • not a new physical experiment

$$
p=(p_x,p_y,b_x,b_y),\qquad d_p=\|p-p_g\|_2
$$

The native position discrepancy combines four coordinates: two for the pusher and two for the block. Subtract their corresponding goal coordinates, square each difference, add, then take the square root. Measuring only the block center would be a different success definition.

$$
p-p_g=(3,4,0,0)\quad\Rightarrow\quad d_p=\sqrt{9+16}=5
$$

For a small numerical example, suppose the pusher is displaced by three and four pixels, while the block center matches its goal. The four-coordinate Euclidean discrepancy is five pixels. Dividing by the twenty-pixel threshold gives one quarter. The position part passes, but we must also check orientation.

### 6:01 — Angles wrap, and both thresholds must pass

Worked illustration • not a new physical experiment

$$
d_\theta=|((\theta-\theta_g+\pi)\bmod 2\pi)-\pi|
$$

Angles live on a circle. An angle of one hundred seventy-nine degrees and a goal of negative one hundred seventy-nine degrees differ by two degrees around the shorter arc, not three hundred fifty-eight. The wrapped subtraction maps the signed difference into the interval from negative pi to pi, and the absolute value gives its magnitude.

$$
m=\max\left(\frac{d_p}{20},\frac{d_\theta}{\pi/9}\right),\qquad\text{hit iff }m<1
$$

The angle threshold is pi over nine radians, or twenty degrees. The normalized margin is the larger of the position and angle ratios. A strict margin below one means both tests pass at the same native step. A position ratio below one at one time and an angle ratio below one at another time do not establish a hit.

$$
d_p=5,\quad d_\theta=10^\circ:\quad m=\max(0.25,0.5)=0.5
$$

With our five-pixel position discrepancy and a ten-degree angle error, the margin is one half and the task succeeds. An exactly twenty-degree error gives margin one and fails the strict test. This boundary matters when matching the mathematical explanation to the code.

### 7:16 — Four clocks that must not be conflated

Worked illustration • not a new physical experiment

$$
\underbrace{100}_{\text{data offset}}\quad\underbrace{25}_{\text{lookahead}}\quad\underbrace{50}_{\text{intervention}}\quad\underbrace{200}_{\text{deadline}}
$$

There are four important clocks. One hundred actions separate the source start and goal images. A standard search imagines twenty-five native actions. The main intervention is placed after fifty actions of the reference controller. Two hundred actions is the total episode deadline. These quantities play different roles.

$$
t=50:\quad 200-50=150\text{ actions remain}
$$

At the intervention context, one hundred fifty actions remain. A fixed twenty-five-action prefix normally leaves one hundred twenty-five afterward. If the task succeeds during the prefix, the first-hit event has already occurred and no further planning is required. That absorption rule will later explain an important difference between immediate and subsequent success.


## 3. From pixels to a latent planning score

Source: Frozen LeWM; NGC; scripts/dac1/verify.py

### 8:12 — Encode the observation, then predict a consequence

Worked illustration • not a new physical experiment

$$
z_t=e_\theta(o_t)\in\mathbb R^{192},\qquad z_g=e_\theta(o_g)
$$

The released visual encoder converts an image into a vector of one hundred ninety-two numbers. This is the latent representation z. The goal image passes through the same encoder. A coordinate of z is a learned feature; it is not automatically an x position, an angle, or a human-interpretable physical quantity.

$$
\widehat z_{t+H}=F_\phi(h_t,a)
$$

The frozen predictive model uses the permitted observation and action history h, together with a proposed action sequence a, to imagine a future representation. This notation abbreviates the model’s history-conditioned rollout. We are not assuming a memoryless physical law on a single image embedding.

$$
\widehat z_{t+H}\quad\text{and}\quad e_\theta(o_{t+H})
$$

A predicted terminal embedding and the encoding of an actually observed terminal image are different objects. Their discrepancy can expose prediction error. Even if they agree, we still need a scoring rule that makes useful decisions. The tutorial uses the frozen model conceptually; it does not retrain or rerun it.

### 9:28 — Distance in a representation is a design choice

Worked illustration • not a new physical experiment

$$
\widehat z=(1,2),\quad z_g=(4,6)
$$

Use a two-coordinate illustration so that the arithmetic is visible. The model’s prediction is one, two, and the goal is four, six. This example is not a real latent extracted from the study. Subtracting gives negative three, negative four.

$$
\|\widehat z-z_g\|_2=\sqrt{3^2+4^2}=5,\qquad\|\widehat z-z_g\|_2^2=25
$$

Euclidean distance is five. Squared Euclidean distance is twenty-five. They give the same ordering on a fixed set because squaring is increasing for nonnegative numbers, but their scales differ. Neither number is automatically a number of actions to success or a probability of completion.

### 10:13 — Why a neighborhood graph changes the geometry

Worked illustration • not a new physical experiment

$$
v_i=e_\theta(o_i),\qquad w_{ij}=\|v_i-v_j\|_2
$$

The neighborhood graph stores encoded observations as nodes. Nearby mutually connected nodes have edges weighted by Euclidean length. The cost follows short local connections through this graph rather than always drawing a straight line across the ambient latent space. The curved diagram illustrates the idea; it is not a measured embedding of Push T.

$$
D_{ij}=\min_{\text{graph paths }i\rightsquigarrow j}\sum w_{kl}
$$

D is the shortest total edge length between two graph nodes. A path with edge lengths two, three and one has total length six. If another valid path costs eight, the shortest-path routine chooses six. A graph edge records geometric proximity, not a demonstrated physically executable transition.

### 11:06 — Calculate a complete graph-based score

Worked illustration • not a new physical experiment

$$
C(q,g)=\min_{i\in\mathcal N_4(q),\ j\in\mathcal N_4(g)}\{\|q-v_i\|_2+D_{ij}+\|v_j-g\|_2\}
$$

Outside a close local neighborhood, the cost tries combinations of four nearby attachment nodes at each endpoint. Each route adds three terms: the connection from the predicted point to the graph, the graph path length, and the connection from the graph to the goal. Taking the minimum chooses the cheapest available combination.

$$
1+6+2=9;\qquad 2+4+1=7\quad\Rightarrow\quad C=7
$$

Suppose the two best attachment possibilities have these three-term sums. The first totals nine and the second totals seven, so the graph-based branch returns seven. This is ordinary addition and minimization, not a learned success probability.

$$
\|q-g\|_2\le\min(\rho_q,\rho_g)\quad\Rightarrow\quad C(q,g)=\|q-g\|_2
$$

The actual implementation also has a local direct-distance branch. When the endpoints are sufficiently close relative to their fifteenth-neighbor radii, it uses their Euclidean distance directly. That branch, the mutual neighborhood graph and the four attachment nodes are part of the released cost contract.

### 12:13 — Three scores ask three different questions

Worked illustration • not a new physical experiment

$$
P(a)=C(\widehat z_{t+H}(a),z_g)
$$

P is the predicted terminal graph cost. It asks how the imagined endpoint compares with the goal in the chosen latent geometry. The normal controller can evaluate P without executing the candidate in the physical simulator.

$$
E(a)=C(e_\theta(o^{\mathrm{actual}}_{t+H}(a)),z_g)
$$

E uses the same cost on an actually rendered and encoded endpoint after evaluator replay. Comparing P with E changes the prediction to an observed outcome while keeping the readout. E is privileged in this experiment because it requires trying the candidate in the restored simulator.

$$
J(a)=m(x^{\mathrm{actual}}_{t+H}(a),g)
$$

J is the actual terminal native margin. It asks a physical endpoint question instead of a latent geometry question. All three are lower-is-better scores. None includes the controller’s future observations and decisions, and a terminal margin can miss a success that happened earlier along the path.


## 4. Search, guidance and repeated replanning

Source: continuation_study/engine.py; runtime.py; PRISM CEM adaptation

### 13:19 — One candidate contains twenty-five actions

Worked illustration • not a new physical experiment

$$
a\in\mathbb R^{5\times10}\quad\longleftrightarrow\quad25\times2\text{ native commands}
$$

The standard query proposes five model blocks. Each block contains five native actions, and each native action has two coordinates. That is ten numbers per block and fifty numbers per twenty-five-action sequence. The shape is five by ten before reshaping into twenty-five by two.

$$
u=\operatorname{clip}(a\odot s+\mu,-1,1)
$$

The search operates in normalized action coordinates. The fixed action scale and mean convert them back to the native command range, followed by clipping. The exact same effective commands must be used when evaluating or executing a candidate. Otherwise an apparent planning improvement could be an action-interface mismatch.

### 14:08 — CEM: sample, rank, retain and refit

Worked illustration • not a new physical experiment

$$
a^{(j)}=\mu+\sigma\odot\epsilon^{(j)},\qquad\epsilon^{(j)}\sim\mathcal N(0,I)
$$

The cross-entropy method maintains a sampling mean and a separate scale for each action coordinate. It samples standard normal noise, multiplies coordinate by coordinate by the scales, and adds the mean. This produces candidate sequences around the current proposal. The search also includes the current mean itself among the evaluated candidates.

$$
\mu^{\mathrm{new}}=\frac1K\sum_{j\in\mathcal E}a^{(j)}
$$

Score the candidates and retain the lowest-cost elite set E. Average the elite action vectors to obtain the next mean. Each coordinate is averaged separately. The search optimizes the terminal score, not observed eventual task completion.

$$
\sigma^{\mathrm{new}}_r=\sqrt{\frac{\sum_{j\in\mathcal E}(a^{(j)}_r-\mu^{\mathrm{new}}_r)^2}{K-1}}
$$

The implemented update uses the sample standard deviation of the elites, with K minus one in the denominator. This is a detail worth preserving: switching silently to K would produce a different recurrence. Sample, score, refit, and repeat is the basic loop.

### 15:17 — Work through an elite update by hand

Worked illustration • not a new physical experiment

$$
\mathcal E=\{-1,0,2\}\quad\Rightarrow\quad\mu^{\mathrm{new}}=(-1+0+2)/3=1/3
$$

Consider one coordinate from three illustrative elite sequences. Its values are negative one, zero and two. Add them and divide by three. The new mean is one third. This small example explains the coordinatewise calculation without pretending that the real search has only one action coordinate.

$$
\sum(a_j-1/3)^2=16/9+1/9+25/9=14/3
$$

Subtract one third from each value: negative four thirds, negative one third and five thirds. Square and add. The total squared deviation is forty-two ninths, or fourteen thirds.

$$
(\sigma^{\mathrm{new}})^2=(14/3)/(3-1)=7/3,\qquad\sigma^{\mathrm{new}}\approx1.5275
$$

There are three elites, so the sample variance divides by two. Its value is seven thirds, and the standard deviation is about one point five two seven five. The next sample is centered at one third with that scale. The actual query repeats this over fifty coordinates.

### 16:21 — The budget and the returned candidate

Worked illustration • not a new physical experiment

$$
30\times300+1=9001\text{ sequence scores}
$$

A standard query uses thirty iterations and three hundred candidates per iteration, followed by one evaluation of the final fitted mean. This gives nine thousand and one sequence scores. With a ten-percent elite fraction, each ordinary iteration retains thirty candidates.

$$
\mathcal A_{\mathrm{seen}}=\{\text{all evaluated candidates}\},\quad a_{\mathrm{return}}\in\arg\min_{a\in\mathcal A_{\mathrm{seen}}}P(a)
$$

Returning the final mean alone can discard a better candidate sampled earlier. The frozen engine retains the best scored candidate and compares it with the final mean. The returned plan minimizes the recorded alternatives under the specified tie rule. This retention repair is an implementation property, not proof that the score is physically useful.

$$
9001\times5=45005\text{ future latent transitions}
$$

Each standard sequence uses five model transitions, so its query budget corresponds to forty-five thousand and five future latent transitions. Sequence count and transition count diverge when the horizon changes. We will preserve that distinction in the resource comparisons.

### 17:33 — Guidance changes the initial mean, then MPC closes the loop

Worked illustration • not a new physical experiment

$$
\mu_0^{U}=0,\qquad\mu_0^{G}=\mu_{\mathrm{prior}}(o_t,o_g),\qquad\sigma_0=1
$$

U starts from the unguided zero-mean proposal. G initializes the mean using the released PRISM action prior, while retaining unit initial scale in this adaptation. This study does not apply PRISM’s full uncertainty-weighted product-of-Gaussians mechanism. Both controllers keep the same graph cost and query budget.

$$
\text{plan 25}\to\text{execute up to 25}\to\text{observe}\to\text{replan}
$$

The chosen sequence is executed until its prefix ends or the native task succeeds. The controller then uses the newly executed observations and actions to plan again. This is closed-loop model predictive control. Increasing lookahead and observing more frequently are different interventions, and both can change total computation.

$$
\text{same query budget}\ \not\Rightarrow\ \text{same episode cost}
$$

A controller that succeeds sooner makes fewer later queries. Therefore matched computation per query does not imply matched total episode cost. Likewise, executing only five actions before replanning can spend far more queries during the same two-hundred-action episode.


## 5. Define policy-conditioned continuation value

Source: Final methods: continuation estimand and mathematical audit

### 18:49 — Freeze the entire decision context

Worked illustration • not a new physical experiment

$$
y_t=(x_t,h_t,g,t)
$$

To compare two actions fairly, freeze the decision context. It includes the simulator state x, the executed observation and action history h, the goal g, and elapsed time t. The deployed controller sees only its permitted inputs. The evaluator uses the full state and replay history to restore the same physical counterfactual.

$$
y_{50}\neq y_{190}\quad\text{even at the same pose}
$$

A pose with one hundred fifty actions left and the same pose with ten actions left are different decision problems. Similarly, two histories that look identical in the final image may give a history-dependent model different inputs. A faithful comparison must not reset only the visible pose and silently discard those distinctions.

### 19:43 — What is random when physics is deterministic?

Worked illustration • not a new physical experiment

$$
X_\xi=\mathbf1\{\tau\le200\}
$$

For a fixed context and fixed executable prefix, the restored simulator is deterministic. The remaining source of randomness is the planner’s subsequent search draws, represented by xi. Let X equal one if the task first reaches native success by action two hundred, and zero otherwise.

$$
\mathbb E[X]=1\Pr(X=1)+0\Pr(X=0)=\Pr(X=1)
$$

An indicator takes only zero or one. Its expectation is one times the probability of one plus zero times the probability of zero. Therefore its mean is exactly a success probability. This elementary identity is why counting successful continuation runs estimates the quantity we care about.

$$
Q_t^\pi(y,a)=\Pr_\xi(\tau\le200\mid y,\ a\text{ then }\pi)
$$

Q is the chance of success after executing prefix a from context y and then following the particular replanning policy pi. The superscript pi matters. A more capable continuation controller could change the value of the same prefix. This is not a universal measure of whether a state is physically recoverable.

### 20:58 — Separate success during and after the prefix

Worked illustration • not a new physical experiment

$$
S=\{\text{hit during prefix}\}\cup\{\text{no prefix hit, later hit}\}
$$

There are two disjoint ways to complete the task. The fixed prefix can already hit the goal, or the task can remain active and be finished later. Because those events cannot both be the first-hit category, their probabilities add. Let I be the indicator of a prefix hit.

$$
Q_t^\pi(y,a)=\mathbb E[I+(1-I)V_{t+|a|}^\pi(Y^{\prime})\mid y,a]
$$

On a prefix hit, I is one and the expression equals one. Without a prefix hit, I is zero and the expression equals the remaining success value at the reached augmented context Y prime. Conditional expectation averages these two cases. The context must retain everything needed by the future controller and deadline.

$$
I=1\Rightarrow Q=1;\qquad I=0\Rightarrow Q=V^\pi(Y^{\prime})
$$

For the fixed deterministic prefix used here, the immediate hit is fixed across suffix seeds. If that prefix succeeds, all suffix trials are already successes. Otherwise they estimate how the continuation controller performs from the reached context. A broader stochastic model would retain the full expectation, but this experiment does not assume random friction.

### 22:15 — An illustrative reversal between distance and value

Worked illustration • not a new physical experiment

$$
P(a)=2<P(b)=3,\qquad Q^U(a)=0.2<Q^U(b)=0.8
$$

Imagine two illustrative prefixes. The terminal score prefers a because two is smaller than three. Yet U completes only twenty percent of its continuations after a and eighty percent after b. These invented numbers show a ranking reversal. They are not an extra result from the simulator.

$$
R_y^U(a)=\max_{c\in C_y}Q^U(y,c)-Q^U(y,a)=0.8-0.2=0.6
$$

Finite-pool regret is the best continuation value among the eligible prefixes minus the baseline prefix’s value. In this example it is sixty percentage points. It is nonnegative because the baseline itself belongs to the set. It says nothing about unsearched actions or a different suffix controller.

$$
Q^U(y,a),\quad Q^G(y,a),\quad\sup_\pi Q^\pi(y,a)\quad\text{distinct questions; values may coincide}
$$

Changing the subsequent policy changes the question. U’s continuation probability, G’s continuation probability, and the best value achievable by any controller are separate objects. One successful privileged rollout establishes a recovery witness. A few failed policies cannot prove that recovery is impossible.

### 23:31 — Why two differently named choices can be identical

Worked illustration • not a new physical experiment

$$
a\sim b\quad\Longleftrightarrow\quad\text{effective native commands agree}
$$

U, G, E and J are labels for ways of selecting a plan. Two labels may identify exactly the same executable command sequence. The study deduplicates these sequences after the action transformation. Similar predictions alone do not make two physical prefixes identical.

$$
X_{i,\xi}(a)-X_{i,\xi}(a)=0
$$

At the same restored context, identical commands followed by the same controller and the same random stream give the same trajectory. Their paired difference is exactly zero. This does not mean the individual success probability is known exactly. It means the intervention did not change anything in that comparison.


## 6. Design the two-bank comparison

Source: Final methods: sampling units and two separate selection steps

### 24:21 — From the schedule to the active cohort

Worked illustration • not a new physical experiment

$$
24\text{ scheduled sources}-4\text{ already successful}=20\text{ active contexts}
$$

The continuation schedule named twenty-four sources before evaluation. Four reference episodes had already succeeded before the action-fifty intervention. The remaining twenty contexts were active. The four absorbed cases are retained when reporting the effect of scheduling the intervention, but there is no new decision to apply to them.

$$
\text{context distribution: U, seed 442, action 50}
$$

These contexts come specifically from the reference U controller with seed four hundred forty-two at action fifty. They are not a random sample of every state that a guided controller or a real robot might visit. That conditioning must remain attached to the conclusion.

### 25:08 — Build alternatives without calling them deployable

Worked illustration • not a new physical experiment

$$
8\text{ U plans}+8\text{ G plans}\longrightarrow\{U,G,E,J\}
$$

The evaluator combines an eight-plan shortlist from U and an eight-plan shortlist from G. It nominates the U return, the G return, the lowest realized encoded graph cost E, and the lowest terminal physical margin J. These are at most four labelled choices, not a search over every physically possible sequence.

$$
P:\text{model access};\qquad E,J:\text{privileged replay}
$$

The ordinary planners do not see future simulator outcomes. E and J require evaluator replay. The subsequent continuation labels are also expensive privileged information. This experiment measures an evaluator’s opportunity and the effect of its selected action. It does not produce a causal, deployable router that knows those outcomes in advance.

### 26:03 — Use one bank to select and another to assess

Worked illustration • not a new physical experiment

$$
\widehat Q_i(a)=\frac1{16}\sum_{s=9000}^{9015}X_{i,s}(a)
$$

For every distinct nominated prefix, run sixteen U continuations using the estimation seed bank. Count native successes and divide by sixteen. This is an estimate of policy-conditioned completion probability for that prefix in that particular context.

$$
b_i=\arg\max_a\widehat Q_i(a),\qquad\text{ties: U, G, E, J}
$$

Choose the largest estimated hit fraction, with a stable label order for ties. The rule is frozen before the assessment results are examined. U is first on ties, so a choice changes only when the later-labelled candidate has a larger estimation count.

$$
\widehat\Delta_i=\frac1{16}\sum_{s=10000}^{10015}[X_{i,s}(b_i)-X_{i,s}(u_i)]
$$

Now hold that chosen prefix fixed and execute the chosen and reference prefixes on the independent assessment bank. U continues after both. Within each comparison the same suffix seed provides pairing. Independence here means independence from the selection bank; it does not mean that the two arms or all rows are independent.

### 27:13 — The unit of evidence is the source context

Worked illustration • not a new physical experiment

$$
\widehat\Delta=\frac1{20}\sum_{i=1}^{20}\widehat\Delta_i
$$

The main effect averages the paired source means equally across twenty active contexts. Repeating sixteen seeds improves information about a given context, but does not create sixteen new source configurations. The distinction matters when quantifying uncertainty or generalizing to new tasks.

$$
20\times16=320\text{ comparisons}\quad\neq\quad320\text{ independent sources}
$$

Because every context has sixteen assessment seeds, pooled arithmetic gives the same point estimate as averaging the twenty source means. Equal arithmetic does not imply equal statistical assumptions. Treating all three hundred twenty rows as independent sources would erase the shared context structure.


## 7. Selection bias and uncertainty, step by step

Source: Final mathematical audit; analyse.py and independent review.py

### 28:01 — Why the best observed candidate looks optimistic

Worked illustration • not a new physical experiment

$$
p_a=p_b=1/2,\qquad\widehat Q_a=X_a,\quad\widehat Q_b=X_b
$$

Take a deliberately tiny example with two equally good candidates. Each has true success probability one half, and we observe only one independent trial per candidate. The observed estimate is either zero or one. We then select whichever observed estimate is larger.

$$
\Pr(\max(X_a,X_b)=0)=\Pr(X_a=0,X_b=0)=1/4
$$

The maximum is zero only when both candidates fail. Under the independence assumption of this toy example, that probability is one half times one half, or one quarter. In the other three equally likely outcome combinations, the maximum is one.

$$
\mathbb E[\max(X_a,X_b)]=3/4>1/2=\max(p_a,p_b)
$$

The expected best observed estimate is three quarters, even though both true probabilities are only one half. Selecting a maximum rewards favorable estimation noise. The actual study shares streams across candidates, so this toy numerical calculation is not its sampling model. The broader optimism inequality still does not require candidate independence.

### 29:12 — Derive the general maximum inequality

Worked illustration • not a new physical experiment

$$
\max_j\widehat Q_j\ge\widehat Q_a\qquad\text{for every fixed }a
$$

Start from the definition of a maximum. For each particular candidate a, the maximum observed estimate is at least that candidate’s estimate on every outcome. This statement is pointwise and makes no independence assumption.

$$
\mathbb E[\max_j\widehat Q_j]\ge\mathbb E[\widehat Q_a]
$$

Expectation preserves an inequality that holds on every outcome. Therefore the expected maximum is at least the expected estimate for every fixed candidate. We have not moved the maximum through the expectation.

$$
\mathbb E[\max_j\widehat Q_j]\ge\max_a\mathbb E[\widehat Q_a]=\max_a Q_a
$$

Now take the largest of the right-hand expectations. The last equality assumes each estimate is unbiased for its true value. Reusing the winning estimation outcomes does not remove this optimism. Independent assessment of the frozen winner avoids using the same favorable noise twice.

### 30:12 — Zero hits do not prove zero probability

Worked illustration • not a new physical experiment

$$
K\sim\operatorname{Binomial}(n,p),\qquad\Pr(K=0)=(1-p)^n
$$

Under independent trials with a common success probability p, each failure has probability one minus p. Multiplying over n trials gives the probability of observing zero hits. This is the binomial model used for the per-prefix interval, with independence across pseudorandom streams treated as a modeling idealization.

$$
(1-p_U)^{16}=0.025\quad\Rightarrow\quad p_U=1-0.025^{1/16}
$$

For a conventional two-sided ninety-five-percent exact interval, the upper boundary at zero successes is found using a tail probability of zero point zero two five. Solve the equation by taking the sixteenth root, then subtract from one.

$$
0/16:\quad[0,0.2059]\text{ approximately}
$$

The upper endpoint is about twenty point six percent. Zero observed hits in sixteen trials is therefore compatible with a nontrivial success probability. A one-sided interval uses a different tail probability, and simultaneous intervals use a smaller error budget and become wider. We must specify which interval we mean.

### 31:24 — Bound a value difference using opposite endpoints

Worked illustration • not a new physical experiment

$$
L_a\le Q_a\le U_a,\qquad L_u\le Q_u\le U_u
$$

Suppose intervals cover the alternative and baseline probabilities simultaneously. To make the alternative-minus-baseline difference as small as possible, use the alternative’s lower endpoint and the baseline’s upper endpoint. To make it large, use the opposite pair.

$$
L_a-U_u\le Q_a-Q_u\le U_a-L_u
$$

Subtracting the upper baseline bound gives a valid lower bound, and subtracting the lower baseline bound gives a valid upper bound. This is interval arithmetic; it does not assume that the two probability estimates are independent.

$$
[L_a,U_a]=[0.4,0.8],\ [L_u,U_u]=[0.2,0.5]\Rightarrow Q_a-Q_u\in[-0.1,0.6]
$$

In this illustrative example, the point estimates could look favorable while the difference interval still includes zero. The lower difference is zero point four minus zero point five, or negative one tenth. The upper difference is zero point eight minus zero point two, or six tenths.

### 32:25 — From candidate intervals to cohort conclusions

Worked illustration • not a new physical experiment

$$
R(u)\in\left[\max\{0,\max_{a\ne u}(L_a-U_u)\},\ \max\{0,\max_{a\ne u}(U_a-L_u)\}\right]
$$

For finite-pool regret, take the maximum over alternative differences and include zero for the baseline compared with itself. Do not treat that self-comparison as two independent uncertain probabilities. When the candidate intervals hold simultaneously, these regret bounds hold too.

$$
\eta=\frac{0.05}{2\times20}=0.00125
$$

For the fresh cohort effect, the analysis allocates the total five-percent error budget over at most two marginal probabilities per active context. Each interval gets error zero point zero zero one two five. The union bound controls the chance that any required interval fails, without requiring independence across sources.

$$
\Delta\in\left[\frac1N\sum_i\ell_i,\ \frac1N\sum_i u_i\right]
$$

Subtract opposite endpoints within each changed context, use the exact zero difference for unchanged choices, and then average the lower and upper bounds. This conservative interval concerns seed uncertainty for the fixed cohort. The separate source bootstrap resamples complete paired source records and conditions on the observed seed bank. They answer different questions.

### 33:42 — When could an accurate score guarantee a good decision?

Worked illustration • not a new physical experiment

$$
|q(a)-Q(a)|\le\epsilon\ \forall a,\quad a^*\in\arg\max Q,\quad b\in\arg\max q
$$

Assume a score q approximates every candidate’s true continuation probability within epsilon. Let a star maximize true value and b maximize the score over exactly the same candidate set. This is an assumption in probability units. No such bound has been established for the geometric graph cost in this study.

$$
Q(a^*)-Q(b)=[Q(a^*)-q(a^*)]+[q(a^*)-q(b)]+[q(b)-Q(b)]
$$

Insert and subtract the two score values. The first and third terms are approximation errors. The middle term is nonpositive because b maximizes q. Writing all three terms exposes the exact argument instead of hiding it behind a claim that prediction accuracy is sufficient.

$$
Q(a^*)-Q(b)\le\epsilon+0+\epsilon=2\epsilon
$$

Each error term is at most epsilon, so regret is at most twice epsilon. If epsilon were zero point zero five, the guaranteed regret would be at most ten percentage points. This standard inequality does not convert a latent mean-squared prediction error into epsilon. That conversion would require additional evidence.


## 8. Reconstruct the measured results

Source: Final paper results; contexts.csv; fresh_hit_timing.csv; summary.json

### 34:58 — Most contexts did not change their selected action

Saved experimental evidence • final report, frozen source snapshot

$$
20\text{ active contexts},\quad69\text{ distinct nominated prefixes}
$$

Across the twenty active contexts, the four labels reduced to sixty-nine distinct executable prefixes. Eleven contexts had zero observed estimation hits for every nominated candidate. Thirteen tied on the largest count across physically distinct prefixes. These are observed finite-sample properties, not proofs of equal true values.

$$
16\text{ unchanged choices}+4\text{ changed choices}
$$

The stable tie rule and unique maxima together returned the original U prefix in sixteen contexts. Only four decisions changed. Those sixteen unchanged choices belong in the overall effect of applying the selection rule. Reporting only the four changes would answer a different, retrospectively selected question.

### 35:53 — Calculate the four changed-context effects

Saved experimental evidence • arithmetic reconstructed from the source table

$$
10422:\quad11/16-1/16=10/16=0.625
$$

At source ten thousand four hundred twenty-two, the selected E prefix succeeded on eleven of sixteen fresh streams, compared with one success for U’s prefix. The difference is ten sixteenths, or sixty-two point five percentage points for this particular source context.

$$
12224:+7/16,\qquad12529:-1/16,\qquad13660:+5/16
$$

The other changed sources contributed seven additional hits, one fewer hit, and five additional hits. The negative source matters: an estimation-bank improvement did not transfer there. These source effects are heterogeneous, and none by itself describes an average over new tasks.

$$
\widehat\Delta=\frac{10+7-1+5}{16\times20}=\frac{21}{320}=0.065625
$$

Add the four net hit differences to obtain twenty-one. Divide by sixteen seeds and then by all twenty active contexts, including the unchanged ones. The result is zero point zero six five six two five, or six point five six percentage points after rounding.

### 36:57 — A positive estimate with an inconclusive interval

Saved experimental evidence • interval and estimand retained from the final report

$$
100(55-34)/320\approx6.56\text{ percentage points}
$$

Across the assessment bank, the selected-prefix arm had fifty-five hits and the reference arm thirty-four. Their difference gives the same twenty-one net hits. This is a positive observed point estimate. It is not yet a guarantee that the expected effect is positive.

$$
\text{conservative }95\%\text{ interval}=[-6.26,+14.36]\text{ points}
$$

The conservative finite-cohort interval extends from negative six point two six to positive fourteen point three six percentage points. Since it includes zero and negative effects, the data do not establish a reliably positive average benefit. Inconclusive means the estimate remains insufficiently precise for that claim, not that the true effect is proven zero.

$$
100\times21/(16\times24)\approx5.47\text{ percentage points}
$$

If the question concerns scheduling the intervention for all twenty-four reserved sources, add the four already-successful contexts with zero effect. The point estimate becomes five point four seven percentage points. Changing the denominator changes the estimand; neither denominator should be silently substituted for the other.

### 38:12 — Did the prefix succeed, or did later replanning help?

Saved experimental evidence • prefix absorption is part of the endpoint

$$
55=32\text{ prefix hits}+23\text{ later hits}
$$

In the chosen arm, thirty-two of the fifty-five successes happened during the fixed prefix, while twenty-three occurred after a new planning query. In the reference arm, sixteen of thirty-four were prefix hits and eighteen were later hits. These counts distinguish pathways to completion.

$$
13660:\text{ chosen prefix already succeeds};\quad10422,12224:\text{suffix needed}
$$

At source thirteen thousand six hundred sixty, the chosen G prefix itself hit the goal on every fresh stream. Its gain is real, but it is not evidence that the suffix controller rescued those chosen trajectories. The large positive effects at sources ten thousand four hundred twenty-two and twelve thousand two hundred twenty-four required subsequent replanning.

$$
\text{conditioning on no prefix hit changes the compared groups}
$$

It is tempting to remove prefix successes and compare only survivors. That would select different subsets under the two actions. The paper therefore keeps the full first-hit event and reports timing descriptively. It does not relabel every extra success as a pure improvement in long-horizon recovery.

### 39:25 — Read the broad U-versus-G reference separately

Saved experimental evidence • broad reference uses its own sources and estimand

$$
U:48/240=20.0\%,\qquad G:77/240\approx32.1\%
$$

The broader controller reference uses one hundred twenty source episodes and two fixed planner seeds. U succeeded forty-eight times out of two hundred forty, while G succeeded seventy-seven times. This is a different cohort and a different comparison from the twenty-context single-decision intervention.

$$
100(77-48)/240\approx12.08\text{ points};\quad95\%\text{ source interval }[5.83,18.33]
$$

The observed guided-planning advantage is twelve point zero eight percentage points. The stratum-preserving source bootstrap interval is positive in this evaluation. That supports the existing prior-guided baseline on the stated source and seed contract. It does not establish novelty for this project or certify unseen-checkpoint training independence.

$$
120\text{ source pairs}\quad\text{do not enlarge the }20\text{-context cohort}
$$

The broad result cannot be added to the continuation denominator to make its interval more precise. Also, first-hit time among successes and actions until success or deadline across all runs use different populations. A controller can look slower among its successes while succeeding on more difficult sources.


## 9. Interpret controls, resource costs and limitations

Source: Final paper: controls, continuation-policy floor and evidence appendix

### 40:41 — Exact endpoint evaluation did not solve the whole episode

Saved experimental evidence • small overlapping mechanism controls

$$
E\text{ repeated}:3/16,\quad J\text{ repeated}:4/16,\quad U\text{ matched}:4/16
$$

In the matched small control cohort, repeatedly selecting by actual encoded terminal cost produced three successes out of sixteen. Selecting by terminal physical margin produced four, the same aggregate count as the matched U reference. Exact information at an endpoint did not automatically improve these complete episodes.

$$
\text{prediction error}\quad\text{readout error}\quad\text{search limitation}\quad\text{suffix limitation}
$$

These observations help separate possible failure sources, but the interventions overlap. They do not uniquely identify a damaged encoder. An adequate representation with an unsuitable objective, insufficient search, or weak subsequent control can also produce failure. The control counts are descriptive, not a multiplicity-adjusted family of superiority claims.

### 41:37 — More horizon and more feedback are not free

Saved experimental evidence • retain matched controls and cost differences

$$
H25,\ K5:\quad9/16\text{ full-budget hits},\quad5/16\text{ capped hits}
$$

Replanning every five executed actions achieved nine hits out of sixteen under its full query budget, compared with four for matched U. But it averaged about three hundred thirty-five thousand sequence scores. Capping its budget reduced the count to five. More feedback changed both decisions and computation.

$$
H50:8/16;\quad H75:4/16;\quad H75\text{ transition-budgeted}:9/16
$$

The longer-horizon controls also did not improve monotonically. Fifty-action lookahead had eight hits, full-budget seventy-five had four, and the transition-budgeted seventy-five-action variant had nine. Different search coverage and query distributions matter. These small counts do not establish one generally optimal horizon.

$$
\text{sequences}\times\text{model steps}\quad\text{versus}\quad\text{physics actions and CPU}
$$

A longer imagined sequence costs more model transitions. A physical search costs simulator actions instead of only neural scoring. We must report actual work, memory and runtime alongside success. Calling a variant cheaper from one count alone would hide these distinctions.

### 42:51 — A recovery witness is not a practical controller

Interpretation of saved physical recovery witnesses; schematic illustration

$$
\exists\text{ successful privileged rollout}\Rightarrow\text{simulator recovery is possible}
$$

A successful exact-physics rollout gives a constructive witness that recovery was possible under its actions. FN optimizes minimum native margin through physical search. FE physically simulates candidates but scores their encoded endpoints. They use information and computation unavailable to the ordinary latent planner.

$$
\text{finite failures}\ \not\Rightarrow\ \text{physical impossibility}
$$

A finite collection of failed continuations cannot rule out another action sequence or policy. In the reported cohorts, privileged physical search was orders of magnitude more expensive than an ordinary continuation. Sparse and uneven coverage also prevents a clean general ranking of all suffix controllers.

$$
\text{new robot transfer, unseen tasks, deployable value estimation: untested}
$$

The study is simulator-based, uses a frozen model and a narrow contact-task distribution, and has uncertified historical checkpoint exposure. No hardware transfer or broadly deployable continuation-value estimator was established. Those boundaries are part of an accurate research conclusion.

### 44:08 — Jobs, samples and the documented amendment

Production provenance • final methods and resource appendix

$$
1656\text{ primary job receipts}\quad\neq\quad1656\text{ independent sources}
$$

The completed production record contains one thousand six hundred fifty-six primary job receipts. Some record absorption or ineligibility rather than a new trajectory. The scientific units remain the source contexts, prefixes and paired search streams defined earlier. A large job count is an accounting fact, not an effective sample size.

$$
80\to32\text{ primary FN/FE repetitions}
$$

A resource-driven amendment reduced the primary exact-physics repetitions after launch, preserving the selected sources and a predetermined seed-retention rule. Five completed excluded repetitions remain supplemental, one partial is archived, and forty-two exclusions were never started. The change reduces precision and remains visible in the evidence.

$$
\text{historical Mac series}\quad\vert\quad\text{T4 production series}
$$

Historical Mac runs and T4 production outcomes were kept separate after platform differences were observed. No pooled result erases that distinction. The original paper reports the scientific resource ledger and audit. Producing this tutorial only reads saved evidence and performs illustrative arithmetic; it does not restart those experiments.


## 10. Connect the mathematics to control-oriented world models

Source: Final mathematical audit and prior-art/history review

### 45:32 — A representation must preserve the right distinctions

Worked illustration • not a new physical experiment

$$
z=Lx,\qquad x^+=Ax+Bu
$$

A simple linear system helps explain what control-relevant representation means. The physical state x has n coordinates, the action u has m, and a fixed projection L maps state to a d-dimensional representation z. A is n by n, B is n by m, and L is d by n. This is a teaching example, not an asserted linear model of Push T.

$$
z^+=Lx^+=LAx+LBu
$$

Substitute the physical transition into the projection. Distribute L over the sum while preserving matrix order. The next representation contains L A x and L B u. Knowing z alone is enough for the first term only if states merged by L have compatible projected futures.

$$
LA=A_zL\quad\Rightarrow\quad z^+=A_z z+(LB)u
$$

If a d-by-d matrix A sub z exists with L A equal to A sub z L, replace L A x with A sub z times L x. Then the next representation can be computed from z and u. This is a closure condition on dynamics. It is not yet a guarantee that costs or task constraints can be evaluated from z.

### 46:49 — Work through a representation that discards a needed variable

Worked illustration • not a new physical experiment

$$
L=\begin{bmatrix}1&0\end{bmatrix},\quad A=\begin{bmatrix}1&1\\0&1\end{bmatrix}
$$

Take a two-dimensional state and keep only its first coordinate. Let the next first coordinate be the current first coordinate plus the second. Then the discarded variable directly affects the next retained coordinate. We set input aside for this demonstration.

$$
x=\begin{bmatrix}0\\1\end{bmatrix},\quad\widetilde x=\begin{bmatrix}0\\-1\end{bmatrix}:\quad Lx=L\widetilde x=0
$$

These two physical states have the same first coordinate, zero, so the projection maps both to the same representation. But their second coordinates are positive one and negative one. We should check what happens after one physical transition.

$$
LAx=1,\qquad LA\widetilde x=-1
$$

Their next projected states differ. A single deterministic transition rule receiving only z equal to zero could not output both answers. This explicitly demonstrates a representation collision in the toy system. The empirical Push T results do not demonstrate such a collision for its nonlinear visual encoder.

### 47:55 — Prediction sufficiency and decision sufficiency differ

Worked illustration • not a new physical experiment

$$
\text{dynamics closure}+\text{objective}+\text{constraints}+\text{information access}
$$

A representation that predicts its own future may still omit information needed to evaluate a goal, a cost or a constraint. Conversely, preserving every visible detail is not always necessary for a particular decision. A control-oriented claim must specify the objective, allowed controller and uncertainty as well as the dynamics.

$$
x^+=Ax+bu,\ u\ne0\quad\Rightarrow\quad b=(x^+-Ax)/u
$$

An earlier mathematical investigation in the repository illustrates another distinction. If the drift A is known, the actuator b is unknown, the transition is exact and the input u is a nonzero scalar, one transition identifies b by subtraction and division. With zero input it reveals nothing about b. Information efficiency depends on what is unknown and what measurements are allowed.

$$
\text{robust deployment regret}\quad\neq\quad\text{demonstrated acquisition difficulty}
$$

A robust-control result about deploying under uncertainty therefore does not automatically establish a difficult data-acquisition problem. The repository preserves that correction and earlier negative findings. The final Push T paper has a separate empirical target: the remaining task success associated with a decision under a stated continuation policy.

### 49:25 — What to remember and how to inspect the evidence

Worked illustration • not a new physical experiment

$$
\text{state}\to\text{representation}\to\text{prediction}\to\text{score}\to\text{action}\to\text{continuation}
$$

We have followed the full chain from a physical task to a representation, an imagined endpoint, a score, an executed action, and later replanning. A failure somewhere in this chain should not be automatically blamed on the encoder. The experimental controls and assumptions tell us which distinctions the evidence can support.

$$
\text{useful local alternatives};\qquad\text{uncertain average selector benefit}
$$

The study found heterogeneous local consequences and a strong existing guided baseline. It did not establish a reliably positive average continuation-selector effect or a new deployable algorithm. Those findings motivate a more precise research question about observable information and future decisions, rather than a claim that all world-model planning fails.

$$
\boxed{\text{Evaluate what remains possible after the action.}}
$$

The key takeaway is to evaluate what remains possible after acting, under the controller and resources that will actually be used. The project page provides the paper, source-linked transcript, chapters, captions, worked examples and verification records. You can pause at each equation and trace the result back to the completed research.

## Sources and further reading

- [Yuhao Li: Can a Latent Planner Leave the Task Recoverable?](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/paper.pdf) — Primary completed-study report; source snapshot used here.
- [Full methods and estimands](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/methods.tex) — Context, first-hit event, candidate pools and inference.
- [Frozen search and episode engine](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/scripts/continuation_study/engine.py) — CEM, best-candidate retention, action horizon and continuation execution.
- [Task construction](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/scripts/continuation_study/inputs.py) — Released trajectory pairs, offset-100 sources and source roles.
- [Native physical interface](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/scripts/dac1/pusht_runtime.py) — Action transformation, history and native success; see the source tree for imported runtime dependencies.
- [Source-level results](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/contexts.csv) — All active, absorbed and development contexts.
- [First-hit decomposition](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/fresh_hit_timing.csv) — Separate prefix hits and subsequent replanning hits.
- [Mathematical audit](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/MATHEMATICAL_AUDIT.md) — Standard arguments, assumptions and limits.
- [Research history and prior art](https://github.com/HowardLiYH/InformationEfficientControl/blob/f15020048f5c7cea8de3d09df001a6875c7d7e4f/research/FinalStudy/PRIOR_ART_AND_HISTORY.md) — Historical mathematical investigations and originality boundaries.
- [LeWorldModel, Maes et al.](https://arxiv.org/abs/2603.19312v1) — Released visual world-model foundation; this project uses a frozen checkpoint.
- [Neighborhood Graph Cost, You et al.](https://arxiv.org/html/2610.25013v1) — Published geometric terminal cost and graph construction.
- [PRISM, Wang et al.](https://arxiv.org/html/2606.07974v2) — Published action prior; this study uses mean-initialized CEM, not the full original MPPI fusion recipe.
- [Bertsekas: from ADP to MPC](https://www.mit.edu/~dimitrib/ADP-MPC.pdf) — Rollout and continuation-policy foundations.
- [Rawlings, Mayne and Diehl: Model Predictive Control](https://sites.engineering.ucsb.edu/~jbraw/mpc/MPC-book-2nd-edition-7th-printing.pdf) — Receding-horizon control and assumptions needed for guarantees.
- [Grimm et al.: The Value Equivalence Principle](https://arxiv.org/abs/2011.03506) — Decision-relevant model equivalence as related conceptual prior work.
