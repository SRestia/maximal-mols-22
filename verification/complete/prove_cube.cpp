// prove_cube: 对 "完备性公式 + 立方体单位子句" 写一份 DRUP 反驳 (文本格式)。
// 这个程序是不被信任的证明生成器: 它写出的每一条引理都由 drat-trim 对照 CNF 检查,
// 程序有错只会导致 drat-trim 不通过, 不会导致假的 VERIFIED。它不读清单。
//
// 用法: prove_cube L.txt M.txt out.drat r:c [r:c ...]
// 输出一行: nodes=<搜索结点> lemmas=<引理条数> full=<走到 22 格全选的叶子数> trivial=<0|1>
//
// 搜索: 88 个项 (22 行, 22 列, 22 个 L 符号, 22 个 M 符号), 484 个格, 格 (r,c) 覆盖 4 个项。
//   先选入立方体的格。每个结点取 "存活格" 最少的未覆盖项 I:
//     0 个  -> 死结点;
//     1 个  -> 强制选入 (不算决策), 继续;
//     >=2 个-> 对每个存活格 q 各开一支 (决策)。
//   每个决策子结点结束后写引理  (-d_1 ... -d_k), d_i 为从立方体根到该结点的决策格 (不含立方体格和强制格)。
//   根结点最后写空子句 "0"。
//   删除行 (默认开, 环境变量 PC_DEL=0 关): 写出结点 D 的引理之后, 写 "d ..." 删除它各子结点的引理 (-D -q)。
//   删除只让检查器的子句库保持很小 (快 2 倍多), 不影响证明的正确性: 删掉的引理都被刚写出的父引理蕴含。
// 为什么每条引理是 RUP (单位传播即得矛盾): 见 report.md 第 4 节。
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
using namespace std;
static const int n = 22, NC = n * n, NI = 4 * n;
int Lq[n][n], Mq[n][n];
int itemsOf[NC][4], cellsOf[NI][n];
int deadc[NC], cnt[NI]; bool covered[NI], sel[NC];
int nsel = 0;
long long nodes = 0, lemmas = 0, fulls = 0;
FILE *out;
vector<int> D;

static void readsq(const char *p, int a[n][n]) {
    FILE *f = fopen(p, "r"); if (!f) { perror(p); exit(2); }
    for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) if (fscanf(f, "%d", &a[r][c]) != 1) { fprintf(stderr, "bad %s\n", p); exit(2); }
    fclose(f);
}
static inline void selectCell(int q) {
    sel[q] = true; nsel++;
    for (int k = 0; k < 4; k++) {
        int I = itemsOf[q][k]; covered[I] = true;
        for (int j = 0; j < n; j++) { int p = cellsOf[I][j]; if (p == q) continue;
            if (deadc[p]++ == 0) for (int m = 0; m < 4; m++) cnt[itemsOf[p][m]]--; }
    }
}
static inline void unselectCell(int q) {
    for (int k = 3; k >= 0; k--) {
        int I = itemsOf[q][k];
        for (int j = n - 1; j >= 0; j--) { int p = cellsOf[I][j]; if (p == q) continue;
            if (--deadc[p] == 0) for (int m = 0; m < 4; m++) cnt[itemsOf[p][m]]++; }
        covered[I] = false;
    }
    sel[q] = false; nsel--;
}
static void emit() {
    for (size_t i = 0; i < D.size(); i++) fprintf(out, "-%d ", D[i] + 1);
    fputs("0\n", out); lemmas++;
}
int DEL = 1; int nopts[n + 2], optsAt[n + 2][n];
static void delChildren();
static void refute() {
    nodes++; nopts[D.size()] = 0;
    int forced[n], nf = 0;
    for (;;) {
        if (nsel == n) { fulls++; break; }
        int best = -1, bc = 1 << 30;
        for (int I = 0; I < NI; I++) if (!covered[I] && cnt[I] < bc) { bc = cnt[I]; best = I; if (bc == 0) break; }
        if (bc == 0) break;
        if (bc == 1) {
            int q = -1;
            for (int j = 0; j < n; j++) { int p = cellsOf[best][j]; if (!sel[p] && deadc[p] == 0) { q = p; break; } }
            selectCell(q); forced[nf++] = q; nodes++; continue;
        }
        int opts[n], no = 0;
        for (int j = 0; j < n; j++) { int p = cellsOf[best][j]; if (!sel[p] && deadc[p] == 0) opts[no++] = p; }
        for (int i = 0; i < no; i++) {
            int q = opts[i];
            selectCell(q); D.push_back(q);
            refute();
            emit();
            if (DEL) delChildren();
            D.pop_back(); unselectCell(q);
        }
        if (DEL) { nopts[D.size()] = no; memcpy(optsAt[D.size()], opts, sizeof(int) * no); }
        break;
    }
    while (nf) unselectCell(forced[--nf]);
}
// 在写出结点 D 的引理之后调用: 删除它的各子结点的引理 (-D -q)。只影响检查器的内存和速度, 不影响正确性。
static void delChildren() {
    size_t k = D.size();
    for (int i = 0; i < nopts[k]; i++) {
        fputs("d ", out);
        for (size_t j = 0; j < k; j++) fprintf(out, "-%d ", D[j] + 1);
        fprintf(out, "-%d 0", optsAt[k][i] + 1); fputc(10, out);
    }
    nopts[k] = 0;
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    if (getenv("PC_DEL")) DEL = atoi(getenv("PC_DEL"));
    readsq(argv[1], Lq); readsq(argv[2], Mq);
    int fill[NI]; memset(fill, 0, sizeof fill);
    for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) {
        int q = r * n + c;
        int it[4] = { r, n + c, 2 * n + Lq[r][c], 3 * n + Mq[r][c] };
        for (int k = 0; k < 4; k++) { itemsOf[q][k] = it[k]; if (fill[it[k]] >= n) { fprintf(stderr, "not latin\n"); return 2; } cellsOf[it[k]][fill[it[k]]++] = q; }
    }
    for (int I = 0; I < NI; I++) { if (fill[I] != n) { fprintf(stderr, "not latin\n"); return 2; } cnt[I] = n; }
    out = fopen(argv[3], "w"); if (!out) { perror(argv[3]); return 2; }
    static char buf[1 << 20]; setvbuf(out, buf, _IOFBF, sizeof buf);
    int trivial = 0;
    for (int i = 4; i < argc; i++) {
        int r, c; if (sscanf(argv[i], "%d:%d", &r, &c) != 2) { fprintf(stderr, "bad cube\n"); return 2; }
        int q = r * n + c;
        if (sel[q]) continue;
        if (deadc[q] != 0) { trivial = 1; break; }
        selectCell(q);
    }
    // 存活格计数里要去掉已选格自身所在的项 (已覆盖, 不再看), 无需处理。
    if (!trivial) refute();
    fputs("0\n", out); lemmas++;
    fclose(out);
    printf("nodes=%lld lemmas=%lld full=%lld trivial=%d del=%d", nodes, lemmas, fulls, trivial, DEL); putchar(10);
    return 0;
}
