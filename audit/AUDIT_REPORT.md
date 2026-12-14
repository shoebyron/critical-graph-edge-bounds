# Audit of the two bounds

The proofs in [the paper](../paper/CriticalGraphEdgeBounds.pdf) share a clique estimate. Neither theorem uses the other or either appendix. The [dependency table](CLAIMS.md) separates the graph arguments from the calculations that the [programs](../verification/README.md) check.

## Five colors and the correction in Lemma 4.1

In the notation of Lemma 4.1, let $I$ denote the limiting internal edge count of $B$ divided by $n^2$. The argument obtains

$$
2tI\le bL,\qquad 2I\ge2pt-L,\qquad b=1/2-q.
$$

The second inequality multiplied by $t$ gives $(b+t)L\ge2pt^2$. An earlier argument used $L\ge4pt^2/(b+2t)$. The latter is strictly stronger for positive $b,p,t$. For $t=p=1/12$, $q=0$, $b=1/2$, $I=1/168$ and $L=1/504$ both premises hold with equality. The claimed lower bound is $1/288$. This refutes the inference. It makes no assertion that a graph realizes those numbers.

The earlier quartic calculation and its ten Bernstein coefficients reproduce exactly. They depend on the invalid step and play no part in the proof here.

**Replacement in Lemma 4.1, equations (3)–(5).** The weaker bound is already sufficient to force $q>0$. For this sign the low and middle classes save at most $c=8q/5$ per vertex in the first degree estimate. On $B$ put $l_v=(q-g_v)_+$ and deduct only the residual $(l_v-c)_+$ in addition. A vertex in the low class uses $c$ first, one in the middle uses $c/2$, and the others use zero. In every case the total paid on $B$ is at most $l_v+o(1)$. Thus no deficit is counted twice.

On almost every internal edge the residuals sum to at least $2(t-c)-o(1)$. If their normalized sum is $R$, then $bR\ge2(t-c)I$. The copied-vertex triangle estimate forces $Dq+R<1/1200$, where $D=16/75-31t/25$. The internal-edge lower bound and the full allowance for $L$ force $Dq+R>29/27000$. The inequalities contradict each other. The gap between these constants is $13/54000$. The [arithmetic check](../verification/five.py) verifies the substitutions, margins, countermodel and discarded polynomial. The deductions from the degree classes require a separate mathematical argument.

## Six colors

The [dependency map](CLAIMS.md) records the hand deductions. The important distinction is between the original graph $G$ and its cleaned subgraph $H$. The deletion row, the internal sector rank and the absence of edges between appropriate blockers and same-color vertices all concern $G$. The sampled adjacency and the counts of missing cross pairs concern $H$. Merely knowing that $H$ is five-clique-free would not justify every use of original adjacency. Removing **all** edges of original five-cliques supplies what is needed.

Proposition 5.2 uses more information than the dimension count in Lemma 5.1. A global rectangle estimate alone loses information on which unmatched rows have few misses. Restrict the first mask space to those rows. Its nonzero internal columns can occur only at rows with many misses beyond their count of affected matched pairs. The two separate inequalities for the two sides then pay for the localized estimate. This supplies the factor four in the cubic inequality.

The common-neighborhood argument explicitly excludes anchors when choosing the maximum. If any common mass exceeds 0.262, the ordered bound is $0.658483+6/n$. Otherwise both moment errors are at most $1.24/n$ after multiplication by six. The certificate covers this second case.

| Exact check | Result |
| --- | --- |
| Positive definite matrices | 19, with exact rational reconstruction |
| Six-vertex words | 32,768 total, 172 rejected, 32,596 retained |
| Isomorphism classes | 150, all class means agreed with both earlier implementations |
| Maximum ordered mean | $9880500001/15000000000$, one maximizing orbit, least mask 31 |
| Ordered linear error | $11.295324486712/n$ |
| Restored linear coefficient | $10+11.295324486712/2=15.647662243356<16$ |
| Unordered quadratic coefficient | $9880500001/30000000000=0.32935000003333\ldots$ |

The maximizing word describes an adjacency pattern on six sampled positions. Equality for that word does not imply that a critical graph attains the bound.

## Checks against earlier calculations

The Python verifier reproduced the exact averages of all 150 classes from two earlier JavaScript implementations. It also checked the linear error directly. The input is the same [integer certificate](../verification/certificate.json). The earlier programs were available to the author of the Python checks.

A separate test of the sector inequalities in the earlier materials covered 18 graphs, 1,146 edge deletions and 1,444 surviving triangles. Only ten ordered sector pairs had a positive product in the test. This offers limited evidence for the case that needs the rank argument. The examples and the earlier programs are outside the verification suite here.

## Conditional results

The switching argument in Appendix A is a hand proof. For Appendix B, [harmonic.py](../verification/harmonic.py) excluded all 125,119 leaves in a tree of 250,237 boxes by integer arithmetic. Relaxing the miss allowance by $1/4$ left an unresolved box as expected. The calculation begins after the harmonic argument has produced two inequalities in the same parameters.

See the [scope and limitations](LIMITATIONS.md) and the [contribution record](UPSTREAM.md).
