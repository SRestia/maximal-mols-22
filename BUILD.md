# Reproducing the order-22 result

Use Linux with Python 3, g++, gzip, GNU coreutils and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). Compile drat-trim using its Makefile and place the resulting executable on PATH. Run the following from a clean checkout, using ordinary Python with assertions enabled.

~~~sh
sha256sum -c SHA256SUMS.txt
cd verification
python3 check_pair.py
python3 verify_py.py FOUND_pair.txt FOUND_common_transversals.txt
python3 check_cubes.py --checker drat-trim --jobs 4
~~~

The first Python program derives the squares from the printed formulas and checks the translation used in the proof. The second checks Latinness, orthogonality, transversal validity and searches for a partition. Each stored transversal is a row-indexed list of column numbers. The last command builds the completeness prover and checks new refutations for all 968 cases. Each output line ends in VERIFIED.

Check the exact-cover certificate for the listed transversals and optionally regenerate it byte for byte. Keep the scratch directory on a filesystem with space for both uncompressed CNFs.

~~~sh
scratch=$(mktemp -d)
gzip -dc cert/FOUND_cover.cnf.gz > "$scratch/cover.cnf"
drat-trim "$scratch/cover.cnf" cert/FOUND_cover.drup
python3 cover_proof.py FOUND_pair.txt FOUND_common_transversals.txt "$scratch/new.cnf" "$scratch/new.drup"
cmp "$scratch/cover.cnf" "$scratch/new.cnf"
cmp cert/FOUND_cover.drup "$scratch/new.drup"
~~~

The expected checker result is `s VERIFIED`. To compile the English paper, run `pdflatex -no-shell-escape -halt-on-error maximal-mols-22.tex` twice from the paper directory. [Release verification record](verification/review.md)
