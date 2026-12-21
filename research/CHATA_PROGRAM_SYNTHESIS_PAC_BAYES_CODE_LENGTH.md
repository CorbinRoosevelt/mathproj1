# Program-synthesis interpretation of PAC-Bayes meta-learning

**Status:** standard corollary of the PAC-Bayes bound; precise encoding of data-dependent candidate generation.  
**Question:** does generating a new learning procedure after seeing data necessarily violate a fixed-class generalization guarantee?

## 1. Fixed universal program language

Fix, before observing evaluation tasks:
- a prefix-free universal programming language/interpreter \(U\);
- a task protocol and loss evaluator;
- a resource cap, with timeout/failure assigned a bounded loss;
- an iid task distribution \(\mu\).

Let \(\mathcal P\) be the countable set of valid programs. Each program p denotes a complete meta-policy \(\phi_p\), including its object learner, information-acquisition rule, update mechanism, and stopping/resource policy. Programs that fail to produce a valid policy within the cap can be mapped to a fixed fallback policy with loss 1.

Because the valid program set is prefix-free, Kraft's inequality gives
\[
\sum_{p\in\mathcal P}2^{-|p|}\le1.
\]
Assign prior mass \(P(p)=2^{-|p|}\) to each valid program and place any remaining mass on a fixed dummy policy. This is a normalized prior fixed before the sample.

For task \(\tau\), let \(Z(p,\tau)=Z(\phi_p,\tau)\in[0,1]\). Define
\[
R(p)=\mathbb E_{\tau\sim\mu}Z(p,\tau),\qquad
\widehat R_S(p)=\frac1m\sum_{j=1}^m Z(p,\tau_j).
\]

## 2. Data-dependent program synthesis is covered

Let a synthesis algorithm inspect the sample S and output any valid program \(p_S\). This output may be entirely new relative to the finite list of candidates the researcher had explicitly written down before seeing S. Nevertheless, it is still an element of the fixed countable universal language.

Apply the PAC-Bayes-Hoeffding theorem to the data-dependent point posterior \(Q_S=\delta_{p_S}\). Since
\[
\mathrm{KL}(\delta_{p_S}\Vert P)
=\log\frac1{P(p_S)}
=|p_S|\log2,
\]
with probability at least \(1-\delta\), simultaneously for all sample-dependent program choices,
\[
\boxed{
R(p_S)\le\widehat R_S(p_S)
+\sqrt{\frac{|p_S|\log2+\log(1/\delta)}{2m}}.
}
\]
The simultaneous event is crucial: the program can be synthesized after inspecting the same sample used to compute its empirical risk. The price is its description length under the precommitted code.

This is not a new PAC-Bayes theorem. It is the direct program-code specialization of the standard bound.

## 3. What “new procedure” means here

The result distinguishes two meanings:

1. **New candidate relative to the researcher's current shortlist:** allowed. The synthesizer may output a program not previously enumerated in the working candidate list, because the prior already covers the entire fixed language.
2. **New candidate outside the predeclared language/interpreter/evaluator:** not covered. If the learner changes the semantics of the language, resource accounting, task protocol, or loss evaluator after seeing the data, the fixed-prior proof does not automatically apply.

Thus a sufficiently expressive fixed universal language turns data-dependent program invention into data-dependent selection over a countable class. It does not eliminate the need to choose a language, interpreter, prior, and evaluation semantics.

## 4. Important limitations

- **Computability boundary:** this covers policies denoted by valid finite programs in U. It does not cover arbitrary noncomputable policies or procedures requiring an unprovided oracle.
- **Description-length penalty:** a program that memorizes the sample by embedding it can have length proportional to the sample size, making the bound vacuous. The theorem rewards compression only when the synthesized procedure has a short code relative to its empirical performance.
- **Resource semantics:** runtime, memory, query count, and computation must be capped or included in bounded loss. A short program that runs indefinitely is not a valid low-cost learner.
- **Evaluation semantics:** the task distribution and evaluator must be fixed. Changing the benchmark or scoring rule after seeing results is not covered.
- **Prior semantics:** the universal interpreter and code must be fixed independently of the evaluation sample. Choosing among many interpreters after seeing the sample requires a higher-level complexity penalty or separate data.
- **Strict improvement:** this is a generalization bound, not automatic evidence of improvement. A baseline comparison still needs a true margin larger than the relevant estimation penalties, or a direct paired-risk analysis.

## 5. Recursive meta-learning interpretation

A program may itself implement a synthesizer that writes programs for object-level learners, or a meta-synthesizer that modifies that synthesizer. From the outer evaluation perspective, the whole recursive stack is simply the behavior of one finite program p. The code-length bound controls its complete task-level loss, regardless of the internal recursion, provided execution terminates within the declared resource cap.

This is a precise sense in which finitely described recursive learning procedures can be placed in one common comparison class. It does **not** show that the recursive hierarchy collapses to a simple optimal learner, that the shortest program is best, or that an appropriate universal prior is uniquely determined.

## 6. Research implication

The broad claim “a learner cannot invent a new procedure while retaining a fixed-class guarantee” is too strong. It can invent new programs inside a fixed universal language; PAC-Bayes pays for the resulting code length. The sharper unresolved question is whether one can justify or learn the language/prior/evaluator itself without simply moving the unexamined assumptions up one meta-level.

That is where a genuine recursive-foundation problem remains: can the choice of representation language and complexity prior be made endogenous while retaining a non-vacuous external guarantee, without presupposing a higher-level language and prior that already solve the same problem?


## 7. Asymptotic oracle over all programs in the language

Because every valid program has positive prior mass, the countable-class almost-sure consistency result also applies to \(\mathcal P\). If at sample size m a procedure returns a measurable \(\eta_m\)-approximate minimizer of the code-length-penalized empirical criterion, with \(\eta_m\to0\), then
\[
R(p_m)\longrightarrow\inf_{p\in\mathcal P}R(p)
\quad\text{almost surely}.
\]
This is the strongest simple “average-best” statement available from this setup: asymptotic optimality relative to all resource-valid computable programs in the fixed universal language, for one fixed task distribution and evaluator. It does not include noncomputable policies, and it does not imply that the penalized search can be carried out computably or efficiently. See research/CHATA_COUNTABLE_META_POLICY_ASYMPTOTIC_ORACLE_CONSISTENCY.md for the proof.
