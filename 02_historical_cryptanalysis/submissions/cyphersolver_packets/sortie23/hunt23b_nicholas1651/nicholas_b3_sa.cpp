#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <omp.h>
#include <random>
#include <set>
#include <string>
#include <vector>

static std::vector<float> QG;

static inline float score_runs(const std::vector<std::vector<int>>& runs, const std::vector<int>& mp) {
    float tot = 0.0f;
    int cnt = 0;
    for (const auto& r : runs) {
        int n = (int)r.size();
        for (int i = 0; i <= n - 4; ++i) {
            int a = mp[r[i]], b = mp[r[i+1]], c = mp[r[i+2]], d = mp[r[i+3]];
            int idx = ((a * 26 + b) * 26 + c) * 26 + d;
            tot += QG[idx];
            ++cnt;
        }
    }
    return tot / cnt;
}

static inline float score_str(const std::string& s) {
    std::vector<int> v;
    for (char ch : s) if (ch >= 'A' && ch <= 'Z') v.push_back(ch - 'A');
    float tot = 0.0f; int cnt = 0;
    for (int i = 0; i + 3 < (int)v.size(); ++i) {
        tot += QG[((v[i]*26 + v[i+1])*26 + v[i+2])*26 + v[i+3]];
        ++cnt;
    }
    return tot / cnt;
}

struct SAResult {
    float best_sc;
    std::vector<int> best_mp;
};

static const std::array<int, 24> ALLOWED = {
    0,1,2,3,4,5,6,7,8, 10,11,12,13,14,15,16,17,18,19, 21,22,23,24,25 // no J(9), U(20)
};

// Reindex runs so symbol IDs are 0..S-1
static std::vector<std::vector<int>> reindex(const std::vector<std::vector<int>>& in, std::vector<int>& uniq) {
    std::set<int> ss;
    for (auto& r : in) for (int x : r) ss.insert(x);
    uniq.assign(ss.begin(), ss.end());
    std::map<int, int> id;
    for (int i = 0; i < (int)uniq.size(); ++i) id[uniq[i]] = i;
    std::vector<std::vector<int>> out;
    for (auto& r : in) {
        std::vector<int> rr;
        for (int x : r) rr.push_back(id[x]);
        out.push_back(rr);
    }
    return out;
}

static SAResult run_sa(const std::vector<std::vector<int>>& runs, int S, int restarts, int steps, uint64_t seed, bool homophonic) {
    std::mt19937_64 rng(seed);
    std::uniform_real_distribution<double> U(0.0, 1.0);
    float best_sc = -1e9f;
    std::vector<int> best_mp(S, 0);
    std::vector<int> mp(S, 0), unused;
    for (int rr = 0; rr < restarts; ++rr) {
        auto pool = ALLOWED;
        std::shuffle(pool.begin(), pool.end(), rng);
        if (!homophonic) {
            for (int i = 0; i < S; ++i) mp[i] = pool[i];
            unused.assign(pool.begin() + S, pool.end());
        } else {
            for (int i = 0; i < S; ++i) mp[i] = ALLOWED[rng() % 24];
        }
        float cur = score_runs(runs, mp);
        for (int st = 0; st < steps; ++st) {
            double T = 1.2 * std::pow(0.015 / 1.2, (double)st / steps);
            if (!homophonic) {
                int s1 = rng() % S;
                if ((rng() & 1) && !unused.empty()) {
                    int ui = rng() % unused.size();
                    int old = mp[s1];
                    mp[s1] = unused[ui];
                    unused[ui] = old;
                    float nxt = score_runs(runs, mp);
                    if (nxt >= cur || U(rng) < std::exp((nxt - cur) / T)) {
                        cur = nxt;
                    } else {
                        unused[ui] = mp[s1];
                        mp[s1] = old;
                    }
                } else {
                    int s2 = rng() % S;
                    if (s1 == s2) continue;
                    std::swap(mp[s1], mp[s2]);
                    float nxt = score_runs(runs, mp);
                    if (nxt >= cur || U(rng) < std::exp((nxt - cur) / T)) {
                        cur = nxt;
                    } else {
                        std::swap(mp[s1], mp[s2]);
                    }
                }
            } else {
                int s1 = rng() % S;
                int old = mp[s1];
                int nl = ALLOWED[rng() % 24];
                if (nl == old) continue;
                mp[s1] = nl;
                float nxt = score_runs(runs, mp);
                if (nxt >= cur || U(rng) < std::exp((nxt - cur) / T)) {
                    cur = nxt;
                } else {
                    mp[s1] = old;
                }
            }
        }
        if (cur > best_sc) {
            best_sc = cur;
            best_mp = mp;
        }
    }
    return {best_sc, best_mp};
}

static void eval_mode(const char* label, const std::vector<std::vector<int>>& orig_runs, int restarts, int steps, int n_null, bool homophonic) {
    std::vector<int> uniq;
    auto runs = reindex(orig_runs, uniq);
    int S = (int)uniq.size();

    // Real: best across 8 parallel batches
    float real_best = -1e9f;
    std::vector<int> real_mp;
    #pragma omp parallel
    {
        float local_b = -1e9f; std::vector<int> local_m;
        #pragma omp for
        for (int b = 0; b < 8; ++b) {
            auto res = run_sa(runs, S, restarts / 8 + 1, steps, 424242ULL + b * 997ULL + (homophonic ? 555 : 0), homophonic);
            if (res.best_sc > local_b) { local_b = res.best_sc; local_m = res.best_mp; }
        }
        #pragma omp critical
        if (local_b > real_best) { real_best = local_b; real_mp = local_m; }
    }

    // Flatten for frequency-preserving shuffle null
    std::vector<int> flat, lens;
    for (auto& r : runs) {
        lens.push_back((int)r.size());
        for (int x : r) flat.push_back(x);
    }

    std::vector<float> null_scs(n_null);
    #pragma omp parallel for schedule(dynamic)
    for (int t = 0; t < n_null; ++t) {
        std::mt19937_64 rng(900001ULL + t * 1337ULL);
        auto arr = flat;
        std::shuffle(arr.begin(), arr.end(), rng);
        std::vector<std::vector<int>> rn;
        int pos = 0;
        for (int L : lens) {
            rn.emplace_back(arr.begin() + pos, arr.begin() + pos + L);
            pos += L;
        }
        auto res = run_sa(rn, S, restarts, steps, 777001ULL + t * 31ULL, homophonic);
        null_scs[t] = res.best_sc;
    }

    double sum = 0.0;
    for (float x : null_scs) sum += x;
    double mu = sum / n_null;
    double var = 0.0;
    int ge = 0;
    float mx = -1e9f;
    for (float x : null_scs) {
        var += (x - mu) * (x - mu);
        if (x >= real_best) ++ge;
        if (x > mx) mx = x;
    }
    double sd = std::sqrt(var / n_null);
    double z = (real_best - mu) / (sd + 1e-9);

    printf("\n=== %s (S=%d, %s, restarts=%d, steps=%d, nulls=%d) ===\n",
           label, S, homophonic ? "homophonic" : "1-to-1", restarts, steps, n_null);
    printf("  REAL best QG = %.4f | NULL mean=%.4f sd=%.4f max=%.4f | z=%+.2f | p_emp=%d/%d (%.4f)\n",
           real_best, mu, sd, mx, z, ge, n_null, (double)ge / n_null);
    printf("  Decodes: ");
    for (auto& r : runs) {
        std::string s;
        for (int x : r) s.push_back((char)('A' + real_mp[x]));
        printf("%s ", s.c_str());
    }
    printf("\n  Map: ");
    for (int i = 0; i < S; ++i) printf("%d=%c ", uniq[i], (char)('A' + real_mp[i]));
    printf("\n");
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s en_quad.bin\n", argv[0]); return 1; }
    std::ifstream f(argv[1], std::ios::binary);
    if (!f) { fprintf(stderr, "cannot open %s\n", argv[1]); return 1; }
    QG.resize(26 * 26 * 26 * 26);
    f.read((char*)QG.data(), QG.size() * sizeof(float));
    printf("Loaded QG %zu floats | sanity THEKINGHATH=%.4f XZQJVKWBMFY=%.4f\n",
           QG.size(), score_str("THEKINGHATH"), score_str("XZQJVKWBMFY"));
    printf("OpenMP max threads = %d\n", omp_get_max_threads());

    std::vector<std::vector<int>> RAW = {
        {10, 36, 13, 33},
        {1, 63, 7, 21, 60, 12},
        {69, 27, 36, 8, 33, 13, 49, 1, 15, 30},
        {1, 7, 36, 8, 5, 10, 18},
        {3, 32, 4, 8, 12, 21, 1},
    };
    std::vector<std::vector<int>> B3_P0, B3_P1, B3_P2;
    for (auto& r : RAW) {
        std::vector<int> a, b, c;
        for (int x : r) {
            a.push_back((x - 1 + 0) / 3 + 1);
            b.push_back((x - 1 + 1) / 3 + 1);
            c.push_back((x - 1 + 2) / 3 + 1);
        }
        B3_P0.push_back(a); B3_P1.push_back(b); B3_P2.push_back(c);
    }

    eval_mode("B3 phase=0 (1-to-1)", B3_P0, 400, 2000, 200, false);
    eval_mode("B3 phase=1 (1-to-1)", B3_P1, 400, 2000, 100, false);
    eval_mode("B3 phase=2 (1-to-1)", B3_P2, 400, 2000, 100, false);
    eval_mode("RAW low (1-to-1)",    RAW,   400, 2000, 100, false);
    eval_mode("RAW low (homophonic)",RAW,   400, 2000, 100, true);
    return 0;
}
