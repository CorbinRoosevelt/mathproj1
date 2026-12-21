# ChatA: information-state-invariant learning process

**Research direction:** replace an indefinitely evolving hierarchy of meta-learners with one fixed learning process whose rule is applicable at every information state.

## 1. The proposed simplification

The previous recursive picture was
[
L_0,quad L_1=	ext{learner that improves }L_0,quad
L_2=	ext{learner that improves }L_1,quadldots
]
The new target is more economical. Seek one process (F) and one state space (Z) such that:
- (z_tin Z) records the information, model uncertainty, resources, and task-relevant memory currently available;
- a fixed transition/acquisition/decision rule is used at every time;
- new information changes (z_t), not the definition of (F);
- the same rule remains valid at low-information and high-information states.

This is **rule invariance**, not state invariance. The process may behave differently when it knows more, because its input state differs. What does not change is the rule that maps state to acquisition and task actions and updates.

This distinction avoids a misleading demand that the learner take identical actions regardless of what it knows. Such action-invariance would usually be irrational. The intended invariance is that the same state-conditioned rule handles every information level.

## 2. Minimal formal model

Let (z_tin Z) be a sufficient information state. It may include a posterior/belief, accumulated data, current hypothesis, remaining resources, and persistent environment state. Let (A) be acquisition actions and (D) task/decision actions. A single stationary learning process consists of fixed maps or kernels
[
q(damid z),qquad
K(dz'mid z,a,o),qquad
d(dumid z'),
]
with observation law
[
o_tsim G(domid z_t,a_t).
]
At each step, the same (q,K,d,G) are used. The information state evolves as observations arrive, but no new meta-level or replacement rule is installed.

If the environment/model is unknown, a Bayesian special case takes (z_t=(s_t,b_t)), where (s_t) is any physical/resource state and (b_t) is the posterior over a fixed model class. The posterior changes by the same Bayes operator after each observation. The acquisition/decision policy is one fixed function of the current belief state.

A stronger *information-refinement invariance* can be expressed by a family of refinement maps (R) between representations of information states. The process should commute with admissible refinements:
[
F'(Rz)=R(Fz),
]
with the appropriate corresponding map on outputs. This is a candidate structural condition, not yet a general definition: the domains, admissible refinements, and equality notion must be specified for each model. It is stronger than merely writing a time-independent program.

## 3. A precise established anchor: stationary optimal control

For a finite-state, finite-action, time-homogeneous discounted Markov decision process with bounded reward and discount (0<gamma<1), the Bellman optimality operator is a contraction. It has a unique fixed point (V^*), and there exists a stationary deterministic policy attaining (V^*).

Interpretation: the optimal decision rule need not be redesigned after every transition. It is one fixed mapping from current state to action, even though the state and hence the selected action can change over time.

For a partially observed process with a known model, the posterior belief is a sufficient state; the corresponding belief-state problem is again a fully observed control problem (with generally continuous state). This is the standard POMDP reduction. If the model itself is unknown but belongs to a fixed finite hypothesis family with a specified prior and known likelihoods, the posterior over model hypotheses can be included in the belief state; the resulting Bayes-adaptive problem has the same stationary-policy interpretation under the usual discounted finite assumptions.

These facts give a rigorous prototype for the user's proposed simplification. They do **not** yet establish that there is a best task-independent learning rule, nor that the correct sufficient state or prior can be chosen without external assumptions.

## 4. What “best” must mean

A fixed rule can only be called best relative to:
1. a class of environments/tasks or a prior/distribution over them;
2. an observation and intervention interface;
3. a performance criterion, including acquisition and computation costs;
4. resource constraints and horizon/discounting;
5. a comparator class of admissible learning processes.

For a fixed discounted model, “best” can mean Bellman-optimal. Across a declared model family, it can mean Bayes-optimal under a prior, minimax-optimal under a specified uncertainty set, or regret-optimal relative to a comparator class. These are different objectives and can select different rules.

There is no license to infer a universal optimum over arbitrary tasks. No-free-lunch phenomena and incompatible objectives remain. The narrower question is whether a *single stationary rule* is optimal or has a controlled approximation/regret guarantee over a meaningful, explicitly defined family of information states and environments.

## 5. Why this may dissolve the infinite regress

Suppose one fixed program implements:
- information acquisition;
- posterior/model-state update;
- task decisions;
- evaluation and resource accounting;
- any internal search or modification of its own hypotheses.

Then the process can improve its object-level behaviour without replacing its governing learning rule. It can discover a better model, strategy, or subroutine as data, represented inside (z_t), changes. The program is fixed while its state and outputs evolve.

This does not prove that all meta-learning can be internalized without loss. If the process changes its own code, evaluator, representation language, or resource semantics, those changes must either be represented as state/actions within the fixed outer process or treated as a change of process. The latter reopens the hierarchy. The former gives a precise target: make the outer process fixed and account for all internal self-modification as transitions in an enlarged but explicitly specified state.

A fixed universal interpreter with a changing program-description state is one possible architecture, but its language, semantics, resource bounds, and evaluation protocol remain commitments. This route must not be mistaken for eliminating all foundations.

## 6. Discriminating tests

The proposed direction should be tested against four cases:

**A. Information accumulation, same rule.** A posterior changes after observations, but the policy (q(amid b)) remains one fixed function. Verify that no time-indexed policy replacement is needed.

**B. New information changes the optimal action.** Construct two belief states where the same fixed policy chooses different acquisition actions. This demonstrates rule invariance without action invariance.

**C. Model/representation change.** A learner invents a new hypothesis or program. Can this be represented as a state transition within the original fixed process, with all costs and semantics accounted for?

**D. Genuine outer-rule change.** Give an example where no state augmentation over the declared state space reproduces the altered evaluator or action interface. This identifies when the “one fixed process” proposal fails rather than assuming it always works.

## 7. Relation to the symmetry programme

Level-shift symmetry asked whether (L_{n+1}) is behaviorally equivalent to (L_n). The present proposal is more radical and potentially simpler: perhaps the levels are not separate objects in the first place. They are descriptions of successive internal states or capabilities of one stationary process.

If a fixed process exists, the relevant invariant is not necessarily a symmetry between levels. It may be invariance of the transition law under time translation and information-state refinement. The level-shift quotient then becomes secondary: the infinite stack disappears because the model never introduces a new governing process at each level.

The symmetry note remains useful as an audit of when internal coordinates can be removed. It should no longer dictate the main research direction.

## 8. Current decision and next theorem target

**GO — narrow and test this formulation first.** The primary candidate is an information-state Markov process with one stationary acquisition/update/decision rule. Begin with finite Bayesian adaptive control, then ask what additional structure is needed for a task-family-level guarantee.

The next theorem target is not “there exists a universal best learner.” It is:

> Give necessary and sufficient conditions on a controlled information process under which one stationary rule is optimal simultaneously for every time and every reachable information state in a declared model family.

For the finite discounted case, standard Bellman theory supplies a baseline. The genuinely interesting extension is to characterize when a single rule remains optimal across a family of priors/models or under model misspecification, while acquisition changes what can be known and interventions alter persistent state.

**Falsification condition:** if two reachable information states require incompatible choices that cannot be represented by one state-conditioned stationary policy on any justified sufficient state, the proposed invariant-process reduction fails for that model. Do not hide the incompatibility by adding arbitrary state variables after the fact.
