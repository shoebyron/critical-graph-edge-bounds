# What the computation checks

Run `python3 -B verification/run.py` from the repository root. The test environment used CPython 3.12.16. The scripts read one local JSON file and print to standard output. They need no installed packages. The runner executes all three checks and propagates failures. It works with Python optimization enabled. Use a fresh directory containing the delivered files to avoid module shadowing.

## Five colors

[five.py](five.py) checks all 16 four-pin patterns, polynomial identities at three values of each variable for polynomials of degree at most two per variable, and the rational inequalities at the end of Lemma 4.1. It also preserves a countermodel to the old scalar inference. Forward differences independently reconstruct the ten historical Bernstein coefficients. The paper uses no quartic. The scalar countermodel is **not a graph**.

## Six colors

[six.py](six.py) reads [certificate.json](certificate.json). Divide the multipliers and matrix entries by the integer denominator. The matrix order, meaning of every index, adjacency convention and score are in Section 7. The input contains no solver instructions. The proof can be checked without rerunning a search.

- Require exact integer data, dimensions, symmetry and multiplier signs. Compute a rational unit-lower-triangular factorization with positive diagonal pivots and reconstruct each matrix.
- Enumerate 32,768 binary edge sets and reject the 172 containing a five-clique. Generate relabelings under all 720 permutations and give each orbit a unique name from its degree-sorted labelings. Average distinct words in each orbit by exact fractions. For comparison with the earlier programs report the least unrestricted word in each orbit.
- Check the exact target on **every** orbit and equality just at representative 31. The two matrix indices refer to independent blocks given the root. Disabled roots contribute zero. Check both affine endpoint tests, the large-neighborhood branch and the full linear cost.
- In memory separately corrupt a pivot, symmetry, a multiplier sign, the error budget and the empty-graph score. Each must fail at its designated test. Unchanged data can be verified against the root manifest.

The conditional identities for the indicator polynomials and the graph inequalities are hand arguments. The enumeration alone cannot establish them. In particular this is a finite sampling computation with replacement. The 150 objects are six-position adjacency types, not a catalogue of critical graphs.

## Harmonic appendix

[harmonic.py](harmonic.py) uses exact integers to cover a three-dimensional box. It eliminates the fourth variable by affine interpolation in each box. Every cut is a necessary condition for feasibility. An unresolved unit box is an error. The two children include their shared boundary. The program checks the size of the full binary tree. In the control it increases the miss allowance by 1/4, making the relaxed inequalities feasible at $s=d=1/2$, $t=k=0$, and requires the cover to fail. The claim that the graph implies the inequalities still requires mathematical review.

## Compare the output

Run the following commands from the repository root on a system with diff and sha256sum. The manifest covers the files as distributed. Check it before rebuilding the paper.

```sh
sha256sum -c SHA256SUMS
python3 -B verification/run.py > actual.txt
diff -u verification/expected.txt actual.txt
```

A successful run ends with `PASS (finite arithmetic only)` and the comparison prints nothing. The [audit](../audit/AUDIT_REPORT.md) describes earlier cross-checks.

## Rebuild the paper

Use a TeX Live installation with the AMS classes, Latin Modern, mathtools, booktabs, microtype, geometry, xcolor, url and hyperref. Start at the repository root. The commands write into a separate build directory.

```sh
mkdir -p build
cp paper/CriticalGraphEdgeBounds.tex build/
cd build
for pass in 1 2 3
do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error CriticalGraphEdgeBounds.tex || exit 1
done
```

The included PDF has 16 pages. It was built with pdfTeX 1.40.26 (TeX Live 2025/dev), `SOURCE_DATE_EPOCH=1797206400` and `FORCE_SOURCE_DATE=1`. No EPS conversion is required. PDF bytes can vary with the TeX installation.
