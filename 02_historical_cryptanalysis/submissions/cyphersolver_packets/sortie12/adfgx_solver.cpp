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

// German expected letter frequencies (top-to-bottom sorted, 25 letters with I=J merged!)
static constexpr double DE25_SORTED[25] = {
    0.1640, 0.0978, 0.0727, 0.0700, 0.0682, 0.0652, 0.0615, 0.0508, 0.0458, 0.0417,
    0.0344, 0.0301, 0.0273, 0.0259, 0.0253, 0.0192, 0.0189, 0.0166, 0.0142, 0.0113,
    0.0085, 0.0067, 0.0004, 0.0003, 0.0002
};
// Standard German IC with I=J merged (~0.0764; with X=punct ~0.072-0.074)
// Precompute log-fact or simple fast IC + chi2-to-sorted-freq + entropy

struct Msg {
    std::vector<uint8_t> ct; // 0..4 (A,D,F,G,X)
};

static inline int char_to_sym(char ch) {
    switch (ch) {
        case 'A': case 'a': return 0;
        case 'D': case 'd': return 1;
        case 'F': case 'f': return 2;
        case 'G': case 'g': return 3;
        case 'X': case 'x': return 4;
        default: return -1;
    }
}

static inline std::vector<uint8_t> parse_adfgx(const std::string& s) {
    std::vector<uint8_t> v;
    for (char ch : s) {
        int x = char_to_sym(ch);
        if (x >= 0) v.push_back((uint8_t)x);
    }
    return v;
}

// Columnar decrypt of ADFGX ciphertext (order[j] = physical column read at step j)
static inline int col_dec_u8(const uint8_t* ct, int n, const int* order, int k, uint8_t* out) {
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
    for (int r = 0; r < rmax; ++r)
        for (int c = 0; c < k; ++c)
            if (r < cl[c]) out[o++] = ct[cs[c] + r];
    return o;
}

static inline int col_enc_u8(const uint8_t* pt, int n, const int* order, int k, uint8_t* out) {
    int rows = n / k;
    int rem = n % k;
    int o = 0;
    for (int j = 0; j < k; ++j) {
        int c = order[j];
        int l = rows + (c < rem ? 1 : 0);
        for (int r = 0; r < l; ++r) out[o++] = pt[r * k + c];
    }
    return o;
}

// Evaluate transposition order by 25-symbol IC (optionally blended with entropy / sorted-freq fit)
struct StatScore {
    double ic;
    double score;
    int total_pairs;
};

static inline StatScore eval_trans_ic(const std::vector<Msg>& msgs, const int* order, int k, int* hist25, int metric) {
    std::memset(hist25, 0, 25 * sizeof(int));
    uint8_t buf[512];
    int tot = 0;
    for (const auto& m : msgs) {
        int n = col_dec_u8(m.ct.data(), (int)m.ct.size(), order, k, buf);
        for (int i = 0; i + 1 < n; i += 2) {
            hist25[buf[i] * 5 + buf[i + 1]]++;
            tot++;
        }
    }
    double num = 0.0;
    for (int i = 0; i < 25; ++i) num += hist25[i] * (hist25[i] - 1);
    double ic = (tot > 1) ? num / (tot * (tot - 1.0)) : 0.0;
    if (metric == 0) return {ic, ic, tot};
    if (metric == 1) {
        // Negative entropy (higher = more peaked = German!)
        double ent = 0.0;
        for (int i = 0; i < 25; ++i) {
            if (hist25[i] > 0) {
                double p = (double)hist25[i] / tot;
                ent -= p * std::log(p);
            }
        }
        return {ic, -ent, tot};
    }
    // metric == 2: exact log-likelihood against sorted German frequencies (25-symbol)!
    int s[25];
    std::memcpy(s, hist25, 25 * sizeof(int));
    std::sort(s, s + 25, std::greater<int>());
    double ll = 0.0;
    for (int i = 0; i < 25; ++i) {
        if (s[i] > 0) ll += s[i] * std::log(DE25_SORTED[i]);
    }
    // Also tiny bonus for IC so both shape & peak work together
    return {ic, ll / tot, tot};
}

// Fast exact scoring of a fixed transposition via 25-symbol monoalphabetic SA maximizing German quadgrams!
static inline double score_polybius_sa(const std::vector<std::vector<uint8_t>>& sym_msgs,
                                       std::array<int, 25>& best_map, std::mt19937& rng, int restarts = 12, int iters = 15000) {
    // 25 symbols map to 25 letters (all except 'J'=9)
    int alpha25[25];
    int p = 0;
    for (int i = 0; i < 26; ++i) if (i != 9) alpha25[p++] = i;

    auto eval_map = [&](const int* mp) -> double {
        double sum = 0.0; int w = 0;
        int dec[256];
        for (const auto& sm : sym_msgs) {
            int n = (int)sm.size();
            if (n < 4) continue;
            for (int i = 0; i < n; ++i) dec[i] = mp[sm[i]];
            int h = (dec[0] * 26 + dec[1]) * 26 + dec[2];
            double sc = 0.0;
            for (int i = 3; i < n; ++i) {
                h = (h * 26 + dec[i]) % QSIZE;
                sc += QG[h];
            }
            sum += sc;
            w += (n - 3);
        }
        return w > 0 ? sum / w : -10.0;
    };

    double gbest = -1e9;
    int cur[25], acc[25], br[25];
    for (int r = 0; r < restarts; ++r) {
        std::copy(alpha25, alpha25 + 25, acc);
        std::shuffle(acc, acc + 25, rng);
        double sc = eval_map(acc);
        double cb = sc;
        std::copy(acc, acc + 25, br);
        const double T0 = 0.35, T1 = 0.008;
        for (int it = 0; it < iters; ++it) {
            std::copy(acc, acc + 25, cur);
            int a = rng() % 25, b = rng() % 25;
            if (a == b) b = (a + 1) % 25;
            std::swap(cur[a], cur[b]);
            double nsc = eval_map(cur);
            double temp = T0 * std::pow(T1 / T0, (double)it / iters);
            double diff = nsc - sc;
            if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                sc = nsc;
                std::copy(cur, cur + 25, acc);
                if (sc > cb) { cb = sc; std::copy(cur, cur + 25, br); }
            }
        }
        if (cb > gbest) {
            gbest = cb;
            for (int i = 0; i < 25; ++i) best_map[i] = br[i];
        }
    }
    return gbest;
}

static inline std::vector<std::vector<uint8_t>> decode_to_syms(const std::vector<Msg>& msgs, const int* order, int k) {
    std::vector<std::vector<uint8_t>> out;
    uint8_t buf[512];
    for (const auto& m : msgs) {
        int n = col_dec_u8(m.ct.data(), (int)m.ct.size(), order, k, buf);
        std::vector<uint8_t> sm;
        sm.reserve(n / 2);
        for (int i = 0; i + 1 < n; i += 2) sm.push_back((uint8_t)(buf[i] * 5 + buf[i + 1]));
        out.push_back(std::move(sm));
    }
    return out;
}

static inline std::string map_to_str(const std::vector<uint8_t>& sm, const std::array<int, 25>& mp) {
    std::string s(sm.size(), 'A');
    for (size_t i = 0; i < sm.size(); ++i) s[i] = char('A' + mp[sm[i]]);
    return s;
}

// Compute exact digraph-bigram-based score during Stage 1/2!
// Notice: Stage 1 finds TOP N distinct candidate transpositions maximizing IC/LL/entropy.
// Stage 2 scores each top candidate with Polybius monoalphabetic SA maximizing German quadgrams!
struct Cand {
    double stat_sc;
    double ic;
    std::vector<int> ord;
    bool operator<(const Cand& o) const { return stat_sc > o.stat_sc; }
};

int run_attack(const std::vector<Msg>& msgs, int k, int metric, int restarts, int iters, int nthreads, int top_n,
               const std::vector<int>* true_ord = nullptr) {
    std::mutex mtx;
    std::vector<Cand> top;
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(20261219u + tid * 99991u + k * 313u + metric * 41u);
        int ord[32], acc[32], br[32], hist[25];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k; ++i) acc[i] = i;
            std::shuffle(acc, acc + k, rng);
            auto st = eval_trans_ic(msgs, acc, k, hist, metric);
            double sc = st.score, cb = sc, cic = st.ic;
            std::copy(acc, acc + k, br);

            double T0 = (metric == 0) ? 0.004 : 0.08;
            double T1 = (metric == 0) ? 0.0001 : 0.001;
            for (int it = 0; it < iters; ++it) {
                std::copy(acc, acc + k, ord);
                int mv = rng() % 10;
                int a = rng() % k, b = rng() % k;
                if (a == b) b = (a + 1) % k;
                if (mv < 6) {
                    std::swap(ord[a], ord[b]);
                } else if (mv < 8) {
                    int tmp = ord[a];
                    if (a < b) { for (int i = a; i < b; ++i) ord[i] = ord[i + 1]; ord[b] = tmp; }
                    else { for (int i = a; i > b; --i) ord[i] = ord[i - 1]; ord[b] = tmp; }
                } else {
                    std::reverse(ord + std::min(a, b), ord + std::max(a, b) + 1);
                }
                auto nst = eval_trans_ic(msgs, ord, k, hist, metric);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nst.score - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nst.score;
                    std::copy(ord, ord + k, acc);
                    if (sc > cb) { cb = sc; cic = nst.ic; std::copy(ord, ord + k, br); }
                }
            }
            // Fast 2-opt polish on br
            bool imp = true;
            while (imp) {
                imp = false;
                for (int i = 0; i < k; ++i) {
                    for (int j = i + 1; j < k; ++j) {
                        std::swap(br[i], br[j]);
                        auto nst = eval_trans_ic(msgs, br, k, hist, metric);
                        if (nst.score > cb + 1e-12) {
                            cb = nst.score; cic = nst.ic; imp = true;
                        } else {
                            std::swap(br[i], br[j]);
                        }
                    }
                }
            }
            std::lock_guard<std::mutex> lk(mtx);
            Cand c{cb, cic, std::vector<int>(br, br + k)};
            if ((int)top.size() < top_n || cb > top.back().stat_sc) {
                bool dup = false;
                for (const auto& x : top) if (x.ord == c.ord) { dup = true; break; }
                if (!dup) {
                    top.push_back(std::move(c));
                    std::sort(top.begin(), top.end());
                    if ((int)top.size() > top_n) top.pop_back();
                }
            }
        }
    };

    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    // Stage 2: Score top candidates with Polybius monoalphabetic SA maximizing German quadgrams!
    double best_qg = -1e9;
    int best_idx = 0;
    std::array<int, 25> best_mp{};
    std::vector<std::vector<uint8_t>> best_sms;
    std::atomic<int> idx_a{0};
    auto worker2 = [&](int tid) {
        std::mt19937 rng(8888u + tid * 331u + k * 19u);
        while (true) {
            int i = idx_a.fetch_add(1);
            if (i >= (int)top.size()) break;
            auto sms = decode_to_syms(msgs, top[i].ord.data(), k);
            std::array<int, 25> mp{};
            double qg = score_polybius_sa(sms, mp, rng, 16, 18000);
            std::lock_guard<std::mutex> lk(mtx);
            if (qg > best_qg) {
                best_qg = qg; best_idx = i; best_mp = mp; best_sms = std::move(sms);
            }
        }
    };
    std::vector<std::thread> ths2;
    for (int t = 0; t < std::min(nthreads, (int)top.size()); ++t) ths2.emplace_back(worker2, t);
    for (auto& th : ths2) th.join();

    // Also compute true key IC if calibration
    std::string extra = "";
    if (true_ord) {
        int hist[25];
        auto tst = eval_trans_ic(msgs, true_ord->data(), k, hist, metric);
        char b[128];
        std::snprintf(b, sizeof(b), " TRUE_IC=%.4f TRUE_STAT=%.4f EXACT=%s",
                      tst.ic, tst.score, (top[best_idx].ord == *true_ord) ? "YES" : "NO");
        extra = b;
    }
    std::printf("k=%2d m=%d topIC=%.4f topStat=%.4f bestQG=%.4f dt=%.2fs%s key=",
                k, metric, top[0].ic, top[0].stat_sc, best_qg, dt, extra.c_str());
    for (int i = 0; i < k; ++i) std::printf("%d%s", top[best_idx].ord[i] + 1, i + 1 == k ? "" : ",");
    std::printf("\n");
    for (size_t i = 0; i < best_sms.size(); ++i) {
        std::printf("  m%zu (%zu): %s\n", i + 1, best_sms[i].size(), map_to_str(best_sms[i], best_mp).c_str());
    }
    return 0;
}

int main(int argc, char** argv) {
    // Usage:
    //   adfgx_solver attack <qg.bin> <k> <metric 0=IC,1=NegEnt,2=LL> <restarts> <iters> <threads> <top_n> <ct1> [ct2 ...]
    //   adfgx_solver calib  <qg.bin> <k> <metric> <restarts> <iters> <threads> <top_n> <pt1> [pt2 ...]
    if (argc < 10) {
        std::cerr << "Usage: adfgx_solver <attack|calib> qg.bin k metric restarts iters threads top_n msg1 [msg2 ...]\n";
        return 1;
    }
    std::string cmd = argv[1];
    std::ifstream fq(argv[2], std::ios::binary);
    if (!fq) { std::cerr << "Cannot open " << argv[2] << "\n"; return 1; }
    fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    int k = std::atoi(argv[3]);
    int metric = std::atoi(argv[4]);
    int restarts = std::atoi(argv[5]);
    int iters = std::atoi(argv[6]);
    int nthreads = std::atoi(argv[7]);
    int top_n = std::atoi(argv[8]);

    if (cmd == "attack") {
        std::vector<Msg> msgs;
        for (int i = 9; i < argc; ++i) msgs.push_back({parse_adfgx(argv[i])});
        return run_attack(msgs, k, metric, restarts, iters, nthreads, top_n, nullptr);
    } else if (cmd == "calib") {
        // Plant random square & random key, encrypt pts, run blind attack!
        std::mt19937 rng(20260313u + k * 97u);
        int alpha25[25], p = 0;
        for (int i = 0; i < 26; ++i) if (i != 9) alpha25[p++] = i;
        std::shuffle(alpha25, alpha25 + 25, rng);
        int rmap[26], cmap[26];
        for (int i = 0; i < 25; ++i) { rmap[alpha25[i]] = i / 5; cmap[alpha25[i]] = i % 5; }
        rmap[9] = rmap[8]; cmap[9] = cmap[8]; // J=I

        std::vector<int> tord(k);
        for (int i = 0; i < k; ++i) tord[i] = i;
        std::shuffle(tord.begin(), tord.end(), rng);

        std::vector<Msg> msgs;
        uint8_t inter[512], out[512];
        for (int i = 9; i < argc; ++i) {
            std::string pt = argv[i];
            int n = 0;
            for (char ch : pt) {
                int x = (ch >= 'A' && ch <= 'Z') ? ch - 'A' : (ch >= 'a' && ch <= 'z' ? ch - 'a' : -1);
                if (x >= 0) { inter[n++] = (uint8_t)rmap[x]; inter[n++] = (uint8_t)cmap[x]; }
            }
            col_enc_u8(inter, n, tord.data(), k, out);
            msgs.push_back({std::vector<uint8_t>(out, out + n)});
        }
        return run_attack(msgs, k, metric, restarts, iters, nthreads, top_n, &tord);
    }
    return 1;
}
