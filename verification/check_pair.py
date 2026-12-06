"""Match the tables to the printed construction and check the symmetry reduction."""
from pathlib import Path

root = Path(__file__).resolve().parent
f = (13, 6, 21, 20, 1, 9, 5, 10, 18, 17, 3, 12, 19, 4, 16, 0, 14, 11, 8, 7, 15)
g = (9, 12, 15, 4, 8, 17, 0, 2, 6, 19, 7, 13, 18, 16, 10, 14, 3, 1, 11, 5, 21)

def rows(name):
    return [tuple(map(int, line.split())) for line in (root / name).read_text().splitlines()]

def shift(symbol, offset):
    return 21 if symbol == 21 else (symbol + offset) % 21

def square(values, boundary):
    finite_rows = [tuple(shift(values[(c-r) % 21], r) for c in range(21))
                   + (shift(r, boundary),) for r in range(21)]
    return finite_rows + [tuple(range(22))]

L, M = square(f, 2), square(g, 20)
assert rows("FOUND_L.txt") == L and rows("FOUND_M.txt") == M
assert rows("FOUND_pair.txt") == [(22,)] + L + M
T = set(rows("FOUND_common_transversals.txt"))
assert len(T) == 3196
for t in T:
    translated = tuple(shift(t[shift(r, -1)], 1) for r in range(22))
    assert translated in T
assert sum(t[21] == 21 for t in T) == 361
assert all(sum(t[21] == c for t in T) == 135 for c in range(21))
print("Printed arrays match both squares and the pair file; 3196 transversals closed under translation.")
