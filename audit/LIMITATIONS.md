# Scope and limitations

## What remains open

[Erdős problem 917(ii)](https://www.erdosproblems.com/917) asks whether the maximum number of edges in a six-critical graph is asymptotic to $n^2/4$. The proposed unrestricted bound leaves a gap of about 0.07935 in the leading coefficient. The [literature comparison](PRIOR_WORK.md) establishes no claim of priority.

| Result | Scope |
| --- | --- |
| Theorem 1.1 | The coefficient $13/50$ is asymptotic. The six-color consequence needs a vertex of degree $n-o(n)$. |
| Theorem 1.2 | The bound includes an additive $16n$. The leading coefficient is below $1/3$. This does not give a strict bound of $n^2/3$ at every order. |
| Proposition A.3 | The quarter coefficient requires the stated cover and nondegree conditions and $o(n)$ vertices outside the cut. |
| Proposition B.1 | The estimate counts only edges across $AB,AC,BC,AD$. Edges across $BD,CD$ and inside the parts are omitted. |

## What the programs establish

The [verification suite](../verification/README.md) checks arithmetic in Lemma 4.1, the finite certificate in Section 7 and the box subdivision in Appendix B. It has no procedure for deciding whether an arbitrary graph satisfies the structural inequalities used in the paper. The earlier five-color error illustrates why correct numerical calculations alone are insufficient.

No independent referee report or proof-assistant formalization is available. The [dependency table](CLAIMS.md) identifies three points of particular importance for review.

1. In Lemma 4.1, the degree-class deduction and the residual deduction must fit within the allowance of each vertex.
2. In Proposition 5.2, the rank bound must survive restriction to the selected rows. The argument uses both original and cleaned adjacency.
3. In Appendix B, each cost function needs one fixed graph across deletion rows. The final inequalities must use the same limiting parameters.

## Prospects for formal verification

A first stage could formalize endpoint equality, clique removal and the palette recurrence, then derive the scalar hypotheses of Lemma 4.1 from the graph. For six colors the corresponding steps are the restricted binary rank inequality and a proof that the finite checker covers sampling with replacement, including repeated vertices. The harmonic argument can be checked separately. No formalization is included.
