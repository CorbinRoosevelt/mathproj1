# Typed Relation Index — Exact Prototype Experiment

**Status:** exact synthetic prototype; not a general connection-discovery result.

## 1. Question

Can a typed inverted index reduce candidate-pair generation cost relative to all-pairs comparison, while exposing the recall cost of suppressing common features?

The prototype is implemented in research/typed_relation_index.py and tested in research/tests/test_typed_relation_index.py.

## 2. Synthetic construction

Create 120 information items:

- 100 items form 50 planted cross-domain pairs. Each pair shares one unique structural feature, but its two members have disjoint lexical terms.
- 20 additional items share a broad structural feature, mechanism:conservation-law. One pair among these 20 is also a planted important relation; the other items act as distractors for that broad feature.
- All 120 items share a ubiquitous context:general feature.

There are 51 planted positive pairs in total. The feature extractor is assumed to have supplied the lexical and structural features. This experiment therefore evaluates indexing and candidate generation, not feature extraction, hypothesis truth, or relation verification.

## 3. Exact results

The all-pairs baseline has

\[
\binom{120}{2}=7140
\]

candidate pairs.

| Method | Candidate count | Precision | Recall |
|---|---:|---:|---:|
| Lexical-only index, max document frequency 10 | 0 | 0 (empty set) | 0 |
| Structural mechanism index, max document frequency 10 | 50 | 1 | \(50/51\) |
| Structural mechanism index, max document frequency 20 | 240 | \(51/240\) | 1 |
| All typed features, no frequency cap | 7,140 | \(51/7140\) | 1 |
| Top 50 by inverse document frequency, no cap | 50 | 1 | \(50/51\) |

All values are exact. The regression suite checks candidate counts, precision/recall, deterministic ordering, and invalid-input handling.

### Why the trade-off occurs

- Each rare planted pair has one shared structural feature with document frequency 2, contributing weight \(1/2\).
- The broad positive pair shares a feature with document frequency 20, contributing \(1/20\).
- Every pair also shares the ubiquitous context feature with document frequency 120, contributing \(1/120\).
- Thus the 50 rare pairs rank ahead of the broad positive pair under inverse-frequency scoring.
 The top-50 row is a **post-generation truncation**: the implementation still generated, scored, and sorted all 7,140 pairs. It reduces the number sent to a later verification stage, not the cost of candidate generation itself.
- A max-DF threshold of 10 produces only the 50 rare candidates but loses the broad relation.
- Raising the threshold to 20 recovers the broad relation but adds all \(\binom{20}{2}=190\) pairs from its posting list, for 240 candidates total.
- With no frequency cap, the ubiquitous context feature generates every possible pair.

The experiment demonstrates a concrete tension: selective features can yield high precision and low candidate volume, while a genuine broad mechanism may live in a high-frequency posting that naive pruning discards.

## 4. An indistinguishability boundary

There is a simple finite limit behind the broad-feature failure. Suppose a posting list contains \(k\) items, the only available signal is that all \(k\) share the same feature, and any one of the \(\binom{k}{2}\) pairs could be the important relation. Under this representation, all pairs are symmetric. A deterministic candidate generator that emits fewer than all pairs cannot guarantee recall 1 over all possible placements of the positive pair. A uniformly random set of \(m\) candidates has recall \(m/\binom{k}{2}\) for a single uniformly located positive pair.

Thus the cost of recovering a relation supported only by an uninformative common feature is not merely a poor ranking choice. Without another discriminating feature, invariant, constraint, or query, perfect recall requires enumerating all pairs in that posting. The practical goal is to find additional structure that breaks the symmetry—not to assume a clever index can extract information that the representation does not contain.

## 5. What this establishes — and what it does not

It establishes only that, on this constructed dataset and with the supplied typed features, an inverted index plus a document-frequency threshold can reduce candidate count dramatically, and that the threshold changes recall.

It does **not** establish that:

- structural features can be extracted reliably from arbitrary information;
- the proposed feature vocabulary contains all important relations;
- inverse document frequency is the best candidate score;
- high-frequency features are generally unimportant;
- typed indexing dominates all-pairs search across real tasks;
- candidate generation alone validates a relation.

The lexical-only failure is deliberate: the paired items use different surface terms but share a supplied structural feature. It shows why lexical similarity alone can miss a structural relation, not that every cross-domain analogy can be represented by the current feature schema.

## 6. Next experiments

1. Vary the number and frequency of planted broad mechanisms; measure the precision/recall frontier as max_df changes.
2. Add multiple independent feature types and measure whether complementary indexes recover relations missed by any single index.
3. Include feature-extraction noise and omitted features; distinguish candidate-generation failure from representation failure.
4. Add higher-order planted relations that require joins across three or more items.
5. Compare inverse document frequency, learned ranking, semantic nearest-neighbor retrieval, all-pairs, and hybrid candidate generation at matched compute budgets.
6. Evaluate cost per **validated** relation, not just cost per generated pair.

The next important step is not to optimize the score further on this toy construction. It is to test whether the same architecture retains recall when the relation vocabulary is incomplete and feature extraction is noisy.
