# Proof dependencies and review questions

Section numbers refer to [the paper](../paper/CriticalGraphEdgeBounds.pdf). The tables identify the steps that need mathematical review.

## Shared inputs

| Paper | Status and first test |
| --- | --- |
| §2, Lemma 2.1 | Known method. Test the functional separately on intact cliques and cliques through the deleted edge. Only an upper bound on the union of their edges is needed. |
| Convention | Removing isolates gives a proper-subgraph-critical core. Only the original graph supplies rows. Each endpoint needs a blocker for every alternative label. |

## Theorem 1.1

| Paper | Necessary inference |
| --- | --- |
| Lemma 3.1 | Recompute palettes after each row removal. The frozen set excludes the center. Majority only acts on palettes of size at most two. A repeated frozen color cannot exploit a later deletion. |
| Proposition 3.2 | Four labels are pinned. In the neighborhood case pin the fifth at the outside vertex. The remaining outside vertices cost at most $3r$. Discard triangles, keeping original degrees. Mark alternatives simultaneously. |
| Lemma 4.1, (2)–(3) | Two near-maximum choices suffice. Choose the second after excluding higher degrees. Bound exceptional incidences at the first vertex and the selected edge. See the [correction](AUDIT_REPORT.md). |
| Lemma 4.1, (4)–(5) | Residual and coefficient estimates. Check vanishing thresholds before taking limits, then check the endpoint losses per edge and the final rational margins. |
| Transfer | At most $(r+1)n$ edges outside the neighborhood. Applies when $r=o(n)$. No explicit remainder for $13/50$. |

The proof uses the palette lemma. It does not require the switching results of Appendix A. [five.py](../verification/five.py) checks only arithmetic.

## Theorem 1.2

| Paper | Necessary inference |
| --- | --- |
| Lemma 5.1 | See [prior work](PRIOR_WORK.md). Fixed spaces across all deletions. Restrict to actual edges after taking the tensor sum. |
| Proposition 5.2, (6) | Use original internal adjacency ranks and cleaned cross pairs. An internal edge plus two common neighbors and the third anchor would form an original five-clique through a surviving edge. The fifth-color blockers give a full-rank principal submatrix. |
| Proposition 5.2, localization | Distinguish unmatched rows from excess misses in matched columns. Rank must be controlled on the restricted row set. A bound on the full rectangle alone yields no such estimate. |
| (7) | Each positive part loses at most $2/n$. Correct the case of two negative factors. The symmetric last term avoids a hidden average over anchor orders. |
| Lemma 6.1 and (8)–(9) | Nonanchor maximum, independent common neighbors in the original graph, distinct witnesses, zero contribution of anchors to the second moment. The large branch needs only Turán and the first moment. |
| Table 1 and Lemma 7.1 | Given the root vertices the extension blocks are independent, even when the root repeats. Match the exact index and matrix order to [six.py](../verification/six.py). The maximum is for ordered density. |
| Conclusion | Double-check the sign of every multiplier. Divide the ordered bound by two before restoring up to $10n$ edges. |

## Structural appendices

| Paper | Main risk |
| --- | --- |
| Lemma A.1 | Fixed weights and grouped label status. Matched incompatible pairs are disjoint. Take the piece with increased energy, which may be the complement. |
| Lemma A.2, Proposition A.3 | The controls are fixed for each center even when the two colors vary. The local cover and ordinary nondegree requirements serve different purposes. |
| Proposition B.1, (11)–(14) | The cover from one good row and the minimum over all rows are different choices. Check tied dominant colors, vanishing $k$, and both cost functions. |
| (15) and dimension argument | Fix a single graph per cost function. Only the set of exceptional terminals is small. A walk starts in the recolored component for at least one summand. Missing coordinates at terminals vanish only on actual edges. |
| (16)–(17) | [harmonic.py](../verification/harmonic.py) checks the real box by exact endpoint bounds. Its validity depends on the common limiting parameters. |
