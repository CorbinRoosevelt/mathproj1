# Symmetry groups as a basis for constructional correspondence

**Status:** research synthesis and proposed next experimental direction. The mathematical tools described here are established; the proposed integration into a general correspondence-discovery procedure remains a research hypothesis.

## Central question

How much can the possible correspondences between two mathematical objects be constrained, predicted, or generated from the symmetry groups acting on those objects?

The answer is: often a great deal, but not from the abstract isomorphism type of the automorphism groups alone. The action of symmetries on the object's components, relations, operations, and constructions carries substantially more information.

## Established mathematical foundations

### 1. Automorphism groups

For a structure A, Aut(A) is the group of invertible self-maps preserving the specified structure. An isomorphism A ≅ B induces an isomorphism Aut(A) ≅ Aut(B) by conjugation.

The converse is generally false: abstractly isomorphic automorphism groups do not, without additional hypotheses, force the underlying structures to be isomorphic. The group records composition of symmetries, not the full way those symmetries act on every named part of the object.

Therefore, group-isomorphism is a useful compatibility signal and sometimes a strong invariant, but not a sufficient correspondence certificate.

### 2. Group actions retain more information

An action of G on A is a homomorphism G → Sym(A), or equivalently a family of transformations satisfying the action laws. The action records which elements are moved where.

For a transitive action, A is isomorphic to G/H for the stabilizer H of a chosen point. Thus orbit structure and stabilizers expose internal organization that the abstract group alone omits.

If two structures carry actions of the same group G, a map f:A→B is G-equivariant when

    f(g·a) = g·f(a)

for every g and a. Equivariance says that the correspondence respects the symmetry operations. It is a direct formal candidate for the user's idea that two components can be used in the same way within constructions.

If the acting groups differ, a homomorphism φ:G→H gives the generalized condition

    f(g·a) = φ(g)·f(a).

This permits symmetry-compatible correspondences that preserve, identify, or forget some symmetry operations.

### 3. Representations and intertwiners

A representation realizes a group action linearly, for example ρ:G→GL(V). A linear map T:V→W intertwines representations ρ and σ when

    T ρ(g) = σ(g) T.

An invertible intertwiner is an isomorphism of representations. Non-invertible intertwiners still reveal structure-preserving maps between representations.

Representation theory therefore supplies a rich family of computable and classifiable correspondence spaces, including invariant subspaces, decompositions, irreducible constituents, and spaces of intertwiners.

### 4. Categories of actions and reconstruction

One can organize G-sets, representations, or other actions into categories whose morphisms are equivariant maps. In suitable settings, the category of representations contains enough information to reconstruct the acting symmetry object (Tannakian/Tannaka–Krein reconstruction).

This suggests an important hierarchy:
- abstract symmetry group;
- a particular action of the group;
- the category of all relevant actions and equivariant maps;
- reconstruction data and additional structure.

Each level can contain more information than the preceding one.

## Why symmetry alone is not the whole answer

1. **Same group, different action.** A group can act on many non-isomorphic sets, spaces, or structures.
2. **Same abstract group, different embedding.** The representation/action map into the transformation group can differ substantially.
3. **Symmetry-blind structure.** A chosen structure may have a trivial automorphism group while still containing rich internal constructions.
4. **Symmetry breaking.** A correspondence may preserve only a subgroup, or preserve symmetry only after passing to a quotient.
5. **Non-invertible transfer.** Quotient maps and embeddings can be important even when they are not isomorphisms.
6. **Higher symmetries.** In categories and homotopy-theoretic settings, transformations between transformations can matter; ordinary groups may be too coarse, motivating groupoids, 2-groups, and higher group actions.

Consequently, symmetry should be treated as a powerful source of constraints and candidate correspondences, not as a universal complete invariant.

## A proposed symmetry-aware correspondence profile

For structures A and B, record at least:

- their automorphism groups (including relevant topology or algebraic structure when applicable);
- chosen actions on each relevant component or sort;
- orbit partitions and stabilizers;
- invariant relations, operations, and substructures;
- group homomorphisms between acting groups;
- equivariant maps and their kernels, images, fibres, and injectivity/surjectivity properties;
- intertwiners and representation decompositions where linear structure exists;
- which constructions commute with the candidate correspondence;
- what symmetry is preserved, identified, forgotten, or broken.

A candidate should not be declared interesting merely because groups are isomorphic or an equivariant map exists. The verifier should ask what nontrivial consequences become transferable.

## A useful generalization: compare actions, not just groups

A practical common framework is to search for:
- a common acting group G with actions on A and B;
- a pair of actions related by a homomorphism φ:G→H;
- a subgroup K whose actions are preserved by both structures;
- a quotient of one acting group that captures the shared effective symmetry;
- a groupoid/action-category correspondence when objects have multiple types or local symmetries.

This yields a graded spectrum: exact symmetry match, subgroup-compatible match, quotient-compatible match, partial equivariance, and finally correspondence with no useful symmetry compatibility.

The grading is descriptive, not an assumption that stronger symmetry preservation is always more mathematically valuable. A quotient can expose a deep invariant that a bijective symmetry match misses.

## Proposed experiments for the repository

### Experiment A: same group, different actions

Enumerate small finite G-sets for a fixed finite group G. Compare their orbit/stabilizer profiles and enumerate equivariant maps. Include actions with the same abstract acting group but distinct orbit decompositions.

Question: how much does the action profile improve discrimination over the abstract group label?

### Experiment B: group homomorphism-mediated transfer

Enumerate small finite groups G,H, homomorphisms φ:G→H, finite G-sets A and H-sets B, and φ-equivariant maps. Record kernels and images of φ and of the maps.

Question: can the system discover useful correspondences where exact group isomorphism fails?

### Experiment C: symmetry breaking and quotienting

Start with a structure and a symmetry group, then mutate one relation or operation to reduce the automorphism group. Track which subgroups remain and which candidate correspondences survive.

Question: can symmetry changes predict which parts of a construction remain transferable?

### Experiment D: compare symmetry certificates with construction certificates

For each generated candidate, separately test:
1. abstract group compatibility;
2. action compatibility;
3. equivariance;
4. preservation of selected operations/relations;
5. held-out term/context transfer;
6. nontrivial derived consequences.

This will reveal where symmetry is predictive, where it is insufficient, and whether it can reduce correspondence search.

## Sources and orientation

- Groups and group actions lecture notes: https://people.maths.ox.ac.uk/mcgerty/ImperialGRT.pdf
- Groups, representations, and equivariant maps (appendix): https://pure.uva.nl/ws/files/160261965/Thesis.pdf
- Baez, *Groupoidification*, discussion of transitive actions, stabilizers, and homogeneous spaces: https://math.ucr.edu/home/baez/groupoidification/
- nLab, representation theory: https://ncatlab.org/nlab/show/representation%2Btheory
- nLab, reconstruction theorem / Tannakian reconstruction: https://ncatlab.org/nlab/show/reconstruction%20theorem
- Morton and Picken, *Transformation Double Categories Associated to 2-Group Actions*: https://www.kurims.kyoto-u.ac.jp/EMIS/journals/TAC/volumes/30/43/30-43.pdf

## Provisional conclusion

The user's symmetry-group intuition is mathematically well-founded. The most promising unit of comparison is not merely a group G, but a structured action (G acting on an object and its constructions), together with equivariant maps and the consequences they preserve.

This is established mathematics at the level of group actions, representation theory, equivariant maps, and reconstruction. What remains open for this research programme is how to combine these tools into an efficient, open-ended procedure that generates candidate objects, predicts possible correspondences from symmetry data, rejects vacuous matches, and tests whether a correspondence transfers meaningful constructions.
