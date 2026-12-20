#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <unordered_map>
#include <vector>
#include <omp.h>

static constexpr int QSIZE = 26 * 26 * 26 * 26;
static constexpr double LA_FREQ[26] = {
    0.085, 0.016, 0.041, 0.027, 0.115, 0.009, 0.010, 0.006, 0.110, 0.0001,
    0.0001, 0.036, 0.052, 0.064, 0.055, 0.029, 0.019, 0.062, 0.075, 0.083,
    0.082, 0.012, 0.0001, 0.005, 0.0005, 0.0005
};

static std::vector<float> load_quad(const std::string& path) {
    std::ifstream f(path, std::ios::binary);
    std::vector<float> q(QSIZE);
    f.read(reinterpret_cast<char*>(q.data()), QSIZE * sizeof(float));
    return q;
}

static inline double score_segs(const std::vector<std::vector<int>>& segs, const std::vector<int>& key, const std::vector<float>& q, double lam) {
    double s = 0.0; int qcnt = 0; int cnt[26] = {0}; int tot = 0; int buf[64];
    for (const auto& seg : segs) {
        int m = 0;
        for (int sym : seg) { int ch = key[sym]; buf[m++] = ch; cnt[ch]++; tot++; }
        for (int i = 0; i + 3 < m; ++i) {
            s += q[((buf[i]*26 + buf[i+1])*26 + buf[i+2])*26 + buf[i+3]];
            qcnt++;
        }
    }
    if (!qcnt) return -1e9;
    double qg = s / qcnt;
    if (lam == 0.0) return qg;
    double chi2 = 0.0;
    for (int c = 0; c < 26; ++c) {
        double e = std::max(0.15, LA_FREQ[c] * tot);
        double d = cnt[c] - e;
        chi2 += d * d / e;
    }
    return qg - lam * (chi2 / std::max(1.0, (double)tot));
}

static double solve_one(const std::vector<std::vector<int>>& segs, int S, const std::vector<float>& q, const std::vector<int>& pool, int restarts, int steps, double lam, unsigned seed, double& out_qg) {
    double gbest = -1e9; double gqg = -1e9;
    #pragma omp parallel
    {
        std::mt19937 rng(seed + omp_get_thread_num() * 9973u);
        std::uniform_real_distribution<double> uni(0.0, 1.0);
        std::uniform_int_distribution<int> ds(0, S - 1), dp(0, (int)pool.size() - 1);
        double lb = -1e9, lqg = -1e9;
        #pragma omp for schedule(dynamic)
        for (int r = 0; r < restarts; ++r) {
            std::vector<int> key(S);
            for (int i = 0; i < S; ++i) key[i] = pool[dp(rng)];
            double cur = score_segs(segs, key, q, lam), b = cur;
            auto bkey = key;
            for (int st = 0; st < steps; ++st) {
                double T = 0.25 * std::pow(0.008, (double)st / steps);
                if (uni(rng) < 0.72) {
                    int i = ds(rng), oc = key[i], nc = pool[dp(rng)];
                    if (nc == oc) continue;
                    key[i] = nc;
                    double nx = score_segs(segs, key, q, lam), d = nx - cur;
                    if (d >= 0 || uni(rng) < std::exp(d / T)) { cur = nx; if (cur > b) { b = cur; bkey = key; } }
                    else key[i] = oc;
                } else {
                    int i = ds(rng), j = ds(rng);
                    if (i == j || key[i] == key[j]) continue;
                    std::swap(key[i], key[j]);
                    double nx = score_segs(segs, key, q, lam), d = nx - cur;
                    if (d >= 0 || uni(rng) < std::exp(d / T)) { cur = nx; if (cur > b) { b = cur; bkey = key; } }
                    else std::swap(key[i], key[j]);
                }
            }
            if (b > lb) { lb = b; lqg = score_segs(segs, bkey, q, 0.0); }
        }
        #pragma omp critical
        { if (lb > gbest) { gbest = lb; gqg = lqg; } }
    }
    out_qg = gqg;
    return gbest;
}

int main(int argc, char** argv) {
    auto q = load_quad(argv[1]);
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
    std::unordered_map<int, int> s2i;
    std::vector<int> flat, lens;
    for (const auto& rs : raw_segs) {
        lens.push_back((int)rs.size());
        for (int x : rs) { if (!s2i.count(x)) s2i[x] = (int)s2i.size(); flat.push_back(s2i[x]); }
    }
    int S = (int)s2i.size();
    std::vector<int> pool;
    for (int c = 0; c < 26; ++c) {
        int cp = std::max(0, (int)std::lround(LA_FREQ[c] * 200));
        for (int k = 0; k < cp; ++k) pool.push_back(c);
    }
    auto mk = [&](const std::vector<int>& f) {
        std::vector<std::vector<int>> sg; int p = 0;
        for (int l : lens) { if (l >= 4) sg.emplace_back(f.begin()+p, f.begin()+p+l); p += l; }
        return sg;
    };
    double rqg = 0;
    double robj = solve_one(mk(flat), S, q, pool, 480, 150000, 0.6, 1001, rqg);
    std::cout << "REAL obj=" << robj << " qg=" << rqg << "\n";
    std::mt19937 rng(4242);
    double sum = 0, sum2 = 0; int ge = 0;
    for (int t = 0; t < 10; ++t) {
        auto sh = flat;
        std::shuffle(sh.begin(), sh.end(), rng);
        double nqg = 0;
        double nobj = solve_one(mk(sh), S, q, pool, 480, 150000, 0.6, 2000 + t*37, nqg);
        sum += nobj; sum2 += nobj*nobj;
        if (nobj >= robj) ge++;
        std::cout << "NULL[" << t << "] obj=" << nobj << " qg=" << nqg << "\n";
    }
    double mu = sum / 10.0, sd = std::sqrt(std::max(1e-12, sum2/10.0 - mu*mu));
    std::cout << "NULL mean=" << mu << " sd=" << sd << " z=" << (robj - mu)/sd << " ge=" << ge << "/10\n";
    return 0;
}
