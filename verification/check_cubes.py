"""Regenerate each completeness refutation and check it against its CNF."""
import argparse
import hashlib
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--jobs", type=int, default=2)
parser.add_argument("--checker", default="drat-trim")
args = parser.parse_args()
root = Path(__file__).resolve().parent
data = [root / f"FOUND_{n}.txt" for n in ["L", "M", "common_transversals"]]
lines = (root / "complete/cube_results.txt").read_text().splitlines()
hashes = {tuple(map(int, line.split()[:3])): re.search(r"cnf_sha256=([a-f0-9]{64})", line)[1]
          for line in lines if line.strip()}
cubes = list(product([21, 0], range(22), range(22)))
if set(cubes) != set(hashes) or len(lines) != len(cubes):
    sys.exit("The reference table does not contain exactly the required 968 cubes")

with TemporaryDirectory() as build:
    prover = Path(build) / "prover"
    subprocess.run(["g++", "-std=c++17", "-O3", root / "complete/prove_cube.cpp",
                    "-o", prover], check=True)

    def check(cube):
        with TemporaryDirectory(dir=build) as scratch:
            cnf = Path(scratch) / "cube.cnf"
            drup = Path(scratch) / "cube.drup"
            units = [f"{r}:{c}" for r, c in zip([21, 0, 1], cube)]
            switches = [v for unit in units for v in ("--unit", unit)]
            subprocess.run([sys.executable, root / "complete/gen_complete.py", *data,
                            cnf, *switches], check=True, stdout=subprocess.DEVNULL)
            digest = hashlib.sha256(cnf.read_bytes()).hexdigest()
            if digest != hashes[cube]:
                raise RuntimeError(f"Wrong formula for {cube}")
            subprocess.run([prover, *data[:2], drup, *units], check=True,
                           stdout=subprocess.DEVNULL)
            check_run = subprocess.run([args.checker, cnf, drup, "-t", "20000"],
                                       capture_output=True, check=True)
            if b"s VERIFIED" not in check_run.stdout.splitlines():
                raise RuntimeError(f"Unverified refutation for {cube}")
            return cube

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for count, cube in enumerate(pool.map(check, cubes), start=1):
            print(count, *cube, "VERIFIED", flush=True)
