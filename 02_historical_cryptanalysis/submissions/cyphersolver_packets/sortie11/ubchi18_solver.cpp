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

// Decrypt single columnar incomplete: write rows of width k, read cols in `order`
static inline int col_dec(const int* ct, int n, const int* order, int k, int* out) {
    int rows = n / k;
    int rem = n % k;
    int cs[32], cl[32];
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
            if (r < cl[c]) {
                out[o++] = ct[cs[c] + r];
            }
        }
    }
    return o;
}

static inline int ubchi_dec(const int* ct, int n, const int* order, int k, int n_nulls, int* mid, int* out) {
    int m = col_dec(ct, n, order, k, mid);
    int m2 = m - n_nulls;
    if (m2 <= 4) return 0;
    return col_dec(mid, m2, order, k, out);
}

static inline void mutate(std::vector<int>& o, std::mt19937_64& rng) {
    int w = (int)o.size();
    uint64_t r = rng() % 100;
    if (r < 45) {
        int i = rng() % w, j = rng() % w;
        if (i == j) j = (j + 1) % w;
        std::swap(o[i], o[j]);
    } else if (r < 72) {
        int i = rng() % w, j = rng() % w;
        if (i != j) {
            int v = o[i];
            if (i < j) { for (int t = i; t < j; ++t) o[t] = o[t + 1]; }
            else       { for (int t = i; t > j; --t) o[t] = o[t - 1]; }
            o[j] = v;
        }
    } else if (r < 90) {
        int maxb = std::max(2, w / 3);
        int bl = 2 + (int)(rng() % (maxb - 1));
        int i = rng() % (w - bl + 1);
        int buf[32];
        for (int t = 0; t < bl; ++t) buf[t] = o[i + t];
        int rem_n = w - bl;
        int rem[32], rp = 0;
        for (int t = 0; t < w; ++t) if (t < i || t >= i + bl) rem[rp++] = o[t];
        int j = rng() % (rem_n + 1);
        int op = 0;
        for (int t = 0; t < j; ++t) o[op++] = rem[t];
        for (int t = 0; t < bl; ++t) o[op++] = buf[t];
        for (int t = j; t < rem_n; ++t) o[op++] = rem[t];
    } else {
        int i = rng() % w, j = rng() % w;
        if (i > j) std::swap(i, j);
        if (j - i >= 2) std::reverse(o.begin() + i, o.begin() + j + 1);
    }
}

static std::string to_str(const int* a, int n) {
    std::string s(n, ' ');
    for (int i = 0; i < n; ++i) s[i] = (char)('A' + a[i]);
    return s;
}

int main(int argc, char** argv) {
    // Usage: ./ubchi18_solver <quad.bin> <width> <n_nulls> <restarts> <steps> <threads> <msg1> [msg2 ...]
    if (argc < 8) {
        std::cerr << "Usage: ubchi18_solver <quad.bin> <w> <nulls> <restarts> <steps> <threads> <ct1> [ct2...]\n";
        return 1;
    }
    std::ifstream fq(argv[1], std::ios::binary);
    if (!fq) { std::cerr << "Cannot open quad.bin\n"; return 1; }
    fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    int w = std::atoi(argv[2]);
    int n_nulls = std::atoi(argv[3]);
    int restarts = std::atoi(argv[4]);
    int steps = std::atoi(argv[5]);
    int threads = std::atoi(argv[6]);
    bool is_single = (n_nulls < 0);
    if (is_single) n_nulls = 0;

    std::vector<Msg> msgs;
    for (int i = 7; i < argc; ++i) {
        Msg m;
        for (const char* p = argv[i]; *p; ++p) {
            if (*p >= 'A' && *p <= 'Z') m.ct.push_back(*p - 'A');
            else if (*p >= 'a' && *p <= 'z') m.ct.push_back(*p - 'a');
        }
        msgs.push_back(m);
    }

    auto t0 = std::chrono::steady_clock::now();
    std::mutex mtx;
    double best_score = -1e9;
    std::vector<int> best_order(w);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937_64 rng(0x9E3779B97F4A7C15ULL ^ ((uint64_t)(tid + 1) * 1315423911ULL) ^ (uint64_t)w * 2654435761ULL);
        std::uniform_real_distribution<double> u01(0.0, 1.0);
        int mid[512], out[512];
        std::vector<int> cur_o(w), cand_o(w), loc_best_o(w);

        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < w; ++i) cur_o[i] = i;
            std::shuffle(cur_o.begin(), cur_o.end(), rng);

            auto eval = [&](const std::vector<int>& ord) -> double {
                double tot = 0.0;
                for (const auto& m : msgs) {
                    int len = is_single
                        ? col_dec(m.ct.data(), (int)m.ct.size(), ord.data(), w, out)
                        : ubchi_dec(m.ct.data(), (int)m.ct.size(), ord.data(), w, n_nulls, mid, out);
                    tot += score_seq(out, len);
                }
                return tot / msgs.size();
            };

            double cur = eval(cur_o);
            double loc_best = cur;
            loc_best_o = cur_o;

            for (int st = 0; st < steps; ++st) {
                double frac = (double)st / steps;
                double T = 0.30 * (1.0 - frac) + 0.008;
                cand_o = cur_o;
                mutate(cand_o, rng);
                double sc = eval(cand_o);
                double diff = sc - cur;
                if (diff >= 0.0 || u01(rng) < std::exp(diff / T)) {
                    cur_o = cand_o;
                    cur = sc;
                    if (sc > loc_best) {
                        loc_best = sc;
                        loc_best_o = cur_o;
                    }
                }
            }
            // Greedy polish (all pair swaps)
            bool imp = true;
            while (imp) {
                imp = false;
                for (int i = 0; i < w; ++i) {
                    for (int j = i + 1; j < w; ++j) {
                        std::swap(loc_best_o[i], loc_best_o[j]);
                        double sc = eval(loc_best_o);
                        if (sc > loc_best + 1e-6) {
                            loc_best = sc;
                            imp = true;
                        } else {
                            std::swap(loc_best_o[i], loc_best_o[j]);
                        }
                    }
                }
            }
            std::lock_guard<std::mutex> lk(mtx);
            if (loc_best > best_score) {
                best_score = loc_best;
                best_order = loc_best_o;
            }
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    std::printf("BEST w=%d nulls=%d score=%.4f time=%.2fs order=[", w, is_single ? -1 : n_nulls, best_score, dt);
    for (int i = 0; i < w; ++i) std::printf("%d%s", best_order[i], i + 1 == w ? "" : ",");
    std::printf("]\n");
    int mid[512], out[512];
    for (size_t i = 0; i < msgs.size(); ++i) {
        int len = is_single
            ? col_dec(msgs[i].ct.data(), (int)msgs[i].ct.size(), best_order.data(), w, out)
            : ubchi_dec(msgs[i].ct.data(), (int)msgs[i].ct.size(), best_order.data(), w, n_nulls, mid, out);
        std::string nl = "";
        if (!is_single && n_nulls > 0) {
            int m = col_dec(msgs[i].ct.data(), (int)msgs[i].ct.size(), best_order.data(), w, mid);
            nl = to_str(mid + m - n_nulls, n_nulls);
        }
        std::printf("  MSG%zu (nl='%s'): %s\n", i + 1, nl.c_str(), to_str(out, len).c_str());
    }
    return 0;
}
