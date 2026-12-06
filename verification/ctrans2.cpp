// ctrans2.cpp -- INDEPENDENT second enumerator of common transversals (different algorithm from ctrans.cpp).
// Generic exact cover (Knuth Algorithm X, dancing links) with 4n primary items:
//   row r, column c, L-symbol s, M-symbol t;  n^2 options, option (r,c) = {row r, col c, Lsym L[r][c], Msym M[r][c]}.
// Every exact cover is a common transversal and conversely. No symmetry is used.
// Branching item: minimum size over ALL 4n items (rows, columns and both symbol families).
// Usage: ctrans2 pair.txt out.txt [threads]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <omp.h>
struct X {
  std::vector<int> l, r, u, d, top, opt, len; int nit;
  void init(int nitems, const std::vector<std::vector<int>>& o) {
    nit = nitems; int tot = nit + 1; for (auto& v : o) tot += (int)v.size();
    l.assign(tot, 0); r.assign(tot, 0); u.assign(tot, 0); d.assign(tot, 0); top.assign(tot, 0); opt.assign(tot, -1); len.assign(nit + 1, 0);
    for (int i = 0; i <= nit; i++) { l[i] = (i + nit) % (nit + 1); r[i] = (i + 1) % (nit + 1); u[i] = d[i] = i; top[i] = i; }
    int p = nit + 1;
    for (int k = 0; k < (int)o.size(); k++) {
      int s = p;
      for (int it : o[k]) { int h = it + 1; top[p] = h; opt[p] = k; u[p] = u[h]; d[p] = h; d[u[h]] = p; u[h] = p; len[h]++; l[p] = p - 1; r[p] = p + 1; p++; }
      l[s] = p - 1; r[p - 1] = s;
    }
  }
  void hide(int h) { r[l[h]] = r[h]; l[r[h]] = l[h]; for (int i = d[h]; i != h; i = d[i]) for (int j = r[i]; j != i; j = r[j]) { u[d[j]] = u[j]; d[u[j]] = d[j]; len[top[j]]--; } }
  void show(int h) { for (int i = u[h]; i != h; i = u[i]) for (int j = l[i]; j != i; j = l[j]) { len[top[j]]++; u[d[j]] = j; d[u[j]] = j; } r[l[h]] = h; l[r[h]] = h; }
  unsigned long long nodes = 0; std::vector<int> st; std::vector<std::vector<int>> found;
  void go() {
    nodes++;
    if (r[0] == 0) { found.push_back(st); return; }
    int b = r[0]; for (int h = r[0]; h != 0; h = r[h]) if (len[h] < len[b]) b = h;
    if (len[b] == 0) return;
    hide(b);
    for (int x = d[b]; x != b; x = d[x]) { st.push_back(opt[x]); for (int j = r[x]; j != x; j = r[j]) hide(top[j]); go(); for (int j = l[x]; j != x; j = l[j]) show(top[j]); st.pop_back(); }
    show(b);
  }
};
int main(int argc, char** argv) {
  if (argc < 3) return 1;
  FILE* f = fopen(argv[1], "r"); int n; if (!f || fscanf(f, "%d", &n) != 1) return 1;
  std::vector<int> L(n * n), M(n * n);
  for (int i = 0; i < n * n; i++) if (fscanf(f, "%d", &L[i]) != 1) return 1;
  for (int i = 0; i < n * n; i++) if (fscanf(f, "%d", &M[i]) != 1) return 1;
  fclose(f);
  int th = argc > 3 ? atoi(argv[3]) : 4;
  std::vector<std::vector<int>> o(n * n);
  for (int rr = 0; rr < n; rr++) for (int c = 0; c < n; c++) o[rr * n + c] = {rr, n + c, 2 * n + L[rr * n + c], 3 * n + M[rr * n + c]};
  // tasks: the two cells chosen in the last two rows (rows n-1 and n-2), all consistent ordered choices
  std::vector<std::pair<int, int>> tasks;
  for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
    int ca = (n - 1) * n + a, cb = (n - 2) * n + b;
    if (a == b || L[ca] == L[cb] || M[ca] == M[cb]) continue;
    tasks.push_back({ca, cb});
  }
  std::vector<std::vector<std::vector<int>>> res(tasks.size()); unsigned long long nodes = 0;
  double t0 = omp_get_wtime();
  #pragma omp parallel num_threads(th)
  {
    X x; x.init(4 * n, o);
    #pragma omp for schedule(dynamic, 1)
    for (int i = 0; i < (int)tasks.size(); i++) {
      // force the two options by hiding their items
      int cells[2] = {tasks[i].first, tasks[i].second};
      std::vector<int> hidden;
      for (int k = 0; k < 2; k++) for (int it : o[cells[k]]) { x.hide(it + 1); hidden.push_back(it + 1); }
      x.st.assign(cells, cells + 2); x.found.clear(); x.go();
      res[i] = x.found;
      for (int k = (int)hidden.size() - 1; k >= 0; k--) x.show(hidden[k]);
    }
    #pragma omp critical
    nodes += x.nodes;
  }
  FILE* out = fopen(argv[2], "w"); unsigned long long cnt = 0;
  for (auto& v : res) for (auto& s : v) { std::vector<int> col(n, -1); for (int cell : s) col[cell / n] = cell % n; for (int i = 0; i < n; i++) fprintf(out, "%d%c", col[i], i + 1 == n ? '\n' : ' '); cnt++; }
  fclose(out);
  printf("ctrans2: n=%d common_transversals=%llu nodes=%llu time=%.1fs\n", n, cnt, nodes, omp_get_wtime() - t0);
  return 0;
}
