# Prior work and scope of the comparison

The question in [Erdős problem 917(ii)](https://www.erdosproblems.com/917) is whether the leading coefficient for six colors is $1/4$. Theorem 1.2 would reduce the distance from the explicit Luo–Ma–Yang coefficient to $1/4$ from about 0.12389 to 0.07935. Its hypothesis covers all six-critical graphs. The comparison with $1/3$ refers to the density of a balanced complete tripartite graph. It implies no stability statement about the partitions of critical graphs.

## Public sources checked through 14 December 2026

| Public source | Comparison with the paper |
| --- | --- |
| [Problem and discussion](https://www.erdosproblems.com/forum/thread/917), [proof claims](https://www.erdosproblems.com/forum/thread/917/proof-claims) | The proof claim found in the search concerns twelve colors. It leaves the six-color case open. The displayed problem-page upper bound places a correction inside a factor of one half. The comparison below uses the original paper. |
| [Luo, Ma and Yang, Theorem 1.1 and Lemma 2.1](https://arxiv.org/pdf/2301.01656#page=3), [journal](https://doi.org/10.1017/S0963548323000238) | Their explicit $1/[36(k-1)^2]$ subtraction from the Turán edge count gives $191/576\approx0.33159722$ and $673/1800\approx0.37388889$. The proposed coefficients are lower by about 0.07160 and 0.04454 respectively. Their blocker argument is a direct antecedent of Lemma 6.1. |
| [Dirac](https://doi.org/10.1112/jlms/s1-27.1.85) and [Pegden, Theorem 1.3](https://arxiv.org/pdf/1101.4417#page=3) | Dirac's construction gives the lower coefficient $1/4$ at six colors. Pegden attains the same limiting density even with triangle-free graphs. Pegden's five-color construction gives a lower coefficient of at least $4/31$. There is no corresponding claim of sharpness for $13/50$. |
| [Gao and Ma](https://arxiv.org/pdf/2205.14556) and [Wang, §2](https://arxiv.org/pdf/2611.26330#page=3) | Clique incidence and deletion-class tools have established antecedents. We make no priority claim for Lemma 2.1. |
| [Yu, 3 December](https://zenodo.org/records/24802080) | Bounds the smallest part under a three-part cross-nondegree assumption and exceptions. It does not give the unrestricted upper bound here. |
| [Public issue 1387](https://github.com/1337isnot1337/solved-conjectures/issues/1387), [fixed proof revision](https://github.com/1337isnot1337/solved-conjectures/blob/8e733bbc3936d8374820cef069f4a1e4ca0ed49c/research/erdos-917-six-critical/PROOF.md) | The 11 December discussion gives the binary two-color rectangle identity and tensor dimension count. It also discusses balanced and unequal conditional cases. The present four-count bound and those total-edge statements have different hypotheses and conclusions. |
| [Gu](https://hexagonmath.org/2612.00037v1), [nine-color claim](https://github.com/1337isnot1337/solved-conjectures/issues/1372) | These constructions concern larger chromatic numbers and leave the six-color case open. |
| [Razborov](https://doi.org/10.2178/jsl/1203350785) | Positive semidefinite flag methods are established. The claim of interest concerns the specific local inequalities and the resulting bound. |

## Attribution of the rank argument

The public December discussion supplies the binary rectangle identity and the dimension argument used in Lemma 5.1. We credit that work. Proposition 5.2 restricts the rows to control where the missing pairs lie. The unrestricted bound also uses the common-neighborhood estimates and the exact six-position calculation. The overlap in Lemma 5.1 alone cannot decide priority for those steps or the theorem.

## Limits of the search

The search covered problem listings, public discussions, arXiv papers, journal records and preprints. It found no matching or stronger unrestricted result in the sources examined. It did not exhaust forward citations, non-English literature or unindexed manuscripts. There is also an [unresolved attribution question](UPSTREAM.md) about earlier five-color work. We make no claim of priority or of a best known bound.
