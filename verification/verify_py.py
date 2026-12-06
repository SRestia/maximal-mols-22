# verify_py.py -- independent Python checker (shares no code with the C++ search programs).
# Usage: verify_py.py pair.txt transversals.txt [third.txt]
#  1. L, M are Latin squares of order n and orthogonal.
#  2. Every listed line is a common transversal of (L,M); the lines are pairwise distinct.
#  3. Exhaustive search (cell with fewest remaining candidates, Python big-int bitmasks) for n pairwise
#     disjoint listed transversals covering all n^2 cells. Prints PY_NO_EXACT_COVER or PY_EXACT_COVER_FOUND.
#  4. If third.txt is given: check it is a Latin square orthogonal to both L and M.
# NOTE: step 3 proves non-extendability only if the list is the COMPLETE list of common transversals;
# completeness is established separately (ctrans / ctrans2 / SAT).
import sys, time
sys.setrecursionlimit(10000)
tok = open(sys.argv[1]).read().split(); n = int(tok[0]); v = list(map(int, tok[1:]))
assert len(v) == 2 * n * n
L = [v[i * n:(i + 1) * n] for i in range(n)]; M = [v[n * n + i * n:n * n + (i + 1) * n] for i in range(n)]
def latin(S): return all(sorted(S[r]) == list(range(n)) for r in range(n)) and all(sorted(S[r][c] for r in range(n)) == list(range(n)) for c in range(n))
def orth(A, B): return len({(A[r][c], B[r][c]) for r in range(n) for c in range(n)}) == n * n
assert latin(L) and latin(M), 'not Latin'
assert orth(L, M), 'not orthogonal'
print('1. L, M Latin of order %d and orthogonal: OK' % n)
T = []
for line in open(sys.argv[2]):
    t = line.split()
    if not t: continue
    t = tuple(map(int, t)); assert len(t) == n
    assert sorted(t) == list(range(n)), 'not a permutation'
    assert len({L[r][t[r]] for r in range(n)}) == n and len({M[r][t[r]] for r in range(n)}) == n, 'not a common transversal'
    T.append(t)
assert len(set(T)) == len(T), 'duplicates'
print('2. %d listed common transversals, all valid and distinct: OK' % len(T))
masks = [sum(1 << (r * n + t[r]) for r in range(n)) for t in T]
bycell = [[] for _ in range(n * n)]
for i, t in enumerate(T):
    for r in range(n): bycell[r * n + t[r]].append(i)
cnts = [len(b) for b in bycell]
print('   per-cell counts: min %d max %d' % (min(cnts), max(cnts)))
FULL = (1 << (n * n)) - 1
nodes = 0; sol = None; t0 = time.time(); bydepth = {}
def search(covered, cand, chosen):
    global nodes, sol
    nodes += 1; d = len(chosen); bydepth[d] = bydepth.get(d, 0) + 1
    if covered == FULL: sol = list(chosen); return True
    cnt = {}
    for i in cand:
        t = T[i]
        for r in range(n):
            c = r * n + t[r]; cnt[c] = cnt.get(c, 0) + 1
    # uncovered cells with no candidate -> dead
    best = None; bc = 10 ** 9
    rem = FULL & ~covered; c = 0
    while rem:
        if rem & 1:
            k = cnt.get(c, 0)
            if k < bc: bc = k; best = c
            if k == 0: return False
        rem >>= 1; c += 1
    bit = 1 << best
    for i in cand:
        if masks[i] & bit:
            mi = masks[i]
            if search(covered | mi, [j for j in cand if not (masks[j] & mi)], chosen + [i]): return True
    return False
found = search(0, list(range(len(T))), [])
print('3. exact cover search: nodes=%d time=%.1fs by depth=%s' % (nodes, time.time() - t0, sorted(bydepth.items())))
print('PY_EXACT_COVER_FOUND' if found else 'PY_NO_EXACT_COVER')
if found:
    N = [[-1] * n for _ in range(n)]
    for k, i in enumerate(sol):
        for r in range(n): N[r][T[i][r]] = k
    assert latin(N) and orth(N, L) and orth(N, M)
    print('   third square built from the cover is Latin and orthogonal to L and M: OK')
if len(sys.argv) > 3:
    tk = open(sys.argv[3]).read().split(); assert int(tk[0]) == n; w = list(map(int, tk[1:]))
    N = [w[i * n:(i + 1) * n] for i in range(n)]
    assert latin(N) and orth(N, L) and orth(N, M)
    print('4. given third square is Latin and orthogonal to L and M: OK')
