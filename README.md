# Edge bounds for five- and six-critical graphs from deletion colorings

Verification programs, exact certificate and audit for the paper in [`paper/`](paper/CriticalGraphEdgeBounds.pdf).

## The result

A graph is $k$-critical if its chromatic number is $k$ and deleting any edge lowers it. Let $f_k(n)$ be the maximum number of edges in a $k$-critical graph on $n$ vertices. We allow isolated vertices.

Erdős asked whether $f_6(n)=(1/4+o(1))n^2$. This is the second question in [Erdős Problem 917](https://www.erdosproblems.com/917). The lower bound comes from Dirac. Take two odd cycles of the same length and join each vertex of one to every vertex of the other. The resulting graph is 6-critical and has $n^2/4+n$ edges.

**Theorem 1.2 (six colors).** Every 6-critical graph on $n$ vertices has at most

$$
\frac{9880500001}{30000000000}n^2+16n
$$

edges. The leading coefficient is about 0.32935, below the limiting density $1/3$ of the balanced complete tripartite graph. The explicit upper coefficient in [Luo, Ma and Yang, Theorem 1.1](https://arxiv.org/pdf/2301.01656#page=3) is $3/8-1/900$, about 0.37389. The bound here applies without any assumption on the degrees or on a partition of the graph. Whether $1/4$ suffices remains open.

**Theorem 1.1 (five colors).** For 5-critical graphs,

$$
\limsup_{n\to\infty}\frac{f_5(n)}{n^2}\le\frac{13}{50}.
$$

The same proof gives the coefficient $13/50=0.26$ for 6-critical graphs with a vertex of degree $n-o(n)$. Dirac’s examples show why this leaves a gap. Each of their vertices has degree $n/2+2$.

Both proofs compare colorings obtained by deleting different edges. For five colors we count how many colors occur at each vertex when the deleted edges share an endpoint. For six colors we fix a triangle and count missing pairs between two sets of vertices determined by that triangle. An exact calculation on six sampled positions completes the proof.

Appendix A gives a quarter bound under additional conditions on a cut. Appendix B bounds four edge counts for graphs with three nearly joined parts. Neither appendix is used in the two main theorems.

## Contents

| Folder | What it holds |
| --- | --- |
| [`paper/`](paper/) | The paper as [PDF](paper/CriticalGraphEdgeBounds.pdf) and [LaTeX source](paper/CriticalGraphEdgeBounds.tex). |
| [`verification/`](verification/) | The [integer certificate](verification/certificate.json), Python programs, [expected output](verification/expected.txt) and [instructions](verification/README.md). |
| [`audit/`](audit/) | The [audit report](audit/AUDIT_REPORT.md), [proof dependencies](audit/CLAIMS.md), [prior work](audit/PRIOR_WORK.md), [provenance](audit/UPSTREAM.md), [limitations](audit/LIMITATIONS.md) and [changes](audit/CHANGES.txt). |

## Check the result

Run these commands from the root of the repository. The programs use Python 3.12 and its standard library. They need no solver or network connection.

```sh
python3 -B verification/run.py
sha256sum -c SHA256SUMS
```

The first command checks the finite calculations. The second checks the files against the manifest. See [verification/README.md](verification/README.md) for the individual tests and instructions for rebuilding the paper.

## What the audit records

| Check | Result |
| --- | --- |
| Arithmetic in the five-color proof | The identities and rational inequalities in Lemma 4.1 passed. The proof can be checked by hand. |
| Six-color certificate | All 19 matrices are positive definite. The 32,596 labeled graphs without a five-clique give 150 isomorphism classes. |
| Maximum permutation average | $9880500001/15000000000$. This is for ordered pairs. Divide by two for the edge coefficient. |
| Appendix B | Exact bounds excluded all 125,119 terminal boxes. |

The [audit](audit/AUDIT_REPORT.md) also records the correction of an earlier argument for Theorem 1.1 (five colors). The programs do not verify the graph-theoretic deductions. The paper has no independent referee report or proof-assistant formalization. The [provenance record](audit/UPSTREAM.md) identifies an earlier five-color report that was unavailable for review.

## Credits and license

The paper and repository are by [Excession](https://exsn.org). The common-neighborhood argument builds on [Luo, Ma and Yang, Lemma 2.1](https://arxiv.org/pdf/2301.01656#page=3). The two-color rectangle identity and the dimension count in Lemma 5.1 appear in the [11 December 2026 discussion of Problem 917(ii)](https://github.com/1337isnot1337/solved-conjectures/issues/1387). The paper uses a restriction to selected rows in Proposition 5.2. See [prior work](audit/PRIOR_WORK.md) for the comparisons and their limits.

The files in this repository are under the [MIT license](LICENSE).

## Use of AI tools

Human-directed research with AI tools produced the proposed arguments and the integer certificate. ChatGPT (OpenAI) wrote the paper and the verification programs, found a gap in the earlier five-color proof and derived the replacement estimate in Lemma 4.1. See [the contribution record](audit/UPSTREAM.md).

## Citation

Excession. *[Edge bounds for five- and six-critical graphs from deletion colorings](paper/CriticalGraphEdgeBounds.pdf).* December 2026. See [CITATION.cff](CITATION.cff).
