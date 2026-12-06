#!/usr/bin/env python3
"""完备性公式生成器（编码固定，说明见 report.md 第 1 节）。

用法:
  gen_complete.py L.txt M.txt list.txt out.cnf [--skip I] [--unit R:C ...]

变量: 格 (r,c) 的变量号 v(r,c) = 1 + n*r + c   (r,c = 0..n-1)。
子句顺序:
  1. 四族约束, 依次为: 行 k, 列 k, L 符号 k, M 符号 k (每族 k = 0..n-1)。
     每个约束的 n 个格按变量号升序 a_1<...<a_n:
       先一条 "至少一格"  a_1 a_2 ... a_n 0
       再 "至多一格" 的两两子句  -a_i -a_j 0  (i<j, 按 (i,j) 字典序)
  2. 阻断子句: 按清单文件的行序, 每行 t_0..t_{n-1} 写
       -v(0,t_0) -v(1,t_1) ... -v(n-1,t_{n-1}) 0
     (--skip I 时略去第 I 行, I 从 0 起, 仅用于对照)
  3. 立方体的单位子句: 每个 --unit R:C 写  v(R,C) 0  (按命令行顺序)
"""
import sys

def read_sq(p):
    return [list(map(int, l.split())) for l in open(p) if l.strip()]

def build(L, M, T, skip=None, units=()):
    n = len(L)
    v = lambda r, c: 1 + n * r + c
    cl = []
    fam = []
    for k in range(n): fam.append([v(k, c) for c in range(n)])
    for k in range(n): fam.append([v(r, k) for r in range(n)])
    for k in range(n): fam.append([v(r, c) for r in range(n) for c in range(n) if L[r][c] == k])
    for k in range(n): fam.append([v(r, c) for r in range(n) for c in range(n) if M[r][c] == k])
    for g in fam:
        g = sorted(g)
        assert len(g) == n
        cl.append(g)
        for i in range(n):
            for j in range(i + 1, n):
                cl.append([-g[i], -g[j]])
    for idx, t in enumerate(T):
        if idx == skip: continue
        assert len(t) == n
        cl.append([-v(r, t[r]) for r in range(n)])
    for (r, c) in units:
        cl.append([v(r, c)])
    return n * n, cl

def main():
    a = sys.argv[1:]
    Lp, Mp, Tp, out = a[:4]
    skip = None; units = []
    i = 4
    while i < len(a):
        if a[i] == '--skip': skip = int(a[i + 1]); i += 2
        elif a[i] == '--unit':
            r, c = a[i + 1].split(':'); units.append((int(r), int(c))); i += 2
        else: raise SystemExit('bad arg ' + a[i])
    L = read_sq(Lp); M = read_sq(Mp)
    T = [list(map(int, l.split())) for l in open(Tp) if l.strip()]
    nv, cl = build(L, M, T, skip, units)
    with open(out, 'w', newline='\n') as f:
        f.write('p cnf %d %d\n' % (nv, len(cl)))
        for c in cl:
            f.write(' '.join(map(str, c)) + ' 0\n')

if __name__ == '__main__':
    main()
