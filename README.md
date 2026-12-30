# Bounded frontiers for optimal triple systems

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-bounded-triples/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-bounded-triples/releases/download/v1.1.0/Bounded-Frontiers-for-Optimal-Triple-Systems.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.1.0/Bounded-Frontiers-for-Optimal-Triple-Systems.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.1.0/Bounded-Frontiers-for-Optimal-Triple-Systems.bib) · [Download all files](https://github.com/Kohze/kleitman-west-bounded-triples/releases/download/v1.1.0/Bounded-Frontiers-for-Optimal-Triple-Systems-source.zip)

Every shifted optimal triple system has bounded frontiers. The rounded diagram near a complete family is a hook or consists of at most two rows. For every sufficiently large dimension a shifted optimum can have four maximal triples.

The asymptotic localization relies on companion preprints. The starting dimension is ineffective. The unrestricted classification of unshifted systems is outside the result.

## Changes in v1.1.0

Proves a lower bound of four for each frontier separately in sufficiently large dimensions. Includes a certificate at dimension 19 and a search retaining every tie through dimension 24. [Previous edition](https://github.com/Kohze/kleitman-west-bounded-triples/releases/tag/v1.0.0).

## Formal checks

The checks cover the score identities, volume prices and selected inequalities. Structural and limiting arguments are on paper.

[TripleShapes.lean](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.1.0/lean/TripleShapes.lean) (17)

The [Lean log](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.1.0/evidence/lean.txt) records 17 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The original numerical checks use only the standard library.

```text
python -B checks/triple_shapes.py
```

The program directly recounts edges in small constructions and compares integer diagrams for 3 to 23 cells by testing breakpoints and crossings.

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Additional checks in v1.1.0

Run from the [audit directory](https://github.com/Kohze/kleitman-west-bounded-triples/tree/v1.1.0/audit) of a fresh source copy using Python 3.11 with assertions enabled. The output files are supplied. Some commands regenerate them.

The extra calculations use the versions in [requirements.txt](https://github.com/Kohze/kleitman-west-bounded-triples/blob/v1.1.0/requirements.txt). The dimension-24 dynamic program requires several GB of RAM. Use the supplied score table to skip that calculation. For the short certificate at 376 triples, run just the first command. It uses the standard library. Its upper-bound stream comes from the [published triple certificates](https://github.com/Kohze/kleitman-west-triples/blob/v1.0.0/evidence/triple_bounds_through_19.jsonl.gz). The longer search examines shifted systems in the lower half, including ties. Four is a lower bound on the general constant. The finite search does not show that it suffices in all dimensions.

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
