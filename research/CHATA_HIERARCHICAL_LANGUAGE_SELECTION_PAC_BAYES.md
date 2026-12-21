# Hierarchical language selection as one PAC-Bayes model

**Status:** standard hierarchical-prior corollary; addresses one level of the language/prior regress without claiming to eliminate it.  
**Question:** can a learner select not only a procedure but also its representation language after seeing data?

## 1. Countable family of candidate languages

Fix a countable family of interpreters/languages \(\mathcal L\) and a prior \(\Pi\) over it before evaluation. For each language L, let \(\mathcal P_L\) be its countable valid programs, with a conditional prior \(P_L\). A pair \((L,p)\) denotes a complete resource-capped meta-policy \(\phi_{L,p}\). The external task protocol, evaluator, and bounded loss \(Z(L,p,\tau)\in[0,1]\) are common and fixed.

Define the joint prior
\[
W(L,p)=\Pi(L)P_L(p).
\]
This is simply one prior over the countable disjoint union of all language-program pairs.

## 2. Data-dependent language and program selection

Let the evaluation tasks be iid from a fixed distribution \(\mu\). After seeing sample S, the learner may choose both \(L_S\) and \(p_S\), or any posterior \(Q_S\) over pairs. Applying the PAC-Bayes-Hoeffding theorem to W yields, with probability at least \(1-\delta\), simultaneously for every data-dependent posterior Q,
\[
R(Q)\le\widehat R_S(Q)
+\sqrt{\frac{\mathrm{KL}(Q\Vert W)+\log(1/\delta)}{2m}}.
\]
For a deterministic selected pair, this becomes
\[
R(L_S,p_S)\le\widehat R_S(L_S,p_S)
+\sqrt{\frac{\log(1/\Pi(L_S))+
\log(1/P_{L_S}(p_S))+
\log(1/\delta)}{2m}}.
\]
If the conditional program prior is a prefix-code prior, the penalty separates into language-description cost plus program-description cost.

## 3. What this resolves

The learner may now adaptively select among different:
- representation languages;
- policy/program syntax;
- internal update architectures;
- acquisition and stopping procedures.

It need not commit to one of these candidate languages as the winner before observing evaluation data. It must, however, commit to a hyper-prior over the entire candidate family before the evaluation sample. The hierarchy is mathematically one ordinary countable hypothesis class with a structured prior.

## 4. What remains external

The construction does not remove the need for a fixed outer prior W, a common external evaluator, and a fixed task distribution. It only makes the choice of an inner language data-dependent within a predeclared family. If the learner also invents a new language outside \(\mathcal L\), changes the evaluator, or changes the task protocol after observing results, the guarantee does not automatically apply.

One can add another level: put a prior over hyper-priors, evaluators, or task protocols, provided all candidates share a common external loss definition. But each added level must itself be encoded and evaluated from outside. The construction does not prove an infinite regress terminates in a uniquely correct prior.

## 5. Universal-machine coding perspective

A fixed universal interpreter can encode any computable candidate language/interpreter by a finite program. A self-delimiting description of the interpreter followed by a program for it yields a single code for the pair. Thus a countable family of computable languages can be embedded in one outer prefix language; the prior penalty charges for both interpreter and program descriptions.

Different choices of universal interpreter change description lengths by compiler overhead (the usual invariance phenomenon), not by an exact canonical zero. The additive constants can matter at finite sample sizes. Selecting among a predeclared finite/countable family can be charged explicitly through the hyper-prior; selecting the outer universal coding convention itself after seeing the data is not covered without yet another outer encoding/selection rule.

## 6. Research interpretation

This gives a rigorous, limited answer to “can a learner learn how to represent the space of learners?” It can select a representation language and a learner program jointly, with a complexity penalty, if both lie in a fixed countable meta-class and the evaluation protocol is external and stable.

The remaining foundational question is not merely “how do we add another meta-level?” The sharp version is: **is there a non-circular, task-independent principle that determines the outer language/prior/evaluator, or must every such choice remain relative to an external comparison framework?** The PAC-Bayes construction supplies a formal method for moving one level up; it does not answer that foundational question.
