# Verification record

The project final review accepted the written argument subject to replay of both certificates. A fresh Linux build directory was used for the release checks on 6 December 2026 (GNU g++ 13.3.0, Python 3.12.3). The proof checker was drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985.

* The construction formulas regenerate the distributed squares. Each is Latin, and all 484 ordered pairs are distinct. Direct checking verifies the listed transversals. Simultaneous translation preserves the list of 3,196 entries.
* The completeness replay regenerated a formula and proof for each of the 968 symmetry cases, compared every formula against its saved digest, and checked every refutation with drat-trim. The [release log](complete/release-replay.txt) records 968 successes. The repository contains the generators for these proofs.
* The exact-cover replay regenerated the 3,196-variable, 3,144,862-clause formula and the 124,567-lemma proof. Both matched the distributed files byte for byte (after decompressing the formula). The independent checker reported `s VERIFIED`. A second Python search also exhausted its tree without finding a cover.

The two certificates establish maximality of the displayed pair. The 6 December prior-work search located the possible exception in Danziger, Wanless and Webb (2011), without finding an earlier solution for this order in the sources searched. External peer review is pending. [Original question, Theorem 1.1](https://doi.org/10.1016/j.jcta.2010.11.011)
