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

struct Msg {
    std::vector<int> ct;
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
    for (int r = 0; r < rmax; ++r)
        for (int c = 0; c < k; ++c)
            if (r < cl[c]) out[o++] = ct[cs[c] + r];
    return o;
}

static inline int col_enc(const int* pt, int n, const int* order, int k, int* out) {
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

// Subcommand 1: dbl2 <qg> <k1> <k2> <restarts> <iters> <threads> <ct1> [ct2 ...]
int cmd_dbl2(int argc, char** argv) {
    int k1 = std::atoi(argv[3]);
    int k2 = std::atoi(argv[4]);
    int restarts = std::atoi(argv[5]);
    int iters = std::atoi(argv[6]);
    int nthreads = std::atoi(argv[7]);
    std::vector<Msg> msgs;
    for (int i = 8; i < argc; ++i) msgs.push_back({parse_ct(argv[i])});

    auto eval = [&](const int* o1, const int* o2, int* mid, int* out) -> double {
        double sum = 0.0; int w = 0;
        for (const auto& m : msgs) {
            int n1 = col_dec(m.ct.data(), (int)m.ct.size(), o1, k1, mid);
            int n2 = col_dec(mid, n1, o2, k2, out);
            sum += score_seq(out, n2) * (n2 - 3);
            w += (n2 - 3);
        }
        return sum / w;
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> b1(k1), b2(k2);
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(777u + tid * 31337u + k1 * 97u + k2 * 19u);
        int o1[32], o2[32], a1[32], a2[32], r1[32], r2[32], mid[512], out[512];
        double lbest = -1e9;
        int lo1[32], lo2[32];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k1; ++i) a1[i] = i;
            for (int i = 0; i < k2; ++i) a2[i] = i;
            std::shuffle(a1, a1 + k1, rng);
            std::shuffle(a2, a2 + k2, rng);
            double sc = eval(a1, a2, mid, out);
            double cb = sc;
            std::copy(a1, a1 + k1, r1); std::copy(a2, a2 + k2, r2);
            const double T0 = 0.30, T1 = 0.005;
            for (int it = 0; it < iters; ++it) {
                std::copy(a1, a1 + k1, o1); std::copy(a2, a2 + k2, o2);
                int which = rng() % 2;
                int* o = which ? o2 : o1;
                int k = which ? k2 : k1;
                int mv = rng() % 10;
                int a = rng() % k, b = rng() % k;
                if (a == b) b = (a + 1) % k;
                if (mv < 6) std::swap(o[a], o[b]);
                else if (mv < 9) {
                    int tmp = o[a];
                    if (a < b) { for (int i = a; i < b; ++i) o[i] = o[i+1]; o[b] = tmp; }
                    else { for (int i = a; i > b; --i) o[i] = o[i-1]; o[b] = tmp; }
                } else {
                    int lo = std::min(a, b), hi = std::max(a, b);
                    std::reverse(o + lo, o + hi + 1);
                }
                double nsc = eval(o1, o2, mid, out);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc;
                    std::copy(o1, o1 + k1, a1); std::copy(o2, o2 + k2, a2);
                    if (sc > cb) { cb = sc; std::copy(o1, o1 + k1, r1); std::copy(o2, o2 + k2, r2); }
                }
            }
            if (cb > lbest) { lbest = cb; std::copy(r1, r1 + k1, lo1); std::copy(r2, r2 + k2, lo2); }
        }
        std::lock_guard<std::mutex> lk(mtx);
        if (lbest > best_sc) { best_sc = lbest; b1.assign(lo1, lo1 + k1); b2.assign(lo2, lo2 + k2); }
    };

    auto t0 = std::chrono::steady_clock::now();
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    std::printf("dbl2 k1=%d k2=%d score=%.4f dt=%.2fs\n", k1, k2, best_sc, dt);
    int mid[512], out[512];
    for (size_t i = 0; i < msgs.size(); ++i) {
        int n1 = col_dec(msgs[i].ct.data(), (int)msgs[i].ct.size(), b1.data(), k1, mid);
        int n2 = col_dec(mid, n1, b2.data(), k2, out);
        std::printf("  m%zu (%.4f): %s\n", i+1, score_seq(out, n2), to_str(out, n2).c_str());
    }
    return 0;
}

// Subcommand 2: grille10 <qg> <restarts> <iters> <threads> <ct100>
int cmd_grille10(int argc, char** argv) {
    int restarts = std::atoi(argv[3]);
    int iters = std::atoi(argv[4]);
    int nthreads = std::atoi(argv[5]);
    std::vector<int> ct = parse_ct(argv[6]);
    if (ct.size() != 100) { std::cerr << "Need 100 chars\n"; return 1; }
    // 25 orbits of 4 rotations for 10x10 grid: (r, c) for r in 0..4, c in 0..4
    // Rotation 0: (r, c), 1 (90 CW): (c, 9-r), 2 (180): (9-r, 9-c), 3 (270 CW): (9-c, r)
    int orb[25][4];
    for (int r = 0; r < 5; ++r) {
        for (int c = 0; c < 5; ++c) {
            int idx = r * 5 + c;
            orb[idx][0] = r * 10 + c;
            orb[idx][1] = c * 10 + (9 - r);
            orb[idx][2] = (9 - r) * 10 + (9 - c);
            orb[idx][3] = (9 - c) * 10 + r;
        }
    }

    auto eval_g = [&](const int* ch, int dir, int* out) -> double {
        // Build 4 sorted hole-index arrays (each 25 cells), read CT through holes at each rotation
        int o = 0;
        bool hole[100];
        for (int rot = 0; rot < 4; ++rot) {
            int rr = (dir == 0) ? rot : ((4 - rot) % 4);
            std::memset(hole, 0, sizeof(hole));
            for (int idx = 0; idx < 25; ++idx) {
                int p = orb[idx][(ch[idx] + rr) & 3];
                hole[p] = true;
            }
            for (int p = 0; p < 100; ++p) if (hole[p]) out[o++] = ct[p];
        }
        return score_seq(out, 100);
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::string best_pt;
    int best_dir = 0;
    std::array<int, 25> best_ch{};
    std::atomic<int> next_r{0};

    auto worker = [&](int tid) {
        std::mt19937 rng(991u + tid * 4441u);
        int ch[25], ach[25], bch[25], out[100];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            int dir = r % 2;
            for (int i = 0; i < 25; ++i) ach[i] = rng() & 3;
            double sc = eval_g(ach, dir, out);
            double cb = sc;
            std::copy(ach, ach + 25, bch);
            const double T0 = 0.25, T1 = 0.005;
            for (int it = 0; it < iters; ++it) {
                std::copy(ach, ach + 25, ch);
                int idx = rng() % 25;
                ch[idx] = (ch[idx] + 1 + (rng() % 3)) & 3;
                if ((rng() % 5) == 0) {
                    int idx2 = rng() % 25;
                    ch[idx2] = (ch[idx2] + 1 + (rng() % 3)) & 3;
                }
                double nsc = eval_g(ch, dir, out);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc;
                    std::copy(ch, ch + 25, ach);
                    if (sc > cb) { cb = sc; std::copy(ch, ch + 25, bch); }
                }
            }
            if (cb > best_sc) {
                std::lock_guard<std::mutex> lk(mtx);
                if (cb > best_sc) {
                    best_sc = cb; best_dir = dir;
                    std::copy(bch, bch + 25, best_ch.begin());
                    eval_g(bch, dir, out);
                    best_pt = to_str(out, 100);
                }
            }
        }
    };
    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    std::printf("grille10 dir=%s score=%.4f pt=%s\n", best_dir ? "CCW" : "CW", best_sc, best_pt.c_str());
    return 0;
}

// Subcommand 3: calib_dbl <qg> <mode:0=single,2=dbl> <k> <restarts> <iters> <threads> <pt1> [pt2 ...]
// Encrypts pt with random key, then attempts blind SA recovery; reports exact key match & score gap!
int cmd_calib(int argc, char** argv) {
    int mode = std::atoi(argv[3]);
    int k = std::atoi(argv[4]);
    int restarts = std::atoi(argv[5]);
    int iters = std::atoi(argv[6]);
    int nthreads = std::atoi(argv[7]);
    std::vector<Msg> pts, cts;
    std::mt19937 krng(20261219u + k * 131u + mode * 17u);
    std::vector<int> tkey(k);
    for (int i = 0; i < k; ++i) tkey[i] = i;
    std::shuffle(tkey.begin(), tkey.end(), krng);
    int mid[512], out[512];
    double true_sc_sum = 0.0; int true_w = 0;
    for (int i = 8; i < argc; ++i) {
        auto pt = parse_ct(argv[i]);
        pts.push_back({pt});
        true_sc_sum += score_seq(pt.data(), (int)pt.size()) * ((int)pt.size() - 3);
        true_w += (int)pt.size() - 3;
        int n1 = col_enc(pt.data(), (int)pt.size(), tkey.data(), k, mid);
        if (mode == 2) {
            int n2 = col_enc(mid, n1, tkey.data(), k, out);
            cts.push_back({std::vector<int>(out, out + n2)});
        } else {
            cts.push_back({std::vector<int>(mid, mid + n1)});
        }
    }
    double true_sc = true_sc_sum / true_w;

    auto eval = [&](const int* ord, int* m, int* o) -> double {
        double s = 0.0; int w = 0;
        for (const auto& c : cts) {
            int n;
            if (mode == 2) {
                int n1 = col_dec(c.ct.data(), (int)c.ct.size(), ord, k, m);
                n = col_dec(m, n1, ord, k, o);
            } else {
                n = col_dec(c.ct.data(), (int)c.ct.size(), ord, k, o);
            }
            s += score_seq(o, n) * (n - 3);
            w += (n - 3);
        }
        return s / w;
    };

    std::mutex mtx;
    double best_sc = -1e9;
    std::vector<int> best_ord(k);
    std::atomic<int> next_r{0};
    auto worker = [&](int tid) {
        std::mt19937 rng(42u + tid * 9973u + k * 71u);
        int ord[36], acc[36], br[36], m[512], o[512];
        double lbest = -1e9; int lord[36];
        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            for (int i = 0; i < k; ++i) acc[i] = i;
            std::shuffle(acc, acc + k, rng);
            double sc = eval(acc, m, o);
            double cb = sc; std::copy(acc, acc + k, br);
            const double T0 = 0.30, T1 = 0.005;
            for (int it = 0; it < iters; ++it) {
                std::copy(acc, acc + k, ord);
                int mv = rng() % 12;
                int a = rng() % k, b = rng() % k;
                if (a == b) b = (a + 1) % k;
                if (mv < 5) std::swap(ord[a], ord[b]);
                else if (mv < 8) {
                    int tmp = ord[a];
                    if (a < b) { for (int i = a; i < b; ++i) ord[i] = ord[i+1]; ord[b] = tmp; }
                    else { for (int i = a; i > b; --i) ord[i] = ord[i-1]; ord[b] = tmp; }
                } else if (mv < 10) {
                    std::reverse(ord + std::min(a,b), ord + std::max(a,b) + 1);
                } else if (mv == 10) {
                    int len = 1 + (rng() % std::max(1, k/3));
                    int p1 = rng() % (k - len + 1), p2 = rng() % (k - len + 1);
                    for (int i = 0; i < len; ++i) std::swap(ord[p1+i], ord[p2+i]);
                } else {
                    int sh = 1 + (rng() % (k - 1)), tmp[36];
                    for (int i = 0; i < k; ++i) tmp[i] = ord[(i + sh) % k];
                    std::copy(tmp, tmp + k, ord);
                }
                double nsc = eval(ord, m, o);
                double temp = T0 * std::pow(T1 / T0, (double)it / iters);
                double diff = nsc - sc;
                if (diff >= 0.0 || (double)rng() / rng.max() < std::exp(diff / temp)) {
                    sc = nsc; std::copy(ord, ord + k, acc);
                    if (sc > cb) { cb = sc; std::copy(ord, ord + k, br); }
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
    bool exact = (best_ord == tkey);
    std::printf("CALIB mode=%d k=%d true=%.4f found=%.4f exact=%s dt=%.2fs\n",
                mode, k, true_sc, best_sc, exact ? "YES" : "NO", dt);
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 4) { std::cerr << "Usage: extra_attacks <cmd> <qg.bin> ...\n"; return 1; }
    std::ifstream fq(argv[2], std::ios::binary);
    if (!fq) { std::cerr << "Cannot open " << argv[2] << "\n"; return 1; }
    fq.read(reinterpret_cast<char*>(QG), sizeof(QG));
    std::string cmd = argv[1];
    if (cmd == "dbl2") return cmd_dbl2(argc, argv);
    if (cmd == "grille10") return cmd_grille10(argc, argv);
    if (cmd == "calib") return cmd_calib(argc, argv);
    std::cerr << "Unknown cmd\n";
    return 1;
}
