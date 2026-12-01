# R2B exercises

These are educational reconstruction problems, not new research questions. Keep $S$ for state storage and $Y=S^{-1}$. State every horizon, initial condition and uncertainty quantifier. [Solutions are separate](SOLUTIONS.md).

1. **Cost equation.** For Schur $F$ and $Q_K\succeq0$, derive $S_K=\sum_{t\ge0}(F^t)^TQ_KF^t$, its Lyapunov equation and uniqueness. Explain why $S_K$ need not be positive definite.
2. **Strict storage.** Starting from $S-F^TSF-Q_K=E\succ0$, write the exact finite-sum identity. Prove a strict cost threshold implies a strictly slack storage certificate. Treat $x_0=0$ separately.
3. **Quantifier order.** Explain why common exact-data stabilization implies a common cost storage over the unrestricted compatible class. Identify the step that fails for a general noisy family.
4. **LMI recovery.** Starting with $X_-G=I$, derive the three-block satisfactory-control LMI using $Y=S^{-1},\Theta=GY$. Derive the initial-state LMI separately. Specify dimensions and recover $K$.
5. **Rank deficiency and threshold.** For $X_-=1,U_-=-1,X_+=1/2,Q=R=x_0=1$, find all common stabilizing gains, the exact cost, and the feasible strict thresholds. Give a storage witness for threshold3. Does it satisfy $|u|\le1/2$?
6. **Exact optimality exception.** Explain why a common exact LQR optimum need not identify $B$ when all compatible $A$ are the same Schur matrix with $QA=0$. Why is the comparator's all-initial-state/stabilizing convention relevant?
7. **Noisy $H_2$ Schur chain.** Derive $G_Y=Y-O^TO$ and the matrix $M$ from the state-storage inequality. Show how the strict matrix S-lemma and a final Schur complement produce the five-block LMI. Name the extra original-source assumptions for necessity.
8. **Scalar universal witness.** For $a\in[0.3,0.7]$, unrestricted $b$, and $Q=R=E=1$, derive the only common gain and worst squared $H_2$ cost. Verify the rational witness in the performance notes. Explain both the equality boundary and the zero-noise Slater exception.
9. **Different future uncertainty.** Compare a deterministic initial-state cost, an $H_2$ squared norm, a steady-state expected per-step cost and an $H_\infty$ induced-energy bound. What must be specified to convert between them? Which supplies hard state constraints?
10. **Lower-bound direction.** Derive the pointwise and decoupled upper-cost/lower-optimum regret certificates. Explain why subtracting a feasible baseline's cost has the wrong inequality direction. Give one legitimate relaxed optimum.
11. **Different minimax policies.** Reproduce the complete $a\in\{0,1\},H=1,k\in[-1,0]$ example, including robust constraints, noise variance, plant optima and both minimizers. Quantify the loose decoupled regret bound.
12. **Theorem transfer and research boundary.** Compare DS20, LS24 and MF24 with S1. For each, name the comparator, uncertainty quantifier and cost type. Convert an unsquared $H_2$ ratio bound $1+5\zeta$ into a quadratic-cost bound. Explain why a missing exact contract match is not sufficient evidence for a new contribution.
