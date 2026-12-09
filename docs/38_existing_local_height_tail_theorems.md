# Literature match: the logarithmic local-height tail is already known

Date: 2026-12-08

## Main finding

The coefficient shape used in Cipollini's terminal height sieve is not a new general phenomenon. A close and, in one formulation, essentially exact antecedent occurs in:

Jennifer S. Balakrishnan, Netan Dogra, J. Steffen Müller, Jan Tuitman, Jan Vonk,
**Quadratic Chabauty for modular curves: algorithms and examples**,
Compositio Mathematica 159 (2023), 1111–1152, DOI 10.1112/S0010437X23007170, arXiv:2101.01862.

Primary references:
- arXiv record: https://arxiv.org/abs/2101.01862
- published PDF, especially §4, Lemma 4.5 and Proposition 4.6: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C317E63BB0128EB3F2163621CA63E66E/S0010437X23007170a.pdf
- Searchable extracted statement: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C317E63BB0128EB3F2163621CA63E66E/S0010437X23007170a.pdf/div-class-title-quadratic-chabauty-for-modular-curves-algorithms-and-examples-div.pdf#page=24

They define a local quadratic-Chabauty function ρ=h-h_p on a residue disk. Lemma 4.5 bounds coefficients of the local height using explicit constants from the Hodge-filtration splitting and the relevant differential data. Proposition 4.6 then gives, for all sufficiently large i,

[
v_p(\rho_i)\ge -2\lfloor\log_p(i)\rfloor+c_1+\min\{c_2,c_3\}.
]

This is notably close to Cipollini's claimed
[
v_p(\operatorname{coeff}_N)\ge -4-2\lfloor\log_p(N+1)\rfloor.
]

The key structural feature is the same: the logarithmic loss comes from the local height expansion; all geometric/chart-dependent losses are concentrated in an explicit additive constant. Thus the right audit question is whether Cipollini's constants and charts imply the uniform lower bound (c_1+\min(c_2,c_3)\ge -4), or an equivalent direct estimate, for every chart used in the 968-fiber computation.

## Related general formulation

Juanita Duque-Rosero, Sachi Hashimoto, Pim Spelier,
**Geometric quadratic Chabauty and p-adic heights**, arXiv:2207.10389 / published version.

Their Proposition 5.2 gives, for the last ρ-1 coordinate power series in a geometric quadratic-Chabauty pseudoparametrization, a coefficient lower bound
[
v_p(a_n)\ge n-1-2\lfloor\log_p n\rfloor+v,
]
where (v) is an explicit constant determined by the local height data. They explicitly trace this to Balakrishnan et al., Lemma 4.5, with a coordinate change by a factor of p accounting for the linear (n)-term. This is not merely a generic analogy: it documents the exact provenance of the logarithmic term and the role of the explicit constant.

Primary references:
- arXiv: https://arxiv.org/abs/2207.10389
- published article: https://www.sciencedirect.com/science/article/pii/S0723086923000452

## What this does and does not settle for Cipollini

It settles the provenance of the *form* of the all-order logarithmic coefficient loss: it is established local-height analysis, not a new theorem discovered in our work.

It does **not** by itself prove that the 968-fiber package's particular ρ(T) satisfies the bound with constant -4. The remaining transfer/audit has to check:

1. The exact height normalization and the identity between the paper's ρ(T) and the relevant local quadratic-Chabauty height expression.
2. The local parameter and coordinate scaling on every finite, branch, and infinity chart.
3. The explicit constants corresponding to the Hodge splitting, differential coefficients, and residue-disk parametrization; establish a uniform lower bound at least -4.
4. Whether the α_i L_i^2 terms are already included in the local-height theorem's expression or need a separate coefficient estimate.
5. Whether the theorem's hypotheses (smooth good-reduction model, chosen splitting, integrality assumptions, and disk parametrization) hold on all package charts.
6. Whether finitely many small degrees below the asymptotic threshold (i_0) are checked separately, as required by the cited literature's eventual bound.

The branch and infinity charts are especially important: a theorem on a smooth integral residue disk cannot be transferred just by renaming the parameter. One must check that the chart map and height expression satisfy the same integral/analytic hypotheses and account for every scaling factor.

## Research-method correction

Do not continue proving a generic logarithmic tail estimate from scratch. Use Balakrishnan et al. Lemma 4.5 / Proposition 4.6 as the primary template, and Duque-Rosero–Hashimoto–Spelier Proposition 5.2 as the coordinate-scaled formulation. Once the companion proof file is available, map its constants and lemmas to these references line by line. Only derive a new lemma if a precise hypothesis or chart falls outside the published results.

No claim is made here that Cipollini's uniform constant -4 has already been verified. This note records a literature match and narrows the remaining task to a normalization-and-hypotheses audit.
