# Bounded frontiers for optimal triple systems

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.2.0](https://github.com/Kohze/kleitman-west-bounded-triples/releases/tag/v1.2.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-bounded-triples/releases/download/v1.2.0/Bounded-Frontiers-for-Optimal-Triple-Systems.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/Bounded-Frontiers-for-Optimal-Triple-Systems.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/Bounded-Frontiers-for-Optimal-Triple-Systems.bib) · [Download all files](https://github.com/Kohze/kleitman-west-bounded-triples/releases/download/v1.2.0/Bounded-Frontiers-for-Optimal-Triple-Systems-source.zip)

Every shifted optimal triple system has bounded frontiers. For fixed rank r at least three, in every fixed density interval strictly between one half and one, at least a constant times n^(r-1) sizes admit three pairwise nonisomorphic shifted optima. At least a constant times n^(r-2) sizes admit four.

The asymptotic statements use companion preprints. No effective starting dimension or upper bound on the number of unshifted optima is given.

## Changes in v1.2.0

Adds a quantitative lower bound in every fixed density interval strictly above half and shows that distinct frontier sizes can occur at the same optimum. The new tests include an explicit small-ground failure. [Previous edition](https://github.com/Kohze/kleitman-west-bounded-triples/releases/tag/v1.1.0).

## Formal checks

The formal checks cover selected score identities, volume prices, inequalities and multiset cancellation. The structural reductions and counting limits are written arguments.

[TieLifts.lean](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/lean/TieLifts.lean) (5) · [TripleShapes.lean](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/lean/TripleShapes.lean) (17)

The [Lean log](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/evidence/lean.txt) records 22 axiom reports, module source hashes and kernel replay. The main theorems rely on the written proofs.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The original numerical checks use only the standard library.

```text
python -B checks/triple_shapes.py
```

The program directly recounts edges in small constructions and compares integer diagrams for 3 to 23 cells by testing breakpoints and crossings.

### New numerical checks

The first script compares explicit ties with the score table and checks the lifts. The second recounts 155 systems, including four-way ties, and exhibits a better competitor at size 593 on 20 letters.

Run from the top of a fresh source copy. These programs use the Python standard library. The expected JSON results are in [evidence](https://github.com/Kohze/kleitman-west-bounded-triples/tree/v1.2.0/evidence).

```text
python -B checks/lower.py
python -B checks/multiplicity.py
```

### Kernel replay

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Earlier audit programs

Run from the [audit directory](https://github.com/Kohze/kleitman-west-bounded-triples/tree/v1.2.0/audit) of a fresh source copy using Python 3.11 with assertions enabled. The output files are supplied. Some commands regenerate them.

The extra calculations use the versions in [requirements.txt](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.2.0/requirements.txt). The dimension-24 dynamic program requires several GB of RAM. Use the supplied score table to skip that calculation. For the short certificate at 376 triples, run just the first command. It uses the standard library. Its upper-bound stream comes from the [published triple certificates](https://github.com/Kohze/kleitman-west-triples/blob/v1.0.0/evidence/triple_bounds_through_19.jsonl.gz). The longer search examines shifted systems in the lower half, including ties. Four is a lower bound on the general constant. The finite search does not show that it suffices in all dimensions.

```text
python -B quick_example.py
python -B triple_dp.py 24
python -B frontiers.py 24
python -B check_frontiers.py
python -B brute.py
python -B four.py
```

## Build the paper

Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error Bounded-Frontiers-for-Optimal-Triple-Systems.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
