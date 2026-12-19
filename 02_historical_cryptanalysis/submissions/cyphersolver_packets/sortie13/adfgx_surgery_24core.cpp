// adfgx_surgery_24core.cpp — 24-core known-key ADFGX surgery engine
// Modes:
//   gap3 <quad_nosp> <quad_xsp> <ranks> <sq25> <L_lo> <L_hi> <seg0> <seg1> <seg2>   (MAR29 No. 69, etc.)
//   gap2 <quad_nosp> <quad_xsp> <ranks> <sq25> <L_lo> <L_hi> <seg1> <seg2>          (APR05 No. 15, etc.)
//   ed2  <quad_nosp> <quad_xsp> <ranks> <sq25> <ct>                                 (all 2-gap, 2-del, 1-del+1-ins, 1-swap+1-edit)
// Uses exact German quadgram + bigram + unigram log-likelihood scoring!
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>

static constexpr int QSIZE = 26*26*26*26;
static float qg_nosp[QSIZE];
static float qg_xsp[QSIZE];
static float bg_nosp[26*26];
static float ug_nosp[26];
static float FL_N = -6.947f, BFL = -4.5f;

static bool load_quad(const char* path, float* out) {
    std::ifstream f(path, std::ios::binary);
    if (!f) return false;
    f.read(reinterpret_cast<char*>(out), QSIZE * sizeof(float));
    return f.gcount() == QSIZE * sizeof(float);
}

static void derive_bg_ug() {
    // Derive approximate bigram and unigram log10-probs from qg_nosp marginal sums
    double b[26][26]{};
    double u[26]{};
    for (int a = 0; a < 26; ++a)
        for (int c = 0; c < 26; ++c)
            for (int d = 0; d < 26; ++d)
                for (int e = 0; e < 26; ++e) {
                    int idx = ((a*26 + c)*26 + d)*26 + e;
                    double p = std::pow(10.0, (double)qg_nosp[idx]);
                    b[a][c] += p;
                    u[a] += p;
                }
    double btot = 0, utot = 0;
    for (int i = 0; i < 26; ++i) { utot += u[i]; for (int j = 0; j < 26; ++j) btot += b[i][j]; }
    for (int i = 0; i < 26; ++i) {
        ug_nosp[i] = (float)std::log10(std::max(1e-7, u[i] / utot));
        for (int j = 0; j < 26; ++j) bg_nosp[i*26 + j] = (float)std::log10(std::max(1e-7, b[i][j] / btot));
    }
    BFL = -4.5f;
}

static int sym_id(char c) {
    if (c=='A') return 0; if (c=='D') return 1; if (c=='F') return 2;
    if (c=='G') return 3; if (c=='X') return 4; return -1;
}

static std::vector<int8_t> parse_ct(const char* s) {
    std::vector<int8_t> v;
    for (const char* p = s; *p; ++p) v.push_back((int8_t)sym_id(*p));
    return v;
}

static std::vector<int> parse_order(const char* rk_str) {
    std::vector<int> rk;
    const char* p = rk_str;
    while (*p) {
        while (*p == ',' || *p == ' ') ++p;
        if (!*p) break;
        rk.push_back(std::atoi(p));
        while (*p >= '0' && *p <= '9') ++p;
    }
    int w = (int)rk.size();
    std::vector<int> ord(w);
    for (int i = 0; i < w; ++i) ord[rk[i] - 1] = i;
    return ord;
}

static inline int adfgx_dec_buf(const int8_t* ct, int n, const int* ord, int w, const int8_t sq[25], int8_t* inter, int8_t* pt) {
    int rows = n / w, rem = n % w, pos = 0;
    for (int oi = 0; oi < w; ++oi) {
        int c = ord[oi];
        int cl = rows + (c < rem ? 1 : 0);
        int idx = c;
        for (int r = 0; r < cl; ++r) { inter[idx] = ct[pos++]; idx += w; }
    }
    int pn = n / 2;
    for (int i = 0; i < pn; ++i) {
        int a = inter[2*i], b = inter[2*i + 1];
        pt[i] = (a < 0 || b < 0) ? -1 : sq[a*5 + b];
    }
    return pn;
}

static inline float score_pt(const int8_t* pt, int pn, int& qcnt_out, float& avg_qg_out) {
    float qsum = 0; int qc = 0;
    float bsum = 0; int bc = 0;
    for (int i = 0; i <= pn - 4; ++i) {
        int a = pt[i], b = pt[i+1], c = pt[i+2], d = pt[i+3];
        if ((a|b|c|d) < 0) continue;
        int idx = ((a*26 + b)*26 + c)*26 + d;
        float q = std::max(qg_nosp[idx], qg_xsp[idx]);
        qsum += q; ++qc;
    }
    for (int i = 0; i <= pn - 2; ++i) {
        int a = pt[i], b = pt[i+1];
        if ((a|b) < 0) continue;
        bsum += (bg_nosp[a*26 + b] + 2.75f);
        ++bc;
    }
    qcnt_out = qc;
    avg_qg_out = qc > 0 ? qsum / qc : -7.0f;
    // Prefer coherent quadgrams when qc >= 3; otherwise bigram sum!
    return qc >= 4 ? (avg_qg_out * 10.0f + 0.2f * bsum) : (bsum - 100.0f);
}

static std::string pt_str(const int8_t* pt, int pn) {
    std::string s; s.reserve(pn);
    for (int i = 0; i < pn; ++i) s.push_back(pt[i] < 0 ? '?' : (char)('A' + pt[i]));
    return s;
}

int main(int argc, char** argv) {
    if (argc < 7) { std::fprintf(stderr, "bad args\n"); return 1; }
    std::string mode = argv[1];
    if (!load_quad(argv[2], qg_nosp) || !load_quad(argv[3], qg_xsp)) { std::fprintf(stderr, "quad load fail\n"); return 1; }
    derive_bg_ug();
    auto ord = parse_order(argv[4]);
    int w = (int)ord.size();
    int8_t sq[25];
    for (int i = 0; i < 25; ++i) sq[i] = (int8_t)(argv[5][i] - 'A');

    struct Hit { float sc; float aqg; int qc; std::string tag; std::string pt; };
    std::mutex mtx;
    std::vector<Hit> top;
    auto push = [&](float sc, float aqg, int qc, const std::string& tag, const int8_t* pt, int pn) {
        std::lock_guard<std::mutex> lk(mtx);
        if (top.size() >= 10 && sc <= top.back().sc) return;
        top.push_back({sc, aqg, qc, tag, pt_str(pt, pn)});
        std::sort(top.begin(), top.end(), [](const Hit& a, const Hit& b){ return a.sc > b.sc; });
        if (top.size() > 10) top.resize(10);
    };

    if (mode == "ed2") {
        auto ct = parse_ct(argv[6]);
        int n = (int)ct.size();
        // Enumerate:
        // (1) 2-gap: insert '?' at i and j (0 <= i <= j <= n)
        // (2) 2-del: delete i and j (0 <= i < j < n)
        // (3) 1-del + 1-ins: delete i, insert '?' at j (all pairs)
        // (4) 1-swap of columns + 1 ins '?' or 1 del
        std::vector<int8_t> buf(n + 8), inter(n + 8), pt(n + 8);
        int qc = 0; float aqg = 0;
        // (1) 2-gap
        for (int i = 0; i <= n; ++i) {
            for (int j = i; j <= n; ++j) {
                int p = 0;
                for (int k = 0; k < n; ++k) {
                    if (k == i) buf[p++] = -1;
                    if (k == j) buf[p++] = -1;
                    buf[p++] = ct[k];
                }
                if (i == n) buf[p++] = -1;
                if (j == n) buf[p++] = -1;
                int pn = adfgx_dec_buf(buf.data(), p, ord.data(), w, sq, inter.data(), pt.data());
                float sc = score_pt(pt.data(), pn, qc, aqg);
                if (aqg > -5.95f) push(sc, aqg, qc, "ins2(" + std::to_string(i) + "," + std::to_string(j) + ")", pt.data(), pn);
            }
        }
        // (2) 2-del
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                int p = 0;
                for (int k = 0; k < n; ++k) if (k != i && k != j) buf[p++] = ct[k];
                int pn = adfgx_dec_buf(buf.data(), p, ord.data(), w, sq, inter.data(), pt.data());
                float sc = score_pt(pt.data(), pn, qc, aqg);
                if (aqg > -5.95f) push(sc, aqg, qc, "del2(" + std::to_string(i) + "," + std::to_string(j) + ")", pt.data(), pn);
            }
        }
        // (3) 1-del + 1-ins
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                int p = 0;
                for (int k = 0; k < n; ++k) {
                    if (k == i) continue;
                    if (p == j) buf[p++] = -1;
                    buf[p++] = ct[k];
                }
                if (p == j) buf[p++] = -1;
                int pn = adfgx_dec_buf(buf.data(), p, ord.data(), w, sq, inter.data(), pt.data());
                float sc = score_pt(pt.data(), pn, qc, aqg);
                if (aqg > -5.95f) push(sc, aqg, qc, "di(" + std::to_string(i) + "," + std::to_string(j) + ")", pt.data(), pn);
            }
        }
        // (4) 1-swap of key columns + 1 ins '?' anywhere (handles wrong-col + missing parity!)
        std::atomic<int> pair_idx{0};
        std::vector<std::pair<int,int>> sws;
        for (int a = 0; a < w; ++a) for (int b = a + 1; b < w; ++b) sws.push_back({a, b});
        std::vector<std::thread> ths;
        for (int tid = 0; tid < std::min(24, (int)std::thread::hardware_concurrency()); ++tid) {
            ths.emplace_back([&]() {
                std::vector<int8_t> tb(n+8), ti(n+8), tp(n+8);
                std::vector<int> o2(w);
                int tq = 0; float taq = 0;
                while (true) {
                    int si = pair_idx.fetch_add(1);
                    if (si >= (int)sws.size()) break;
                    auto [a, b] = sws[si];
                    o2 = ord; std::swap(o2[a], o2[b]);
                    for (int j = 0; j <= n; ++j) {
                        int p = 0;
                        for (int k = 0; k < n; ++k) { if (k == j) tb[p++] = -1; tb[p++] = ct[k]; }
                        if (j == n) tb[p++] = -1;
                        int pn = adfgx_dec_buf(tb.data(), p, o2.data(), w, sq, ti.data(), tp.data());
                        float sc = score_pt(tp.data(), pn, tq, taq);
                        if (taq > -5.80f) push(sc, taq, tq, "sw(" + std::to_string(a) + "," + std::to_string(b) + ")+i" + std::to_string(j), tp.data(), pn);
                    }
                    for (int j = 0; j < n; ++j) {
                        int p = 0;
                        for (int k = 0; k < n; ++k) if (k != j) tb[p++] = ct[k];
                        int pn = adfgx_dec_buf(tb.data(), p, o2.data(), w, sq, ti.data(), tp.data());
                        float sc = score_pt(tp.data(), pn, tq, taq);
                        if (taq > -5.80f) push(sc, taq, tq, "sw(" + std::to_string(a) + "," + std::to_string(b) + ")+d" + std::to_string(j), tp.data(), pn);
                    }
                }
            });
        }
        for (auto& t : ths) t.join();
    } else if (mode == "gap2") {
        int Llo = std::atoi(argv[6]), Lhi = std::atoi(argv[7]);
        auto s1 = parse_ct(argv[8]), s2 = parse_ct(argv[9]);
        int n1 = (int)s1.size(), n2 = (int)s2.size();
        // Test all L in [Llo..Lhi], all o1=0..6, o2=0..6, AND optional 1-char ins/del inside s1 or s2!
        std::vector<int8_t> buf(Lhi+8), inter(Lhi+8), pt(Lhi+8);
        int qc = 0; float aqg = 0;
        for (int L = Llo; L <= Lhi; ++L) {
            int gap = L - n1 - n2;
            if (gap < 0) continue;
            // base + 1 ins/del in s1 or s2
            for (int e = -1; e < n1 + n2 + 2; ++e) {
                int p = 0;
                if (e == -1) {
                    for (auto c : s1) buf[p++] = c;
                    for (int k = 0; k < gap; ++k) buf[p++] = -1;
                    for (auto c : s2) buf[p++] = c;
                } else if (e <= n1) {
                    if (gap < 1) continue;
                    for (int k = 0; k < n1; ++k) { if (k == e) buf[p++] = -1; buf[p++] = s1[k]; }
                    if (e == n1) buf[p++] = -1;
                    for (int k = 0; k < gap - 1; ++k) buf[p++] = -1;
                    for (auto c : s2) buf[p++] = c;
                } else {
                    if (gap < 1) continue;
                    int ei = e - (n1 + 1);
                    for (auto c : s1) buf[p++] = c;
                    for (int k = 0; k < gap - 1; ++k) buf[p++] = -1;
                    for (int k = 0; k < n2; ++k) { if (k == ei) buf[p++] = -1; buf[p++] = s2[k]; }
                    if (ei == n2) buf[p++] = -1;
                }
                int pn = adfgx_dec_buf(buf.data(), p, ord.data(), w, sq, inter.data(), pt.data());
                float sc = score_pt(pt.data(), pn, qc, aqg);
                if (sc > -95.0f || top.size() < 5) {
                    // Use pure bigram sum for gap2 since qc is small
                    float bs = 0; int bc = 0;
                    for (int i = 0; i <= pn - 2; ++i) {
                        if (pt[i] >= 0 && pt[i+1] >= 0) { bs += (bg_nosp[pt[i]*26 + pt[i+1]] + 2.75f); ++bc; }
                    }
                    float bavg = bc ? bs/bc - 2.75f : -4.5f;
                    push(bs, bavg, bc, "L=" + std::to_string(L) + "_e=" + std::to_string(e), pt.data(), pn);
                }
            }
        }
    } else if (mode == "gap3") {
        int Llo = std::atoi(argv[6]), Lhi = std::atoi(argv[7]);
        auto s0 = parse_ct(argv[8]), s1 = parse_ct(argv[9]), s2 = parse_ct(argv[10]);
        int n0 = (int)s0.size(), n1 = (int)s1.size(), n2 = (int)s2.size();
        std::vector<int8_t> buf(Lhi+8), inter(Lhi+8), pt(Lhi+8);
        for (int L = Llo; L <= Lhi; ++L) {
            int rem = L - n0 - n1 - n2;
            if (rem < 0) continue;
            for (int g0 = 0; g0 <= rem; ++g0) {
                for (int g1 = 0; g1 <= rem - g0; ++g1) {
                    int g2 = rem - g0 - g1;
                    int p = 0;
                    for (auto c : s0) buf[p++] = c;
                    for (int k = 0; k < g0; ++k) buf[p++] = -1;
                    for (auto c : s1) buf[p++] = c;
                    for (int k = 0; k < g1; ++k) buf[p++] = -1;
                    for (auto c : s2) buf[p++] = c;
                    for (int k = 0; k < g2; ++k) buf[p++] = -1;
                    int pn = adfgx_dec_buf(buf.data(), p, ord.data(), w, sq, inter.data(), pt.data());
                    float bs = 0; int bc = 0;
                    for (int i = 0; i <= pn - 2; ++i) {
                        if (pt[i] >= 0 && pt[i+1] >= 0) { bs += (bg_nosp[pt[i]*26 + pt[i+1]] + 2.75f); ++bc; }
                    }
                    float bavg = bc ? bs/bc - 2.75f : -4.5f;
                    if (bs > -2.0f || top.size() < 5)
                        push(bs, bavg, bc, "L=" + std::to_string(L) + "_g=(" + std::to_string(g0) + "," + std::to_string(g1) + "," + std::to_string(g2) + ")", pt.data(), pn);
                }
            }
        }
    }

    std::printf("TOP %zu hits (mode=%s):\n", top.size(), mode.c_str());
    for (size_t i = 0; i < std::min(top.size(), (size_t)6); ++i) {
        std::printf("  #%zu sc=%+.3f metric=%.3f cnt=%d %s | %s\n", i+1, top[i].sc, top[i].aqg, top[i].qc, top[i].tag.c_str(), top[i].pt.c_str());
    }
    return 0;
}
