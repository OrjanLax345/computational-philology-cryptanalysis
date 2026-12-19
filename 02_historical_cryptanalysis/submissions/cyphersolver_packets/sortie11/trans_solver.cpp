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

struct Msg {
    std::vector<int> ct;
    std::string label;
};

static inline double score_seq(const int* a, int n) {
    if (n < 4) return -10.0;
    int h = (a[0] * 26 + a[1]) * 26 + a[2];
    double sc = 0.0;
    for (int i = 3; i < n; ++i) {
        h = (h * 26 + a[i]) % QSIZE;
        sc += QG[h];
    }
    return sc / (n - 3);
}

// Single columnar decrypt: incomplete rect, write down cols in `order`, read rows
static inline int col_dec(const int* ct, int n, const int* order, int k, int* out) {
    int rows = n / k;
    int rem = n % k;
    int cs[36], cl[36];
    int pos = 0;
    for (int j = 0; j < k; ++j) {
        int c = order[j];
        int l = rows + (c < rem ? 1 : 0);
        cs[c] = pos;
        cl[c] = l;
        pos += l;
    }
    int o = 0;
    int rmax = rows + (rem ? 1 : 0);
    for (int r = 0; r < rmax; ++r) {
        for (int c = 0; c < k; ++c) {
            if (r < cl[c]) out[o++] = ct[cs[c] + r];
        }
    }
    return o;
}

// Inverse of col_dec (i.e. col_enc: write rows, read down cols in `order`)
static inline int col_enc(const int* ct, int n, const int* order, int k, int* out) {
    int rows = n / k;
    int rem = n % k;
    int o = 0;
    for (int j = 0; j < k; ++j) {
        int c = order[j];
        int l = rows + (c < rem ? 1 : 0);
        for (int r = 0; r < l; ++r) out[o++] = ct[r * k + c];
    }
    return o;
}

// Double columnar decrypt (same key twice, n_nulls dropped after first pass)
static inline int dbl_dec(const int* ct, int n, const int* order, int k, int n_nulls, int* mid, int* out) {
    int m = col_dec(ct, n, order, k, mid);
    if (m <= n_nulls + 4) return 0;
    return col_dec(mid, m - n_nulls, order, k, out);
}

// Two-key double columnar decrypt (not used in single-key loop)
static inline int dbl2_dec(const int* ct, int n, const int* ord1, int k1, const int* ord2, int k2, int* mid, int* out) {
    int m = col_dec(ct, n, ord1, k1, mid);
    return col_dec(mid, m, ord2, k2, out);
}

static inline int apply_mode(const int* ct, int n, const int* order, int k, int mode, int nulls, int* mid, int* out) {
    if (mode == 0) return col_dec(ct, n, order, k, out);
    if (mode == 1) return col_enc(ct, n, order, k, out);
    if (mode == 2) return dbl_dec(ct, n, order, k, nulls, mid, out);
    if (mode == 3) { // dbl_enc (in case order reversed)
        int m = col_enc(ct, n, order, k, mid);
        return col_enc(mid, m - nulls, order, k, out);
    }
    if (mode == 4) { // col_dec + reverse
        int m = col_dec(ct, n, order, k, out);
        std::reverse(out, out + m);
        return m;
    }
    if (mode == 5) { // dbl_dec + reverse
        int m = dbl_dec(ct, n, order, k, nulls, mid, out);
        std::reverse(out, out + m);
        return m;
    }
    return 0;
}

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

int main(int argc, char** argv) {
    // Args: <qg_bin> <mode: 0=col_dec,1=col_enc,2=dbl_dec,3=dbl_enc,4=col_dec_rev,5=dbl_dec_rev> <k> <nulls> <restarts> <iters> <threads> <ct1> [ct2 ...]
    if (argc < 9) {
        std::cerr << "Usage: " << argv[0] << " qg.bin mode k nulls restarts iters threads ct1 [ct2 ...]\n";
        return 1;
    }
    std::ifstream fq(argv[1], std::ios::binary);
    if (!fq) { std::cerr << "Cannot open " << argv[1] << "\n"; return 1; }
    fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    fq.close();

    int mode = std::atoi(argv[2]);
    int k = std::atoi(argv[3]);
    int nulls = std::atoi(argv[4]);
    int restarts = std::atoi(argv[5]);
    int iters = std::atoi(argv[6]);
    int nthreads = std::atoi(argv[7]);

    std::vector<Msg> msgs;
    for (int i = 8; i < argc; ++i) {
        Msg m;
        m.label = "m" + std::to_string(i - 7);
        m.ct = parse_ct(argv[i]);
        msgs.push_back(m);
    }

    auto eval_all = [&](const int* order, int* mid, int* out) -> double {
        double sum = 0.0;
        int wsum = 0;
        for (const auto& m : msgs) {
            int n = apply_mode(m.ct.data(), (int)m.ct.size(), order, k, mode, nulls, mid, out);
            if (n < 4) return -10.0;
            sum += score_seq(out, n) * (n - 3);
            wsum += (n - 3);
        }
        return sum / wsum;
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_ord(k);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(1234567u + tid * 99991u + k * 313u + mode * 17u + nulls * 7u);
        int ord[36], acc[36], best_r[36], mid[512], out[512];
        double lbest = -1e9;
        int lord[36];

        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k; ++i) acc[i] = i;
            std::shuffle(acc, acc + k, rng);
            double sc = eval_all(acc, mid, out);
            double cur_best = sc;
            for (int i = 0; i < k; ++i) best_r[i] = acc[i];

            const double T0 = 0.30;
            const double T1 = 0.005;
            for (int it = 0; it < iters; ++it) {
                for (int i = 0; i < k; ++i) ord[i] = acc[i];
                int mv = rng() % 12;
                int a = rng() % k, b = rng() % k;
                if (a == b) b = (a + 1) % k;
                if (mv < 5) {
                    std::swap(ord[a], ord[b]);
                } else if (mv < 8) {
                    int tmp = ord[a];
                    if (a < b) {
                        for (int i = a; i < b; ++i) ord[i] = ord[i + 1];
                        ord[b] = tmp;
                    } else {
                        for (int i = a; i > b; --i) ord[i] = ord[i - 1];
                        ord[b] = tmp;
                    }
                } else if (mv < 10) {
                    int lo = std::min(a, b), hi = std::max(a, b);
                    std::reverse(ord + lo, ord + hi + 1);
                } else if (mv == 10) {
                    // block swap (2 contiguous segments)
                    int len = 1 + (rng() % std::max(1, k / 3));
                    int p1 = rng() % (k - len + 1);
                    int p2 = rng() % (k - len + 1);
                    for (int i = 0; i < len; ++i) std::swap(ord[p1 + i], ord[p2 + i]);
                } else {
                    int sh = 1 + (rng() % (k - 1));
                    int tmp[36];
                    for (int i = 0; i < k; ++i) tmp[i] = ord[(i + sh) % k];
                    for (int i = 0; i < k; ++i) ord[i] = tmp[i];
                }
                double nsc = eval_all(ord, mid, out);
                double frac = (double)it / iters;
                double temp = T0 * std::pow(T1 / T0, frac);
                double diff = nsc - sc;
                if (diff >= 0.0 || ((double)rng() / rng.max() < std::exp(diff / temp))) {
                    sc = nsc;
                    for (int i = 0; i < k; ++i) acc[i] = ord[i];
                    if (sc > cur_best) {
                        cur_best = sc;
                        for (int i = 0; i < k; ++i) best_r[i] = ord[i];
                    }
                }
            }
            // Fast 2-opt polish on best_r
            bool imp = true;
            while (imp) {
                imp = false;
                for (int i = 0; i < k; ++i) {
                    for (int j = i + 1; j < k; ++j) {
                        std::swap(best_r[i], best_r[j]);
                        double nsc = eval_all(best_r, mid, out);
                        if (nsc > cur_best + 1e-9) {
                            cur_best = nsc;
                            imp = true;
                        } else {
                            std::swap(best_r[i], best_r[j]);
                        }
                    }
                }
            }
            if (cur_best > lbest) {
                lbest = cur_best;
                for (int i = 0; i < k; ++i) lord[i] = best_r[i];
            }
        }
        std::lock_guard<std::mutex> lk(mtx);
        if (lbest > best_sc) {
            best_sc = lbest;
            best_ord.assign(lord, lord + k);
        }
    };

    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    int mid[512], out[512];
    std::printf("mode=%d k=%d nulls=%d score=%.4f dt=%.2fs key=", mode, k, nulls, best_sc, dt);
    for (int i = 0; i < k; ++i) std::printf("%d%s", best_ord[i] + 1, i + 1 == k ? "" : ",");
    std::printf("\n");
    for (size_t i = 0; i < msgs.size(); ++i) {
        int n = apply_mode(msgs[i].ct.data(), (int)msgs[i].ct.size(), best_ord.data(), k, mode, nulls, mid, out);
        double msc = score_seq(out, n);
        std::printf("  m%zu (n=%d, %.4f): %s\n", i + 1, n, msc, to_str(out, n).c_str());
    }
    return 0;
}
