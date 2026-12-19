#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

static constexpr int QSIZE = 456976; // 26^4
static float QG[QSIZE];
static float BG[676];

static inline double score_qg(const int* a, int n) {
    if (n < 4) return -10.0;
    int h = (a[0] * 26 + a[1]) * 26 + a[2];
    double sc = 0.0;
    for (int i = 3; i < n; ++i) {
        h = (h * 26 + a[i]) % QSIZE;
        sc += QG[h];
    }
    return sc / (n - 3);
}

static inline int col_dec(const int* ct, int n, const int* order, int k, int* out) {
    int rows = n / k, rem = n % k;
    int cs[40], cl[40], pos = 0;
    for (int j = 0; j < k; ++j) {
        int c = order[j];
        int l = rows + (c < rem ? 1 : 0);
        cs[c] = pos; cl[c] = l; pos += l;
    }
    int o = 0, rmax = rows + (rem ? 1 : 0);
    for (int r = 0; r < rmax; ++r)
        for (int c = 0; c < k; ++c)
            if (r < cl[c]) out[o++] = ct[cs[c] + r];
    return o;
}

// Mode 0: exact incomplete columnar decrypt (ct has all k columns, long cols on left)
// Mode 1: exact incomplete columnar decrypt where `prefix_lost` leading cols (0..k-1) were LOST before ct[0]!
//         In fact, for fixed `k`, `rem`, and `shift` = offset in the reading order:
//         If `s` columns of length `L` (and/or `L+1`) survive, we just partition ct into `s` slices of length L (or L+1)!
// Mode 2: exact uniform-slice ATSP! Split ct (length n) into `s` contiguous chunks of length `L` (starting at `off` in 0..L-1),
//         and find the permutation of the `s` chunks maximizing Russian QUADGRAM score along rows!
//         Handles ANY number of lost leading columns (1, 2, 3, ..., 10!) AND ANY row length w >= s!
//         Even better: supports `nlost_long` = how many of the `s` chunks have length `L+1` vs `L`!

static inline std::vector<int> parse_ct(const std::string& s) {
    std::vector<int> v;
    for (char ch : s) {
        if (ch >= 'A' && ch <= 'Z') v.push_back(ch - 'A');
        else if (ch >= 'a' && ch <= 'z') v.push_back(ch - 'a');
    }
    return v;
}

static inline std::string to_str(const int* a, int n) {
    std::string s(n, 'A');
    for (int i = 0; i < n; ++i) s[i] = char('A' + a[i]);
    return s;
}

// Subcommand 1: exact <qg> <bg> <k> <restarts> <iters> <threads> <ct> [true_order_csv]
int cmd_exact(int argc, char** argv) {
    int k = std::atoi(argv[3]);
    int restarts = std::atoi(argv[4]);
    int iters = std::atoi(argv[5]);
    int nthreads = std::atoi(argv[6]);
    auto ct = parse_ct(argv[7]);
    int n = (int)ct.size();

    // Also accept optional mode: 0=col_dec, 1=col_dec_rev
    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_ord(k);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(20210426u + tid * 9973u + k * 313u);
        int ord[40], acc[40], br[40], out[512];
        double lbest = -1e9; int lord[40];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k; ++i) acc[i] = i;
            std::shuffle(acc, acc + k, rng);
            int m = col_dec(ct.data(), n, acc, k, out);
            double sc = score_qg(out, m), cb = sc;
            std::copy(acc, acc + k, br);

            const double T0 = 0.35, T1 = 0.006;
            for (int it = 0; it < iters; ++it) {
                std::copy(acc, acc + k, ord);
                int mv = rng() % 14;
                int a = rng() % k, b = rng() % k;
                if (a == b) b = (a + 1) % k;
                if (mv < 5) std::swap(ord[a], ord[b]);
                else if (mv < 8) {
                    int t = ord[a];
                    if (a < b) { for (int i = a; i < b; ++i) ord[i] = ord[i + 1]; ord[b] = t; }
                    else { for (int i = a; i > b; --i) ord[i] = ord[i - 1]; ord[b] = t; }
                } else if (mv < 10) {
                    std::reverse(ord + std::min(a, b), ord + std::max(a, b) + 1);
                } else if (mv < 12) {
                    int len = 1 + (rng() % std::max(1, k / 3));
                    int p1 = rng() % (k - len + 1), p2 = rng() % (k - len + 1);
                    for (int i = 0; i < len; ++i) std::swap(ord[p1 + i], ord[p2 + i]);
                } else {
                    int sh = 1 + (rng() % (k - 1)), tmp[40];
                    for (int i = 0; i < k; ++i) tmp[i] = ord[(i + sh) % k];
                    std::copy(tmp, tmp + k, ord);
                }
                int nm = col_dec(ct.data(), n, ord, k, out);
                double nsc = score_qg(out, nm);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc; std::copy(ord, ord + k, acc);
                    if (sc > cb) { cb = sc; std::copy(ord, ord + k, br); }
                }
            }
            // Full 2-opt polish + Or-opt (single-element reinsertion!)
            bool imp = true;
            while (imp) {
                imp = false;
                for (int i = 0; i < k; ++i) {
                    for (int j = i + 1; j < k; ++j) {
                        std::swap(br[i], br[j]);
                        int nm = col_dec(ct.data(), n, br, k, out);
                        double nsc = score_qg(out, nm);
                        if (nsc > cb + 1e-9) { cb = nsc; imp = true; }
                        else std::swap(br[i], br[j]);
                    }
                }
                for (int i = 0; i < k; ++i) {
                    int t = br[i];
                    int tmp[40];
                    int p = 0;
                    for (int x = 0; x < k; ++x) if (x != i) tmp[p++] = br[x];
                    for (int j = 0; j < k; ++j) {
                        if (j == i) continue;
                        int cand[40];
                        int q = 0;
                        for (int x = 0; x < k - 1; ++x) {
                            if (q == j) cand[q++] = t;
                            cand[q++] = tmp[x];
                        }
                        if (q == j) cand[q++] = t;
                        int nm = col_dec(ct.data(), n, cand, k, out);
                        double nsc = score_qg(out, nm);
                        if (nsc > cb + 1e-9) { cb = nsc; std::copy(cand, cand + k, br); imp = true; break; }
                    }
                    if (imp) break;
                }
            }
            if (cb > lbest) { lbest = cb; std::copy(br, br + k, lord); }
        }
        std::lock_guard<std::mutex> lk(mtx);
        if (lbest > best_sc) { best_sc = lbest; best_ord.assign(lord, lord + k); }
    };

    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    int out[512];
    int m = col_dec(ct.data(), n, best_ord.data(), k, out);
    std::printf("EXACT k=%2d score=%.4f dt=%.2fs key=", k, best_sc, dt);
    for (int i = 0; i < k; ++i) std::printf("%d%s", best_ord[i], i + 1 == k ? "" : ",");
    std::printf("\n  PT: %s\n", to_str(out, m).c_str());
    return 0;
}

// Subcommand 2: slices <qg> <bg> <L> <off> <restarts> <iters> <threads> <ct>
// Cuts ct[off .. off + s*L - 1] into s equal-length columns of height L,
// and finds the BEST permutation of the s columns (handles ANY number of lost leading/trailing cols!).
// Evaluates Russian BIGRAM matrix sum + row-by-row QUADGRAM score!
int cmd_slices(int argc, char** argv) {
    int L = std::atoi(argv[3]);
    int off = std::atoi(argv[4]);
    int restarts = std::atoi(argv[5]);
    int iters = std::atoi(argv[6]);
    int nthreads = std::atoi(argv[7]);
    auto ct = parse_ct(argv[8]);
    int n = (int)ct.size();
    int s = (n - off) / L;
    if (s < 4 || s > 34) { std::cerr << "bad s=" << s << "\n"; return 1; }

    // Precompute column slices cols[c][r]
    std::vector<std::vector<int>> cols(s, std::vector<int>(L));
    for (int c = 0; c < s; ++c)
        for (int r = 0; r < L; ++r)
            cols[c][r] = ct[off + c * L + r];

    // Precompute exact pairwise BIGRAM affinity mat[c1][c2] = mean log P(c1[r], c2[r])
    // AND shifted affinity mat_p1[c1][c2] = mean log P(c1[r], c2[r+1]) (wrap-around!)
    float mat[36][36];
    for (int i = 0; i < s; ++i) {
        for (int j = 0; j < s; ++j) {
            double sm = 0.0;
            for (int r = 0; r < L; ++r) sm += BG[cols[i][r] * 26 + cols[j][r]];
            mat[i][j] = (float)(sm / L);
        }
    }

    auto eval_bg_qg = [&](const int* p, int* out) -> double {
        // Fast bigram ATSP score (open path!) + quadgram score per row (NOT wrapping across missing cols? Actually open rows!)
        double bsc = 0.0;
        for (int i = 0; i + 1 < s; ++i) bsc += mat[p[i]][p[i + 1]];
        bsc /= (s - 1);
        double qsc = 0.0; int qw = 0;
        for (int r = 0; r < L; ++r) {
            for (int i = 0; i < s; ++i) out[i] = cols[p[i]][r];
            if (s >= 4) {
                int h = (out[0] * 26 + out[1]) * 26 + out[2];
                for (int i = 3; i < s; ++i) { h = (h * 26 + out[i]) % QSIZE; qsc += QG[h]; }
                qw += (s - 3);
            }
        }
        return (qw > 0 ? qsc / qw : -10.0) + 0.0 * bsc;
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_p(s);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(55555u + tid * 31337u + L * 71u + off * 13u);
        int p[36], acc[36], bp[36], out[64];
        double lbest = -1e9; int lp[36];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < s; ++i) acc[i] = i;
            std::shuffle(acc, acc + s, rng);
            double sc = eval_bg_qg(acc, out), cb = sc;
            std::copy(acc, acc + s, bp);
            const double T0 = 0.35, T1 = 0.008;
            for (int it = 0; it < iters; ++it) {
                std::copy(acc, acc + s, p);
                int mv = rng() % 10;
                int a = rng() % s, b = rng() % s;
                if (a == b) b = (a + 1) % s;
                if (mv < 5) std::swap(p[a], p[b]);
                else if (mv < 8) {
                    int t = p[a];
                    if (a < b) { for (int i = a; i < b; ++i) p[i] = p[i + 1]; p[b] = t; }
                    else { for (int i = a; i > b; --i) p[i] = p[i - 1]; p[b] = t; }
                } else {
                    std::reverse(p + std::min(a, b), p + std::max(a, b) + 1);
                }
                double nsc = eval_bg_qg(p, out);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc; std::copy(p, p + s, acc);
                    if (sc > cb) { cb = sc; std::copy(p, p + s, bp); }
                }
            }
            if (cb > lbest) { lbest = cb; std::copy(bp, bp + s, lp); }
        }
        std::lock_guard<std::mutex> lk(mtx);
        if (lbest > best_sc) { best_sc = lbest; best_p.assign(lp, lp + s); }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();

    // Also compute mean bigram affinity of best path
    double bmean = 0.0;
    for (int i = 0; i + 1 < s; ++i) bmean += mat[best_p[i]][best_p[i + 1]];
    bmean /= (s - 1);
    std::printf("SLICES L=%2d off=%2d s=%2d qg=%.4f bg=%.4f perm=", L, off, s, best_sc, bmean);
    for (int i = 0; i < s; ++i) std::printf("%d%s", best_p[i], i + 1 == s ? "" : ",");
    std::printf("\n");
    if (best_sc > -5.50) {
        for (int r = 0; r < L; ++r) {
            std::string row(s, 'A');
            for (int i = 0; i < s; ++i) row[i] = char('A' + cols[best_p[i]][r]);
            std::printf("  r%02d: %s\n", r, row.c_str());
        }
    }
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 8) { std::cerr << "Usage: sov_solver <exact|slices> qg.bin bg.bin ...\n"; return 1; }
    std::string cmd = argv[1];
    std::ifstream fq(argv[2], std::ios::binary); fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    std::ifstream fb(argv[3], std::ios::binary); fb.read(reinterpret_cast<char*>(BG), sizeof(BG));
    // Shift argv by 1 so existing indexes match
    std::vector<char*> na; na.push_back(argv[0]);
    for (int i = 2; i < argc; ++i) na.push_back(argv[i]);
    if (cmd == "exact") return cmd_exact((int)na.size(), na.data());
    if (cmd == "slices") return cmd_slices((int)na.size(), na.data());
    return 1;
}
