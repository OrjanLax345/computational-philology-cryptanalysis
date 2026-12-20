#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <numeric>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

static constexpr int ALPH = 26;
static constexpr int QSIZE = 26 * 26 * 26 * 26;
static constexpr int SKIP_CH = 26;

static float Q[QSIZE];
static double UPROB[ALPH];

struct XorShift64 {
    uint64_t s;
    explicit XorShift64(uint64_t seed) : s(seed ? seed : 0x9e3779b97f4a7c15ULL) {}
    inline uint64_t next() {
        uint64_t x = s;
        x ^= x << 13;
        x ^= x >> 7;
        x ^= x << 17;
        return s = x;
    }
    inline int randint(int n) { return (int)(next() % (uint64_t)n); }
    inline double uniform() { return (double)(next() >> 11) * (1.0 / 9007199254740992.0); }
};

static inline int qidx(int a, int b, int c, int d) {
    return ((a * 26 + b) * 26 + c) * 26 + d;
}

static bool load_quad(const std::string& path) {
    std::ifstream f(path, std::ios::binary);
    if (!f) return false;
    f.read(reinterpret_cast<char*>(Q), QSIZE * sizeof(float));
    if (f.gcount() != QSIZE * (std::streamsize)sizeof(float)) return false;
    // Derive exact unigram probabilities from Q marginals!
    double sum[ALPH] = {0};
    double tot = 0.0;
    for (int a = 0; a < ALPH; ++a) {
        int base = a * (26 * 26 * 26);
        double s = 0.0;
        for (int k = 0; k < 26 * 26 * 26; ++k) s += std::pow(10.0, (double)Q[base + k]);
        sum[a] = s;
        tot += s;
    }
    for (int a = 0; a < ALPH; ++a) UPROB[a] = std::max(1e-5, sum[a] / tot);
    return true;
}

static bool load_tokens(const std::string& path, std::vector<int>& toks, std::vector<std::string>& names) {
    std::ifstream f(path);
    if (!f) return false;
    std::vector<std::string> raw;
    std::string line;
    while (std::getline(f, line)) {
        if (line.empty() || line[0] == '#') continue;
        std::stringstream ss(line);
        std::string item;
        while (std::getline(ss, item, ';')) {
            while (!item.empty() && (item.front() == ' ' || item.front() == '\t' || item.front() == '\r'))
                item.erase(item.begin());
            while (!item.empty() && (item.back() == ' ' || item.back() == '\t' || item.back() == '\r'))
                item.pop_back();
            if (!item.empty()) raw.push_back(item);
        }
    }
    if (raw.empty()) return false;
    std::vector<std::string> uniq;
    for (const auto& r : raw) {
        auto it = std::find(uniq.begin(), uniq.end(), r);
        if (it == uniq.end()) {
            toks.push_back((int)uniq.size());
            uniq.push_back(r);
        } else {
            toks.push_back((int)(it - uniq.begin()));
        }
    }
    names = uniq;
    return true;
}

static inline double chi2_pen(const int lcnt[ALPH], int N, double lam) {
    if (lam <= 0.0 || N <= 0) return 0.0;
    double invN = 1.0 / (double)N;
    double chi = 0.0;
    for (int c = 0; c < ALPH; ++c) {
        double p = lcnt[c] * invN;
        double d = p - UPROB[c];
        chi += (d * d) / UPROB[c];
    }
    return lam * (double)N * chi;
}

static inline double eval_q(const std::vector<int>& toks, const std::vector<int>& mp, int& n_active) {
    int buf[2048];
    int len = 0;
    for (int t : toks) {
        int ch = mp[t];
        if (ch != SKIP_CH) buf[len++] = ch;
    }
    n_active = len;
    double sc = 0.0;
    for (int i = 0; i + 3 < len; ++i) sc += Q[qidx(buf[i], buf[i + 1], buf[i + 2], buf[i + 3])];
    return sc;
}

struct Result {
    double obj = -1e18;
    double raw_q = -1e18;
    int n_active = 0;
    int n_skip = 0;
    int restart = -1;
    std::vector<int> mp;
};

int main(int argc, char** argv) {
    if (argc < 3) {
        std::cerr << "Usage: sp53_homo_sa_v2 <quad.bin> <cipher.txt> [restarts=96] [steps=4000000] [t0=1.2] [t1=0.015] [lam=0.25] [threads=24] [max_rare_skip=0] [skip_pen=4.2] [seed=42]\n";
        return 1;
    }
    std::string quad_path = argv[1];
    std::string ct_path = argv[2];
    int restarts = (argc > 3) ? std::stoi(argv[3]) : 96;
    int steps = (argc > 4) ? std::stoi(argv[4]) : 4000000;
    double t0 = (argc > 5) ? std::stod(argv[5]) : 1.2;
    double t1 = (argc > 6) ? std::stod(argv[6]) : 0.015;
    double lam = (argc > 7) ? std::stod(argv[7]) : 0.25;
    int threads = (argc > 8) ? std::stoi(argv[8]) : 24;
    int max_rare_skip = (argc > 9) ? std::stoi(argv[9]) : 0;
    double skip_pen = (argc > 10) ? std::stod(argv[10]) : 4.2;
    uint64_t base_seed = (argc > 11) ? std::stoull(argv[11]) : 42ULL;

    if (!load_quad(quad_path)) {
        std::cerr << "Failed to load quad: " << quad_path << "\n";
        return 1;
    }
    std::vector<int> toks;
    std::vector<std::string> names;
    if (!load_tokens(ct_path, toks, names)) {
        std::cerr << "Failed to load ct: " << ct_path << "\n";
        return 1;
    }
    int N = (int)toks.size();
    int S = (int)names.size();
    std::vector<int> cnt(S, 0);
    std::vector<std::vector<int>> occ(S);
    for (int i = 0; i < N; ++i) {
        cnt[toks[i]]++;
        occ[toks[i]].push_back(i);
    }
    std::vector<std::vector<int>> win_starts(S);
    for (int s = 0; s < S; ++s) {
        std::vector<int> ws;
        for (int p : occ[s]) {
            for (int w = std::max(0, p - 3); w <= std::min(N - 4, p); ++w) ws.push_back(w);
        }
        std::sort(ws.begin(), ws.end());
        ws.erase(std::unique(ws.begin(), ws.end()), ws.end());
        win_starts[s] = std::move(ws);
    }

    // Build CDF for proportional random init
    double cdf[ALPH];
    double acc = 0.0;
    for (int a = 0; a < ALPH; ++a) { acc += UPROB[a]; cdf[a] = acc; }

    std::atomic<int> next_restart{0};
    std::mutex best_mtx;
    Result gbest;
    double log_ratio = std::log(t1 / t0);

    auto worker = [&](int tid) {
        std::vector<int> mp(S), letters(N), best_mp(S);
        int lcnt[ALPH];
        while (true) {
            int r = next_restart.fetch_add(1);
            if (r >= restarts) break;
            XorShift64 rng(base_seed + (uint64_t)r * 0x9e3779b97f4a7c15ULL + (uint64_t)tid * 1315423911ULL);
            for (int c = 0; c < ALPH; ++c) lcnt[c] = 0;
            for (int s = 0; s < S; ++s) {
                double u = rng.uniform();
                int ch = 0;
                while (ch < ALPH - 1 && u > cdf[ch]) ch++;
                mp[s] = ch;
                lcnt[ch] += cnt[s];
            }
            for (int i = 0; i < N; ++i) letters[i] = mp[toks[i]];

            if (max_rare_skip == 0) {
                double qsc = 0.0;
                for (int i = 0; i + 3 < N; ++i) qsc += Q[qidx(letters[i], letters[i + 1], letters[i + 2], letters[i + 3])];
                double pen = chi2_pen(lcnt, N, lam);
                double cur_obj = qsc - pen;
                double best_obj = cur_obj;
                double best_q = qsc;
                best_mp = mp;
                double T = t0;

                for (int st = 0; st < steps; ++st) {
                    if ((st & 255) == 0) T = t0 * std::exp(log_ratio * ((double)st / (double)steps));
                    int mv = rng.randint(20);
                    if (mv < 14) {
                        int s = rng.randint(S);
                        int old_c = mp[s];
                        int new_c = rng.randint(ALPH - 1);
                        if (new_c >= old_c) new_c++;
                        double op = 0.0, np = 0.0;
                        const auto& ws = win_starts[s];
                        for (int w : ws) op += Q[qidx(letters[w], letters[w + 1], letters[w + 2], letters[w + 3])];
                        for (int p : occ[s]) letters[p] = new_c;
                        for (int w : ws) np += Q[qidx(letters[w], letters[w + 1], letters[w + 2], letters[w + 3])];
                        lcnt[old_c] -= cnt[s];
                        lcnt[new_c] += cnt[s];
                        double npen = chi2_pen(lcnt, N, lam);
                        double d = (np - op) - (npen - pen);
                        if (d >= 0.0 || rng.uniform() < std::exp(d / T)) {
                            mp[s] = new_c;
                            qsc += (np - op);
                            pen = npen;
                            cur_obj += d;
                            if (cur_obj > best_obj) { best_obj = cur_obj; best_q = qsc; best_mp = mp; }
                        } else {
                            lcnt[old_c] += cnt[s];
                            lcnt[new_c] -= cnt[s];
                            for (int p : occ[s]) letters[p] = old_c;
                        }
                    } else if (mv < 18) {
                        int s1 = rng.randint(S), s2 = rng.randint(S);
                        int c1 = mp[s1], c2 = mp[s2];
                        if (s1 == s2 || c1 == c2) continue;
                        const auto& ws1 = win_starts[s1];
                        const auto& ws2 = win_starts[s2];
                        int buf_w[256]; int nw = 0; size_t i1 = 0, i2 = 0;
                        while (i1 < ws1.size() && i2 < ws2.size() && nw < 256) {
                            if (ws1[i1] < ws2[i2]) buf_w[nw++] = ws1[i1++];
                            else if (ws2[i2] < ws1[i1]) buf_w[nw++] = ws2[i2++];
                            else { buf_w[nw++] = ws1[i1++]; i2++; }
                        }
                        while (i1 < ws1.size() && nw < 256) buf_w[nw++] = ws1[i1++];
                        while (i2 < ws2.size() && nw < 256) buf_w[nw++] = ws2[i2++];
                        if (nw >= 256) continue;
                        double op = 0.0, np = 0.0;
                        for (int k = 0; k < nw; ++k) { int w = buf_w[k]; op += Q[qidx(letters[w], letters[w+1], letters[w+2], letters[w+3])]; }
                        for (int p : occ[s1]) letters[p] = c2;
                        for (int p : occ[s2]) letters[p] = c1;
                        for (int k = 0; k < nw; ++k) { int w = buf_w[k]; np += Q[qidx(letters[w], letters[w+1], letters[w+2], letters[w+3])]; }
                        lcnt[c1] += cnt[s2] - cnt[s1];
                        lcnt[c2] += cnt[s1] - cnt[s2];
                        double npen = chi2_pen(lcnt, N, lam);
                        double d = (np - op) - (npen - pen);
                        if (d >= 0.0 || rng.uniform() < std::exp(d / T)) {
                            mp[s1] = c2; mp[s2] = c1;
                            qsc += (np - op); pen = npen; cur_obj += d;
                            if (cur_obj > best_obj) { best_obj = cur_obj; best_q = qsc; best_mp = mp; }
                        } else {
                            lcnt[c1] -= cnt[s2] - cnt[s1];
                            lcnt[c2] -= cnt[s1] - cnt[s2];
                            for (int p : occ[s1]) letters[p] = c1;
                            for (int p : occ[s2]) letters[p] = c2;
                        }
                    } else {
                        // Global letter swap
                        int a = rng.randint(ALPH);
                        int b = rng.randint(ALPH - 1);
                        if (b >= a) b++;
                        for (int i = 0; i < N; ++i) {
                            if (letters[i] == a) letters[i] = b;
                            else if (letters[i] == b) letters[i] = a;
                        }
                        double nq = 0.0;
                        for (int i = 0; i + 3 < N; ++i) nq += Q[qidx(letters[i], letters[i+1], letters[i+2], letters[i+3])];
                        std::swap(lcnt[a], lcnt[b]);
                        double npen = chi2_pen(lcnt, N, lam);
                        double d = (nq - qsc) - (npen - pen);
                        if (d >= 0.0 || rng.uniform() < std::exp(d / T)) {
                            for (int s = 0; s < S; ++s) {
                                if (mp[s] == a) mp[s] = b;
                                else if (mp[s] == b) mp[s] = a;
                            }
                            qsc = nq; pen = npen; cur_obj += d;
                            if (cur_obj > best_obj) { best_obj = cur_obj; best_q = qsc; best_mp = mp; }
                        } else {
                            std::swap(lcnt[a], lcnt[b]);
                            for (int i = 0; i < N; ++i) {
                                if (letters[i] == a) letters[i] = b;
                                else if (letters[i] == b) letters[i] = a;
                            }
                        }
                    }
                }
                std::lock_guard<std::mutex> lk(best_mtx);
                if (best_obj > gbest.obj) {
                    gbest.obj = best_obj;
                    gbest.raw_q = best_q;
                    gbest.n_active = N;
                    gbest.n_skip = 0;
                    gbest.restart = r;
                    gbest.mp = best_mp;
                }
            } else {
                // Rare-token wildcard/skip mode (symbols with cnt[s] <= max_rare_skip can be skipped!)
                int n_active = N;
                double qsc = eval_q(toks, mp, n_active);
                double pen = chi2_pen(lcnt, n_active, lam);
                double cur_obj = qsc - pen - skip_pen * (N - n_active);
                double best_obj = cur_obj;
                double best_q = qsc;
                int best_act = n_active;
                best_mp = mp;
                double T = t0;
                int sk_steps = steps;
                for (int st = 0; st < sk_steps; ++st) {
                    if ((st & 255) == 0) T = t0 * std::exp(log_ratio * ((double)st / (double)sk_steps));
                    int s = rng.randint(S);
                    int old_c = mp[s];
                    int new_c;
                    if (old_c != SKIP_CH && cnt[s] <= max_rare_skip && rng.randint(6) == 0) {
                        new_c = SKIP_CH;
                    } else {
                        new_c = rng.randint(ALPH);
                        if (new_c == old_c) continue;
                    }
                    mp[s] = new_c;
                    if (old_c != SKIP_CH) lcnt[old_c] -= cnt[s];
                    if (new_c != SKIP_CH) lcnt[new_c] += cnt[s];
                    int na = 0;
                    double nq = eval_q(toks, mp, na);
                    double npen = chi2_pen(lcnt, na, lam);
                    double nobj = nq - npen - skip_pen * (N - na);
                    double d = nobj - cur_obj;
                    if (d >= 0.0 || rng.uniform() < std::exp(d / T)) {
                        cur_obj = nobj; qsc = nq; pen = npen; n_active = na;
                        if (cur_obj > best_obj) { best_obj = cur_obj; best_q = qsc; best_act = na; best_mp = mp; }
                    } else {
                        mp[s] = old_c;
                        if (new_c != SKIP_CH) lcnt[new_c] -= cnt[s];
                        if (old_c != SKIP_CH) lcnt[old_c] += cnt[s];
                    }
                }
                std::lock_guard<std::mutex> lk(best_mtx);
                if (best_obj > gbest.obj) {
                    gbest.obj = best_obj;
                    gbest.raw_q = best_q;
                    gbest.n_active = best_act;
                    gbest.n_skip = N - best_act;
                    gbest.restart = r;
                    gbest.mp = best_mp;
                }
            }
        }
    };

    int nt = std::max(1, std::min(threads, restarts));
    std::vector<std::thread> pool;
    for (int t = 0; t < nt; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    std::string pt;
    for (int t : toks) {
        int ch = gbest.mp[t];
        pt.push_back(ch == SKIP_CH ? '*' : (char)('A' + ch));
    }
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "BEST obj=" << gbest.obj
              << " raw_q_win=" << (gbest.raw_q / std::max(1, gbest.n_active - 3))
              << " N=" << N << " S=" << S
              << " act=" << gbest.n_active << " skip=" << gbest.n_skip
              << " restart=" << gbest.restart << "\n";
    std::cout << "PT=" << pt << "\n";
    return 0;
}
