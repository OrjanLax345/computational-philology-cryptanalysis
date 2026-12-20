#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
#include <omp.h>

static constexpr int ALPHA = 26;
static constexpr int QSIZE = 26 * 26 * 26 * 26;

// Latin letter frequencies (from classic/medieval Latin)
static constexpr double LA_FREQ[26] = {
    0.085, 0.016, 0.041, 0.027, 0.115, 0.009, 0.010, 0.006, 0.110, 0.0001,
    0.0001, 0.036, 0.052, 0.064, 0.055, 0.029, 0.019, 0.062, 0.075, 0.083,
    0.082, 0.012, 0.0001, 0.005, 0.0005, 0.0005
};

static std::vector<float> load_quad(const std::string& path) {
    std::ifstream f(path, std::ios::binary);
    if (!f) { std::cerr << "Cannot open " << path << "\n"; std::exit(1); }
    std::vector<float> q(QSIZE);
    f.read(reinterpret_cast<char*>(q.data()), QSIZE * sizeof(float));
    return q;
}

static inline double score_segs(
    const std::vector<std::vector<int>>& segs,
    const std::vector<int>& key,
    const std::vector<float>& q,
    int N,
    double lam,
    int use_null // -1 if no null symbol (26=null)
) {
    double s = 0.0;
    int qcnt = 0;
    int cnt[26] = {0};
    int tot = 0;
    int buf[64];
    for (const auto& seg : segs) {
        int m = 0;
        for (int sym : seg) {
            int ch = key[sym];
            if (ch >= 0 && ch < 26) {
                buf[m++] = ch;
                cnt[ch]++;
                tot++;
            }
        }
        for (int i = 0; i + 3 < m; ++i) {
            int idx = ((buf[i] * 26 + buf[i+1]) * 26 + buf[i+2]) * 26 + buf[i+3];
            s += q[idx];
            qcnt++;
        }
    }
    if (qcnt == 0) return -1e9;
    double qg = s / qcnt;
    // unigram chi2 regularizer to prevent collapse to EEEE
    double chi2 = 0.0;
    for (int c = 0; c < 26; ++c) {
        double exp_c = std::max(0.15, LA_FREQ[c] * tot);
        double d = cnt[c] - exp_c;
        chi2 += (d * d) / exp_c;
    }
    double norm_chi2 = chi2 / std::max(1.0, (double)tot);
    return qg - lam * norm_chi2;
}

int main(int argc, char** argv) {
    if (argc < 4) {
        std::cerr << "usage: l88_homo_sa <la_quad.bin> <mode:0=all,1=low_only,2=null217> <restarts> [steps] [lam]\n";
        return 1;
    }
    auto q = load_quad(argv[1]);
    int mode = std::atoi(argv[2]);
    int restarts = std::atoi(argv[3]);
    int steps = argc > 4 ? std::atoi(argv[4]) : 350000;
    double lam = argc > 5 ? std::atof(argv[5]) : 0.6;

    // Exact L88 segments (130 tokens, 56 unique)
    std::vector<std::vector<int>> raw_segs = {
        {203,7,44,211,3,164,145,50,51,2,217,50,5,10,195,50,217,77,41,144,217,50,5,158,165,45,217,76},
        {50,183,150,111,92,215,51,3,99,45,217,175,80,41,180},
        {41,50},
        {48,49,3,207,45,216,44},
        {123,219,193,44},
        {283},
        {75,41,46,197,44,46,4,157,217,180,7,50},
        {158,129,219,50,94,107,45,208,50,222,56,41,195,41},
        {194,175,45,217,80,41,180,7,44,2,49,166,50,217,217,41,246,44},
        {292,44},
        {150,286},
        {215,45,217,50,183,49,108,157,217,194,175,45,217,80,41,180,41,50,2,95,166,50,217,217,41},
    };

    // Map unique symbols -> 0..S-1
    std::unordered_map<int, int> s2i;
    std::vector<int> i2s;
    std::vector<std::vector<int>> segs;
    int N = 0;
    for (const auto& rs : raw_segs) {
        std::vector<int> s;
        for (int x : rs) {
            if (mode == 2 && x == 217) continue; // drop 217 as null test
            if (mode == 1 && x > 56) continue;
            if (!s2i.count(x)) { s2i[x] = (int)i2s.size(); i2s.push_back(x); }
            s.push_back(s2i[x]);
            N++;
        }
        if (s.size() >= 4) segs.push_back(s);
    }
    int S = (int)i2s.size();
    std::cout << "mode=" << mode << " N=" << N << " S=" << S << " segs>=4:" << segs.size() << " lam=" << lam << "\n";

    // Build Latin weighted alphabet pool (avoid j,k,w,y,z)
    std::vector<int> pool;
    for (int c = 0; c < 26; ++c) {
        int copies = std::max(0, (int)std::lround(LA_FREQ[c] * 200));
        for (int k = 0; k < copies; ++k) pool.push_back(c);
    }

    double gbest = -1e9;
    std::vector<int> gkey(S, 0);
    double gbest_qg = -1e9;

    #pragma omp parallel
    {
        std::mt19937 rng(16820426u + omp_get_thread_num() * 9973u + mode * 131u);
        std::uniform_real_distribution<double> uni(0.0, 1.0);
        std::uniform_int_distribution<int> ds(0, S - 1);
        std::uniform_int_distribution<int> dp(0, (int)pool.size() - 1);

        double lbest = -1e9;
        std::vector<int> lkey(S, 0);
        double lbest_qg = -1e9;

        #pragma omp for schedule(dynamic)
        for (int r = 0; r < restarts; ++r) {
            std::vector<int> key(S);
            for (int i = 0; i < S; ++i) key[i] = pool[dp(rng)];
            double cur = score_segs(segs, key, q, N, lam, -1);
            double b = cur;
            auto bkey = key;
            double T0 = 0.25, T1 = 0.002;
            for (int step = 0; step < steps; ++step) {
                double frac = (double)step / steps;
                double T = T0 * std::pow(T1 / T0, frac);
                if (uni(rng) < 0.72) {
                    int i = ds(rng);
                    int oldc = key[i];
                    int newc = pool[dp(rng)];
                    if (newc == oldc) continue;
                    key[i] = newc;
                    double nxt = score_segs(segs, key, q, N, lam, -1);
                    double d = nxt - cur;
                    if (d >= 0 || uni(rng) < std::exp(d / T)) {
                        cur = nxt;
                        if (cur > b) { b = cur; bkey = key; }
                    } else key[i] = oldc;
                } else {
                    int i = ds(rng), j = ds(rng);
                    if (i == j || key[i] == key[j]) continue;
                    std::swap(key[i], key[j]);
                    double nxt = score_segs(segs, key, q, N, lam, -1);
                    double d = nxt - cur;
                    if (d >= 0 || uni(rng) < std::exp(d / T)) {
                        cur = nxt;
                        if (cur > b) { b = cur; bkey = key; }
                    } else std::swap(key[i], key[j]);
                }
            }
            if (b > lbest) {
                lbest = b;
                lkey = bkey;
                lbest_qg = score_segs(segs, bkey, q, N, 0.0, -1);
            }
        }
        #pragma omp critical
        {
            if (lbest > gbest) {
                gbest = lbest; gkey = lkey; gbest_qg = lbest_qg;
            }
        }
    }

    std::cout << "BEST obj=" << gbest << " pure_QG=" << gbest_qg << "\n";
    for (size_t si = 0; si < raw_segs.size(); ++si) {
        std::cout << "S" << (si+1) << ": ";
        for (int x : raw_segs[si]) {
            if (mode == 2 && x == 217) { std::cout << "_"; continue; }
            if (mode == 1 && x > 56) { std::cout << "."; continue; }
            std::cout << (char)('a' + gkey[s2i[x]]);
        }
        std::cout << "\n";
    }
    return 0;
}
