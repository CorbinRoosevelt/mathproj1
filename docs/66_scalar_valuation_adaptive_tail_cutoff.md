# 66. Adaptive p-adic tail cutoff from the actual height-scalar valuation

Date: 2026-12-12

## Question and precise scope

The height-tail argument has used the sufficient scalar hypothesis
\[
v_p(\alpha_B),v_p(\alpha_C)\ge -4,
\qquad
\alpha_i=\frac{h_p(G_i)}{\log_p(G_i)^2}.
\]
Is the number \(-4\) an essential mathematical threshold, or does a worse (but finite) scalar valuation merely require retaining more Taylor coefficients?

This note answers that question conditionally and exactly. It does **not** compute either scalar, prove the local sigma-unit hypotheses, or certify any fiber's finite-precision expansion.

## Hypotheses

Fix an odd prime \(p\ge11\). Suppose on a given accepted chart the height difference has an all-order coefficient bound
\[
v_p([T^N]\rho)\ge -c-2\lfloor\log_p(N+1)\rfloor
\quad(N\ge1),
\tag{1}
\]
for some integer \(c\ge0\). In the sigma/logarithm argument, one may take
\[
c=\max\{0,-v_p(\alpha_B),-v_p(\alpha_C)\}
\]
provided:
- the two local-height logarithms are logarithms of normalized integral units;
- the two elliptic logarithms satisfy the integral formal-log coefficient estimate;
- all chart substitutions are integral; and
- there are no other fixed prefactors of valuation below \(-c\).

If an \(\alpha_i\) is zero, its corresponding squared-log term vanishes and it imposes no lower bound on \(c\).

## Exact tail criterion

Put \(T=pz\) and multiply by \(p^3\). The degree-\(N\) term then has valuation at least
\[
F_{p,c}(N)=N+3-c-2\lfloor\log_p(N+1)\rfloor.
\tag{2}
\]

Let \(N_0\ge1\) be the first omitted degree, and put
\[
r=\lfloor\log_p(N_0+1)\rfloor.
\]
Then **every** omitted term has valuation at least 20 if and only if the following two sufficient endpoint inequalities hold:
\[
\boxed{
N_0+3-c-2r\ge20,
\qquad
p^{r+1}-c-2r\ge20.
}
\tag{3}
\]
They are also necessary for the lower bound (2) itself to be at least 20 at every omitted degree.

### Proof

On each interval
\[
p^j-1\le N\le p^{j+1}-2,
\]
the floor in (2) is constant and \(F_{p,c}(N)\) increases by one when \(N\) increases by one. Thus on the first interval beginning at \(N_0\), its minimum is at \(N_0\), giving the first inequality in (3). At the next interval boundary \(N=p^{r+1}-1\), the logarithmic floor jumps from \(r\) to \(r+1\); the value there is
\[
p^{r+1}-1+3-c-2(r+1)=p^{r+1}-c-2r,
\]
giving the second inequality.

At every later interval boundary \(N=p^j-1\), the lower bound is
\[
p^j+2-c-2j.
\]
As \(j\) increases by one, this quantity increases by
\[
(p-1)p^j-2>0
\]
for \(p\ge11\). Since the function increases within each interval, no later degree can give a smaller value. This proves the criterion.

## Consequences

For the published cutoff, \(p=11\), \(c=4\), and \(N_0=23\):
\[
F_{11,4}(23)=23+3-4-2=20,
\]
and the next jump gives \(121-4-2=115\). Thus the omitted tail is indeed in \(11^{20}\mathbb Z_{11}\), conditional on (1).

If the actual scalar budget is one valuation worse, \(c=5\), then \(N_0=24\) works:
\[
F_{11,5}(24)=24+3-5-2=20.
\]
So retaining one additional degree (through degree 23 rather than degree 22) restores the same \(p^{20}\) tail conclusion. The same statement holds for every \(p\ge11\), since the first omitted degree 24 still has logarithmic floor 1 and the next jump is much larger.

More generally, the exact minimum retained degree can be found by testing (3) for successive \(N_0\). This is a finite, deterministic calculation; no high-degree coefficient sampling is involved.

## What this changes in the research plan

1. The valuation threshold \(-4\) is the threshold for the *specific degree-22 truncation*, not an absolute threshold for the height-sieve method.
2. The exact \(\alpha_i\) valuations are still required. If they are worse than \(-4\), compute the corresponding \(c\), then recompute the required retained degree from (3).
3. This does not certify the extra retained coefficients modulo \(p^{20}\). Their finite-precision computation and boundary-factor precision propagation remain separate obligations.
4. If the required retained degree is computationally impractical, that is a genuine implementation limitation; it is not a logical failure of the all-order tail argument.

## Classification

**New technical lemma / exact robustness refinement.** It removes the unnecessary all-or-nothing interpretation of the \(-4\) scalar threshold and gives an exact cutoff test for any certified scalar valuation. It is conditional on the chartwise coefficient bound (1), and is not itself a proof of that bound or of the perfect-cuboid result.


## 2026-12-12 correction to the attempted scalar-budget application

The p-integrality result in [doc 69](69_general_rank_one_height_scalar_integrality_criterion.md) proves \(h_p(G),\log_p(G)\in p\mathbb Z_p\), but it does **not** prove \(v_p(h_p(G)/\log_p(G)^2)\ge-1\): the valuation of the logarithm may be greater than 1. Therefore the proposed substitution \(c=1\), the first-omitted-degree-20 conclusion, and the corresponding degree-19 retention claim are withdrawn.

The exact cutoff test (3) remains valid for any independently certified scalar budget c. At present, the published \(c=4,N_0=23\) implication remains the only justified cutoff for the rank-one rows from the available scalar data. See [doc 70](70_infinity_chart_and_improved_rank1_tail.md) for the valid sign-uniform infinity cancellation and conditional coefficient bound.
