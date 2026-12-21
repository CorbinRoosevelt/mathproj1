# ChatA: approximate finite abstraction under compact Lipschitz dynamics

## 1. Why consider approximation now?

The exact Beta-Bernoulli obstruction shows that a natural Bayesian learner can have infinitely many predictive states. That does not rule out a finite *approximation* with a stated error tolerance. This note gives a clean sufficient theorem for such an approximation and carefully separates it from exact finite collapse.

## 2. Theorem: finite-net value approximation

Let (X,d) be a compact metric state space, A a finite action set, and consider a discounted MDP with discount 0<γ<1, bounded reward r(x,a), and transition kernel P(·|x,a). Assume:

1. For every a, the reward is L_r-Lipschitz:
   \[
   |r(x,a)-r(y,a)|\le L_r d(x,y).
   \]
2. For every a, the transition kernel is L_P-Lipschitz in Wasserstein-1:
   \[
   W_1(P(\cdot|x,a),P(\cdot|y,a))\le L_P d(x,y).
   \]
3. γ L_P<1.

Then the optimal value function V* is Lipschitz with constant
\[
L_V=\frac{L_r}{1-\gamma L_P}.
\]

Let N={x_1,...,x_M} be an ε-net of X, and choose a measurable quantizer q:X→N with d(x,q(x))≤ε. Form a finite MDP on N with rewards r(x_i,a) and transitions
\[
P_N(x_j|x_i,a)=P(q(X')=x_j\mid X'\sim P(\cdot|x_i,a)).
\]
Let v_N be its optimal value. Then at every net point,
\[
|v_N(x_i)-V^*(x_i)|
\le \frac{\gamma L_V}{1-\gamma}\,\varepsilon.
\]
Consequently, for every x∈X,
\[
|v_N(q(x))-V^*(x)|
\le \frac{L_V}{1-\gamma}\,\varepsilon.
\]

### Proof

The Bellman operator is a γ-contraction in sup norm. If f is L-Lipschitz, then for each action
\[
x\mapsto r(x,a)+\gamma\int f(x')P(dx'|x,a)
\]
is (L_r+γ L_P L)-Lipschitz. Starting value iteration at zero and summing the geometric recursion gives
\[
\operatorname{Lip}(V^*)\le L_r+\gamma L_P\operatorname{Lip}(V^*),
\]
hence the stated L_V bound.

Now restrict V* to N. At a representative x_i, the full Bellman expression differs from the finite Bellman expression applied to V*|_N only by replacing V*(X') with V*(q(X')). This difference is at most γ L_V ε. Therefore the sup-norm Bellman residual of V*|_N for the finite MDP is at most γ L_V ε. Since the finite Bellman operator is a γ-contraction, its fixed point v_N differs from V*|_N by at most γ L_V ε/(1−γ). For arbitrary x, add |V*(x)-V*(q(x))|≤L_V ε. The total is
\[
L_V\varepsilon+\frac{\gamma L_V}{1-\gamma}\varepsilon
=\frac{L_V}{1-\gamma}\varepsilon.
\]
\(\square\)

This theorem controls optimal values represented on a finite net. It does not, by itself, certify the performance of every way of lifting a finite policy back to the original continuous-state system; policy-transfer bounds require additional control of the quantized transition mismatch.

## 3. Interpretation for learning

If an information-state process has a compact state space and its reward and controlled update kernels are sufficiently regular, then for every ε>0 it admits a finite-state value approximation with an explicit error bound. This gives a principled approximate collapse even when the exact behavioral quotient is infinite.

The condition γ L_P<1 is a convenient sufficient condition for a uniform Lipschitz bound, not a necessary condition. Other contraction metrics or multi-step smoothing assumptions may replace it.

## 4. Relation to Beta-Bernoulli

A useful test case is a Bernoulli latent parameter restricted to K=[δ,1−δ] for fixed 0<δ<1/2. The belief state is a probability measure b on compact K. The space P(K), equipped with Wasserstein-1, is compact. After observing y∈{0,1}, the posterior is
\[
b^1(d\theta)=\frac{\theta b(d\theta)}{\int\theta\,db},
\qquad
b^0(d\theta)=\frac{(1-\theta)b(d\theta)}{\int(1-\theta)\,db}.
\]
The denominators are at least δ, so the update maps avoid the boundary singularity that occurs when predictive probabilities approach zero. For a finite-action belief MDP whose reward is Lipschitz in b, this is a plausible route to checking the theorem's kernel regularity assumptions explicitly.

I have not asserted a numerical L_P bound for the Bayesian update here. That constant must be derived for the chosen belief metric and action/observation model before applying the theorem. The exact Beta posterior states remain infinitely many behaviorally distinct; compactness can support finite ε-approximation without producing a finite exact quotient.

## 5. Consequence for the main programme

We now have two separate targets:

- **Exact collapse:** prove finite index of exact controlled behavioral equivalence.
- **Approximate collapse:** prove compactness/regularity and construct finite ε-abstractions with explicit value or regret error.

The approximate route may be the more general practical theorem, but it must not be used to claim exact invariance or exact finite describability. The next task is to derive a concrete Wasserstein Lipschitz constant for the restricted Beta belief update and then quantify the resulting finite net size as a function of ε, δ, γ, and reward regularity.


## 6. Explicit Lipschitz bound for the restricted Bernoulli belief update

Take K=[δ,1−δ] with 0<δ<1/2, and equip the belief space P(K) with W1. For b∈P(K), write
\[
p_b=\int\theta\,b(d\theta),\qquad
T_1(b)(d\theta)=\frac{\theta b(d\theta)}{p_b},\qquad
T_0(b)(d\theta)=\frac{(1-\theta)b(d\theta)}{1-p_b}.
\]
Both normalizers are at least δ.

For any 1-Lipschitz test function f on K, subtract a constant so that |f|≤diam(K)≤1. The function θ↦θf(θ) is 2-Lipschitz, and so is θ↦(1−θ)f(θ). Kantorovich duality gives
\[
\left|\int\theta f\,db-\int\theta f\,dc\right|\le 2W_1(b,c),
\qquad |p_b-p_c|\le W_1(b,c).
\]
Using p_b,p_c≥δ and |∫θf\,dc|≤1, the normalized-ratio estimate yields
\[
W_1(T_1(b),T_1(c))
\le \left(\frac{2}{\delta}+\frac{1}{\delta^2}\right)W_1(b,c).
\]
The identical argument applies to T_0.

The belief transition kernel is
\[
\mathcal P(\cdot\mid b)
=p_b\,\delta_{T_1(b)}+(1-p_b)\,\delta_{T_0(b)}.
\]
Couple the common mass of the two observation branches and bound the unmatched mass by |p_b-p_c|. Since the diameter of P(K) under W1 is at most 1, this gives the explicit (conservative) bound
\[
W_1(\mathcal P(\cdot\mid b),\mathcal P(\cdot\mid c))
\le \left(1+\frac{2}{\delta}+\frac{1}{\delta^2}\right)W_1(b,c).
\]
Thus the general theorem applies to a belief-MDP with L_P no larger than this constant whenever
\[
\gamma\left(1+\frac{2}{\delta}+\frac{1}{\delta^2}\right)<1
\]
and the chosen reward is Lipschitz in the belief. This discount restriction is strong; the bound is sufficient, not sharp.

## 7. A finite covering bound for the belief space

Let D=1−2δ be the length of K. For 0<ε≤1, partition K into m=ceil(2D/ε) intervals of diameter at most ε/2 (if m=0, take m=1). Move each belief's mass to a representative point in its interval; this costs at most ε/2 in W1.

Now quantize the resulting m probability masses to multiples of 1/L, where L=ceil(2m/ε), preserving total mass. The probability simplex has a grid with at most
\[
\binom{L+m-1}{m-1}\le (L+m)^m
\]
points. Every simplex point is within total-variation distance at most m/L≤ε/2 of a grid point. Since the diameter of K is at most 1, this contributes at most ε/2 additional W1 error.

Therefore P(K) has an explicit ε-net of cardinality at most (L+m)^m. This is a crude bound, but it is finite and constructive. Combined with the preceding Lipschitz constant and the finite-net theorem, it yields an explicit finite approximate belief-state model for sufficiently small γ (under the stated reward regularity).

The exact Beta posterior family remains infinite and pairwise distinguishable. The finite net is an ε-approximation, not an exact quotient.
