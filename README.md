# A maximal pair of mutually orthogonal Latin squares of order 22

**A maximal pair exists at order 22.** We give explicit squares L and M and prove that no third Latin square is orthogonal to both. Other pairs of the same order can be extendable. The result settles the order 22 case among the possible exceptions in [Danziger, Wanless and Webb, Theorem 1.1](https://doi.org/10.1016/j.jcta.2010.11.011).

[English working paper (PDF)](paper/maximal-mols-22.pdf) · [LaTeX](paper/maximal-mols-22.tex) · [中文证明及方阵](docs/proof.zh.md) · [Reproduce the proof](BUILD.md) · [Review](verification/review.md)

The list of 3,196 common transversals is complete, and no 22 partition the board. Two SAT encodings establish these assertions. The repository distributes both squares, the list, a compressed exact-cover formula and DRUP proof, and regenerators for all 968 completeness refutations.

Shuo Zhang directed the project. Claude coordinated the search, proof and computational checks. GPT contributed to the research, reviewed the argument and prepared this English release. The result passed project final review. Lean formalization is deferred. External peer review is pending.

## Difficulty in our project

In our project this problem is rated **64/120, layer 4-low**.

**How we score.** The score rates the difficulty of the problem itself, as it stood before it was solved; it is not lowered by later tools (including our own methods) or by how quickly we solved it. It is subjective, with an error of about ±10. One AI model proposes the score and a model from another vendor challenges and adjusts it. The scale runs from 1 to 120 in six layers of 20 points, each split into low, medium and high thirds, with Millennium Prize problems at 120. Effort grows roughly by an order of magnitude per layer. Solved famous problems are placed by their difficulty before they were solved. Calibration points: Elizalde's Conjecture 6.2 ≈ 52 and Chen–Lin's Problem 6.2 ≈ 58.

| Layer | Score | Typical effort | Reference examples |
| --- | --- | --- | --- |
| 1 | 1–20 | Textbook exercises | — |
| 2 | 21–40 | Hours to days for a strong competitor | Hard olympiad problems |
| 3 (low / medium / high) | 41–47 / 48–53 / 54–60 | Weeks to months for a strong PhD student or an expert | Problems posed at the end of papers; problem-column and Kourovka-type problems |
| 4 (low / medium / high) | 61–67 / 68–73 / 74–80 | Months to years for experts, or large computations | R(4,5) = 25; nonexistence of a projective plane of order 10 |
| 5 (low / medium / high) | 81–87 / 88–93 / 94–100 | Open for decades; breakthroughs by top teams | Sensitivity conjecture; four colour theorem; bounded prime gaps |
| 6 (low / medium / high) | 101–107 / 108–113 / 114–120 | Central problems open for 50–100+ years up to Millennium level | Mordell conjecture; Fermat's Last Theorem; Poincaré conjecture |
