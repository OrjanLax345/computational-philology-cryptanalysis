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

static inline std::vector<int> parse_ct(const std::string& s) {
    std::vector<int> v;
    for (char ch : s) {
        if (ch >= 'A' && ch <= 'Z') v.push_back(ch - 'A');
        else if (ch >= 'a' && ch <= 'z') v.push_back(ch - 'a');
    }
    return v;
}

// Flex-length columnar SA:
// Given ct (len n), base height L, we partition ct[off .. n - tail - 1] into s columns
// where each column has length EITHER L (short) OR L+1 (long), with constraint:
//   sum(len[c]) = n - off - tail, AND total long cols = n_long.
// We optimize BOTH:
//   (1) which columns are long vs short (len_bit[0..s-1], fixed count n_long!)
//   (2) reading order perm[0..s-1] (which column goes at row-position 0..s-1!)
//   (3) row_shift[c] in {0, 1} for lost-top-row? Wait: if prefix cols were lost, ALL intact cols start at row 0!
//       Only the short/long bottom cell differs (long cols have row L; short cols end at row L-1).
// Scoring: exact Russian quadgram score over rows 0..L-1 (+ row L for adjacent long cols!).
//
// Subcommand 1: flex <qg> <bg> <L> <n_long> <off> <tail> <restarts> <iters> <threads> <ct>
//   Note: s = (n - off - tail - n_long) / L (must divide evenly!)
// Subcommand 2: sweep_flex <qg> <bg> <L> <restarts> <iters> <threads> <ct>
//   Automatically tries ALL (off in 0..2, n_long in 0..s) with tail=0 (or minimal tail in 0..1)
//   Actually for a true prefix-truncated single columnar (only leading cols lost!):
//   tail == 0! And the FIRST surviving column may be partial (off in 0..L), OR off==0!
//   Even simpler: for a given L, try off=0 and n_long = rem mod L, rem mod L + L, ...!
//   Specifically, if (n - off) = s*L + n_long with 0 <= n_long <= s,
//   for n=226, L=12: 226 = 18*12 + 10 (s=18, n_long=10) OR 226 = 17*12 + 22 (impossible) — wait:
//   n = s*L + n_long => s = floor(n/L) and n_long = n % L, OR s = floor(n/L)-1 and n_long = n%L + L (if <= s)!

int run_flex(const std::vector<int>& ct, int L, int n_long, int off, int tail,
             int restarts, int iters, int nthreads, bool verbose = true) {
    int n = (int)ct.size();
    int span = n - off - tail;
    if (span - n_long < 0 || (span - n_long) % L != 0) return -1;
    int s = (span - n_long) / L;
    if (s < 5 || s > 32 || n_long < 0 || n_long > s) return -1;

    auto eval_state = [&](const uint8_t* is_long, const int* perm, int* starts, int* out) -> double {
        int pos = off;
        for (int c = 0; c < s; ++c) {
            starts[c] = pos;
            pos += L + is_long[c];
        }
        double qsc = 0.0;
        int qw = 0;
        for (int r = 0; r < L; ++r) {
            for (int i = 0; i < s; ++i) out[i] = ct[starts[perm[i]] + r];
            int h = (out[0] * 26 + out[1]) * 26 + out[2];
            for (int i = 3; i < s; ++i) {
                h = (h * 26 + out[i]) % QSIZE;
                qsc += QG[h];
            }
            qw += (s - 3);
        }
        // Also score partial bottom row r == L across runs of long cols? (skip wrapping, tiny effect)
        return qsc / qw;
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_perm(s);
    std::vector<uint8_t> best_long(s);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(20261220u + tid * 99991u + L * 313u + n_long * 19u + off * 7u);
        int perm[36], aperm[36], bperm[36], starts[36], out[64];
        uint8_t is_long[36], along[36], blong[36];
        double lbest = -1e9;
        int lp[36]; uint8_t ll[36];

        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < s; ++i) { aperm[i] = i; along[i] = (i < n_long) ? 1 : 0; }
            std::shuffle(aperm, aperm + s, rng);
            std::shuffle(along, along + s, rng);
            double sc = eval_state(along, aperm, starts, out);
            double cb = sc;
            std::copy(aperm, aperm + s, bperm);
            std::copy(along, along + s, blong);

            const double T0 = 0.32, T1 = 0.006;
            for (int it = 0; it < iters; ++it) {
                std::copy(aperm, aperm + s, perm);
                std::copy(along, along + s, is_long);
                int mv = rng() % 14;
                if (mv < 4 && n_long > 0 && n_long < s) {
                    // flip a long column with a short column!
                    int a = rng() % s, b = rng() % s;
                    int guard = 0;
                    while (is_long[a] == is_long[b] && guard++ < 10) b = rng() % s;
                    if (is_long[a] != is_long[b]) std::swap(is_long[a], is_long[b]);
                } else if (mv < 9) {
                    int a = rng() % s, b = rng() % s;
                    if (a == b) b = (a + 1) % s;
                    std::swap(perm[a], perm[b]);
                } else if (mv < 12) {
                    int a = rng() % s, b = rng() % s;
                    if (a == b) b = (a + 1) % s;
                    int t = perm[a];
                    if (a < b) { for (int i = a; i < b; ++i) perm[i] = perm[i + 1]; perm[b] = t; }
                    else { for (int i = a; i > b; --i) perm[i] = perm[i - 1]; perm[b] = t; }
                } else {
                    int a = rng() % s, b = rng() % s;
                    if (a > b) std::swap(a, b);
                    std::reverse(perm + a, perm + b + 1);
                }
                double nsc = eval_state(is_long, perm, starts, out);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc;
                    std::copy(perm, perm + s, aperm);
                    std::copy(is_long, is_long + s, along);
                    if (sc > cb) {
                        cb = sc;
                        std::copy(perm, perm + s, bperm);
                        std::copy(is_long, is_long + s, blong);
                    }
                }
            }
            // Fast 2-opt polish on bperm
            bool imp = true;
            while (imp) {
                imp = false;
                for (int i = 0; i < s; ++i) {
                    for (int j = i + 1; j < s; ++j) {
                        std::swap(bperm[i], bperm[j]);
                        double nsc = eval_state(blong, bperm, starts, out);
                        if (nsc > cb + 1e-9) { cb = nsc; imp = true; }
                        else std::swap(bperm[i], bperm[j]);
                    }
                }
            }
            if (cb > lbest) {
                lbest = cb;
                std::copy(bperm, bperm + s, lp);
                std::copy(blong, blong + s, ll);
            }
        }
        std::lock_guard<std::mutex> lk(mtx);
        if (lbest > best_sc) {
            best_sc = lbest;
            best_perm.assign(lp, lp + s);
            best_long.assign(ll, ll + s);
        }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();

    if (verbose) {
        std::printf("FLEX L=%2d n_long=%2d s=%2d off=%2d tail=%d qg=%.4f perm=", L, n_long, s, off, tail, best_sc);
        for (int i = 0; i < s; ++i) std::printf("%d%s", best_perm[i], i + 1 == s ? "" : ",");
        std::printf(" long=");
        for (int i = 0; i < s; ++i) std::printf("%d", best_long[i]);
        std::printf("\n");
        if (best_sc > -5.55) {
            int starts[36]; int pos = off;
            for (int c = 0; c < s; ++c) { starts[c] = pos; pos += L + best_long[c]; }
            for (int r = 0; r < L; ++r) {
                std::string row(s, 'A');
                for (int i = 0; i < s; ++i) row[i] = char('A' + ct[starts[best_perm[i]] + r]);
                std::printf("  r%02d: %s\n", r, row.c_str());
            }
        }
    }
    return 0;
}

int main(int argc, char** argv) {
    // sov_flex <qg> <bg> <L> <n_long> <off> <tail> <restarts> <iters> <threads> <ct>
    // OR sov_flex <qg> <bg> auto <L_min> <L_max> <restarts> <iters> <threads> <ct>
    if (argc < 10) { std::cerr << "bad args\n"; return 1; }
    std::ifstream fq(argv[1], std::ios::binary); fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    std::ifstream fb(argv[2], std::ios::binary); fb.read(reinterpret_cast<char*>(BG), sizeof(BG));

    if (std::string(argv[3]) == "auto") {
        int Lmin = std::atoi(argv[4]), Lmax = std::atoi(argv[5]);
        int restarts = std::atoi(argv[6]), iters = std::atoi(argv[7]), nthreads = std::atoi(argv[8]);
        auto ct = parse_ct(argv[9]);
        int n = (int)ct.size();
        for (int L = Lmin; L <= Lmax; ++L) {
            // Try ALL valid (s, n_long) with off=0, tail=0 where n = s*L + n_long and 0 <= n_long <= s
            for (int s = 6; s <= 30; ++s) {
                int nl = n - s * L;
                if (nl >= 0 && nl <= s) {
                    run_flex(ct, L, nl, 0, 0, restarts, iters, nthreads, true);
                }
            }
        }
        return 0;
    } else {
        int L = std::atoi(argv[3]);
        int n_long = std::atoi(argv[4]);
        int off = std::atoi(argv[5]);
        int tail = std::atoi(argv[6]);
        int restarts = std::atoi(argv[7]);
        int iters = std::atoi(argv[8]);
        int nthreads = std::atoi(argv[9]);
        auto ct = parse_ct(argv[10]);
        return run_flex(ct, L, n_long, off, tail, restarts, iters, nthreads, true);
    }
}
