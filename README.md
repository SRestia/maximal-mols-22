# A maximal pair of mutually orthogonal Latin squares of order 22

**A maximal pair exists at order 22.** We give explicit squares L and M and prove that no third Latin square is orthogonal to both. Other pairs of the same order can be extendable. The result settles the order 22 case among the possible exceptions in [Danziger, Wanless and Webb, Theorem 1.1](https://doi.org/10.1016/j.jcta.2010.11.011).

[English working paper (PDF)](paper/maximal-mols-22.pdf) · [LaTeX](paper/maximal-mols-22.tex) · [中文证明及方阵](docs/proof.zh.md) · [Reproduce the proof](BUILD.md) · [Review](verification/review.md)

The list of 3,196 common transversals is complete, and no 22 partition the board. Two SAT encodings establish these assertions. The repository distributes both squares, the list, a compressed exact-cover formula and DRUP proof, and regenerators for all 968 completeness refutations.

Shuo Zhang directed the project. Claude coordinated the search, proof and computational checks. GPT contributed to the research, reviewed the argument and prepared this English release. The result passed project final review. Lean formalization is deferred. External peer review is pending.
