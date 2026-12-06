# cover_proof.py pair.txt transversals.txt out.cnf out.drup
# Writes (a) a CNF saying "the n^2 cells are partitioned by listed common transversals" and (b) a DRUP refutation
# of it extracted from an exhaustive search tree (one lemma per search node).
# CNF: variable i+1 <-> i-th listed transversal (file order).
#   * for each cell: the clause (OR of the transversals through that cell)                      [at least one]
#   * for each pair of listed transversals sharing a cell: (-a -b)                              [at most one]
# Proof: for a search node at which the transversals t1..td are chosen and the search fails, the lemma
#   (-t1 ... -td) is emitted after the lemmas of its children.  It is RUP: assuming t1..td, the binary clauses
#   falsify every transversal meeting one of them, the children lemmas falsify the remaining candidates of the
#   branching cell, and the at-least-one clause of that cell is then falsified.  The root lemma is the empty clause.
import sys, time
sys.setrecursionlimit(10000)
tok = open(sys.argv[1]).read().split(); n = int(tok[0])
T = [tuple(map(int, s.split())) for s in open(sys.argv[2]) if s.strip()]
masks = [sum(1 << (r * n + t[r]) for r in range(n)) for t in T]
bycell = [[] for _ in range(n * n)]
for i, t in enumerate(T):
    for r in range(n): bycell[r * n + t[r]].append(i)
ncl = 0
with open(sys.argv[3] + '.body', 'w') as f:
    for cell in range(n * n):
        f.write(' '.join(str(i + 1) for i in bycell[cell]) + ' 0\n'); ncl += 1
    seen = set()
    for cell in range(n * n):
        b = bycell[cell]
        for x in range(len(b)):
            for y in range(x + 1, len(b)):
                key = b[x] * len(T) + b[y]
                if key not in seen:
                    seen.add(key); f.write('-%d -%d 0\n' % (b[x] + 1, b[y] + 1)); ncl += 1
with open(sys.argv[3], 'w') as f:
    f.write('p cnf %d %d\n' % (len(T), ncl))
    for line in open(sys.argv[3] + '.body'): f.write(line)
import os; os.remove(sys.argv[3] + '.body')
print('CNF: %d vars %d clauses' % (len(T), ncl))
FULL = (1 << (n * n)) - 1; nodes = 0; proof = open(sys.argv[4], 'w'); t0 = time.time()
def search(covered, cand, chosen):
    global nodes
    nodes += 1
    if covered == FULL: return True
    cnt = [0] * (n * n)
    for i in cand:
        t = T[i]
        for r in range(n): cnt[r * n + t[r]] += 1
    best = -1; bc = 10 ** 9
    for c in range(n * n):
        if not (covered >> c) & 1 and cnt[c] < bc: bc = cnt[c]; best = c
    bit = 1 << best
    for i in cand:
        if masks[i] & bit:
            mi = masks[i]
            if search(covered | mi, [j for j in cand if not (masks[j] & mi)], chosen + [i]): return True
    proof.write(' '.join('-%d' % (i + 1) for i in chosen) + (' 0\n' if chosen else '0\n'))
    return False
found = search(0, list(range(len(T))), [])
proof.close()
print('search nodes=%d time=%.1fs  %s' % (nodes, time.time() - t0, 'COVER FOUND (no refutation!)' if found else 'no cover; DRUP proof with %d lemmas written' % nodes))
