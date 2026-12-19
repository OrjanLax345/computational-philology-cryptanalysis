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

static constexpr int QSIZE = 456976;
static float QG[QSIZE];

struct Msg { std::vector<uint8_t> ct; };

static inline int c2s(char ch) {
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
    for (char c : s) { int x = c2s(c); if (x >= 0) v.push_back((uint8_t)x); }
    return v;
}

static inline int col_dec_u8(const uint8_t* ct, int n, const int* order, int k, uint8_t* out) {
    int rows = n / k, rem = n % k;
    int cs[32], cl[32], pos = 0;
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

static inline int col_enc_u8(const uint8_t* pt, int n, const int* order, int k, uint8_t* out) {
    int rows = n / k, rem = n % k, o = 0;
    for (int j = 0; j < k; ++j) {
        int c = order[j];
        int l = rows + (c < rem ? 1 : 0);
        for (int r = 0; r < l; ++r) out[o++] = pt[r * k + c];
    }
    return o;
}

static inline double eval_joint(const std::vector<Msg>& msgs, const int* order, int k, const int* mp) {
    uint8_t buf[512];
    int dec[256];
    double sum = 0.0;
    int w = 0;
    for (const auto& m : msgs) {
        int n = col_dec_u8(m.ct.data(), (int)m.ct.size(), order, k, buf);
        int np = n / 2;
        if (np < 4) continue;
        for (int i = 0; i < np; ++i) dec[i] = mp[buf[2 * i] * 5 + buf[2 * i + 1]];
        int h = (dec[0] * 26 + dec[1]) * 26 + dec[2];
        double sc = 0.0;
        for (int i = 3; i < np; ++i) {
            h = (h * 26 + dec[i]) % QSIZE;
            sc += QG[h];
        }
        sum += sc;
        w += (np - 3);
    }
    return w > 0 ? sum / w : -10.0;
}

// Fast exact Polybius polish given fixed key order
static inline double polish_map(const std::vector<Msg>& msgs, const int* order, int k, int* mp, std::mt19937& rng, int steps) {
    uint8_t buf[512];
    std::vector<std::vector<uint8_t>> sms;
    sms.reserve(msgs.size());
    for (const auto& m : msgs) {
        int n = col_dec_u8(m.ct.data(), (int)m.ct.size(), order, k, buf);
        std::vector<uint8_t> sm(n / 2);
        for (int i = 0; i < n / 2; ++i) sm[i] = (uint8_t)(buf[2 * i] * 5 + buf[2 * i + 1]);
        sms.push_back(std::move(sm));
    }
    auto sc_mp = [&](const int* x) -> double {
        double sum = 0.0; int w = 0; int dec[256];
        for (const auto& sm : sms) {
            int np = (int)sm.size();
            if (np < 4) continue;
            for (int i = 0; i < np; ++i) dec[i] = x[sm[i]];
            int h = (dec[0] * 26 + dec[1]) * 26 + dec[2];
            double sc = 0.0;
            for (int i = 3; i < np; ++i) { h = (h * 26 + dec[i]) % QSIZE; sc += QG[h]; }
            sum += sc; w += (np - 3);
        }
        return w > 0 ? sum / w : -10.0;
    };
    int acc[25], cur[25], br[25];
    std::copy(mp, mp + 25, acc);
    std::copy(mp, mp + 25, br);
    double sc = sc_mp(acc), cb = sc;
    const double T0 = 0.28, T1 = 0.008;
    for (int it = 0; it < steps; ++it) {
        std::copy(acc, acc + 25, cur);
        int a = rng() % 25, b = rng() % 25;
        if (a == b) b = (a + 1) % 25;
        std::swap(cur[a], cur[b]);
        double nsc = sc_mp(cur);
        double temp = T0 * std::pow(T1 / T0, (double)it / steps);
        double diff = nsc - sc;
        if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
            sc = nsc; std::copy(cur, cur + 25, acc);
            if (sc > cb) { cb = sc; std::copy(cur, cur + 25, br); }
        }
    }
    std::copy(br, br + 25, mp);
    return cb;
}

int run_joint(const std::vector<Msg>& msgs, int k, int restarts, int rounds, int nthreads, const std::vector<int>* true_ord = nullptr) {
    int alpha25[25]; int p = 0;
    for (int i = 0; i < 26; ++i) if (i != 9) alpha25[p++] = i;

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_ord(k);
    std::array<int, 25> best_mp{};
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(314159u + tid * 9973u + k * 257u);
        int ord[32], cand[32], mp[25], bmp[25], bord[32];
        double lbest = -1e9;
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k; ++i) ord[i] = i;
            std::shuffle(ord, ord + k, rng);
            std::copy(alpha25, alpha25 + 25, mp);
            std::shuffle(mp, mp + 25, rng);

            double cur = polish_map(msgs, ord, k, mp, rng, 4000);
            double rbest = cur;
            std::copy(ord, ord + k, bord);
            std::copy(mp, mp + 25, bmp);

            for (int rd = 0; rd < rounds; ++rd) {
                // Perturb key order with swap/insert/rev + accept by SA over joint QG!
                const double T0 = 0.22, T1 = 0.008;
                double temp = T0 * std::pow(T1 / T0, (double)rd / rounds);
                for (int step = 0; step < 350; ++step) {
                    std::copy(ord, ord + k, cand);
                    int mv = rng() % 10;
                    int a = rng() % k, b = rng() % k;
                    if (a == b) b = (a + 1) % k;
                    if (mv < 6) std::swap(cand[a], cand[b]);
                    else if (mv < 8) {
                        int t = cand[a];
                        if (a < b) { for (int i = a; i < b; ++i) cand[i] = cand[i + 1]; cand[b] = t; }
                        else { for (int i = a; i > b; --i) cand[i] = cand[i - 1]; cand[b] = t; }
                    } else {
                        std::reverse(cand + std::min(a, b), cand + std::max(a, b) + 1);
                    }
                    double nsc = eval_joint(msgs, cand, k, mp);
                    double diff = nsc - cur;
                    if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                        cur = nsc;
                        std::copy(cand, cand + k, ord);
                        if (cur > rbest) { rbest = cur; std::copy(ord, ord + k, bord); std::copy(mp, mp + 25, bmp); }
                    }
                }
                // Now re-optimize Polybius square!
                cur = polish_map(msgs, ord, k, mp, rng, 2500);
                if (cur > rbest) { rbest = cur; std::copy(ord, ord + k, bord); std::copy(mp, mp + 25, bmp); }
            }
            // Final deep Polybius polish on rbest
            double fsc = polish_map(msgs, bord, k, bmp, rng, 15000);
            if (fsc > lbest) {
                lbest = fsc;
                std::lock_guard<std::mutex> lk(mtx);
                if (fsc > best_sc) {
                    best_sc = fsc;
                    best_ord.assign(bord, bord + k);
                    std::copy(bmp, bmp + 25, best_mp.begin());
                }
            }
        }
    };

    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    std::string ex = "";
    if (true_ord) ex = (*true_ord == best_ord) ? " EXACT=YES" : " EXACT=NO";
    std::printf("JOINT k=%2d bestQG=%.4f dt=%.2fs%s key=", k, best_sc, dt, ex.c_str());
    for (int i = 0; i < k; ++i) std::printf("%d%s", best_ord[i] + 1, i + 1 == k ? "" : ",");
    std::printf("\n");
    uint8_t buf[512];
    for (size_t i = 0; i < msgs.size(); ++i) {
        int n = col_dec_u8(msgs[i].ct.data(), (int)msgs[i].ct.size(), best_ord.data(), k, buf);
        std::string s(n / 2, 'A');
        for (int j = 0; j < n / 2; ++j) s[j] = char('A' + best_mp[buf[2 * j] * 5 + buf[2 * j + 1]]);
        std::printf("  m%zu (%d): %s\n", i + 1, n / 2, s.c_str());
    }
    return 0;
}

int main(int argc, char** argv) {
    // adfgx_qg <attack|calib> qg.bin k restarts rounds threads msg1 [msg2 ...]
    if (argc < 8) return 1;
    std::string cmd = argv[1];
    std::ifstream fq(argv[2], std::ios::binary);
    fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    int k = std::atoi(argv[3]);
    int restarts = std::atoi(argv[4]);
    int rounds = std::atoi(argv[5]);
    int nthreads = std::atoi(argv[6]);

    if (cmd == "attack") {
        std::vector<Msg> msgs;
        for (int i = 7; i < argc; ++i) msgs.push_back({parse_adfgx(argv[i])});
        return run_joint(msgs, k, restarts, rounds, nthreads, nullptr);
    } else {
        std::mt19937 rng(20260313u + k * 97u);
        int alpha25[25], p = 0;
        for (int i = 0; i < 26; ++i) if (i != 9) alpha25[p++] = i;
        std::shuffle(alpha25, alpha25 + 25, rng);
        int rmap[26], cmap[26];
        for (int i = 0; i < 25; ++i) { rmap[alpha25[i]] = i / 5; cmap[alpha25[i]] = i % 5; }
        rmap[9] = rmap[8]; cmap[9] = cmap[8];
        std::vector<int> tord(k);
        for (int i = 0; i < k; ++i) tord[i] = i;
        std::shuffle(tord.begin(), tord.end(), rng);
        std::vector<Msg> msgs;
        uint8_t inter[512], out[512];
        for (int i = 7; i < argc; ++i) {
            int n = 0;
            for (char ch : std::string(argv[i])) {
                int x = (ch >= 'A' && ch <= 'Z') ? ch - 'A' : (ch >= 'a' && ch <= 'z' ? ch - 'a' : -1);
                if (x >= 0) { inter[n++] = (uint8_t)rmap[x]; inter[n++] = (uint8_t)cmap[x]; }
            }
            col_enc_u8(inter, n, tord.data(), k, out);
            msgs.push_back({std::vector<uint8_t>(out, out + n)});
        }
        return run_joint(msgs, k, restarts, rounds, nthreads, &tord);
    }
}
