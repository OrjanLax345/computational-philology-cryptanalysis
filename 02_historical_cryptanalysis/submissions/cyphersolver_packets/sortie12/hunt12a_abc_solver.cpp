// hunt12a_abc_solver.cpp — 24-core 25-letter ABC field cipher solver (col_dec then shift-(0,1,2) undo)
// Supports single-pass or 2-pass Ubchi + ABC, joint multi-message offset optimization, exh & SA.
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <mutex>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <vector>

static constexpr int QSIZE = 26 * 26 * 26 * 26;
static float qg_nosp[QSIZE];
static float qg_xsp[QSIZE];
static const int8_t AL25_TO_AL26[25] = {
    0,1,2,3,4,5,6,7,8, 10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25 // skip J(9)
};
static int8_t AL26_TO_AL25[26];

static bool load_quad(const char* path, float* out) {
    std::ifstream f(path, std::ios::binary);
    if (!f) return false;
    f.read(reinterpret_cast<char*>(out), QSIZE * sizeof(float));
    return f.gcount() == QSIZE * sizeof(float);
}

struct Msg {
    int n;
    std::vector<int8_t> ct; // 0..24 in AL25, or -1
    int nulls;
};

static Msg parse_msg(const std::string& s, int nulls) {
    Msg m; m.nulls = nulls;
    for (char c : s) {
        if (c >= 'A' && c <= 'Z') {
            int8_t v = AL26_TO_AL25[c - 'A'];
            m.ct.push_back(v);
        } else if (c >= 'a' && c <= 'z') {
            int8_t v = AL26_TO_AL25[c - 'a'];
            m.ct.push_back(v);
        } else if (c == '?') m.ct.push_back(-1);
    }
    m.n = (int)m.ct.size();
    return m;
}

static inline void col_dec(const int8_t* ct, int n, const int* ord, int w, int8_t* out) {
    int rows = n / w, rem = n % w, pos = 0;
    for (int oi = 0; oi < w; ++oi) {
        int c = ord[oi];
        int cl = rows + (c < rem ? 1 : 0);
        int idx = c;
        for (int r = 0; r < cl; ++r) {
            out[idx] = ct[pos++];
            idx += w;
        }
    }
}

static inline float score_abc_best_off(const int8_t* raw, int n, int lm_mode, int& best_off, int& cnt_out) {
    // Try offsets 0, 1, 2 for shift -(i+off)%3 mod 25
    float bsc = -1e9f;
    int boff = 0, bcnt = 0;
    int8_t dec[512];
    const float* Q = (lm_mode == 1) ? qg_xsp : qg_nosp;
    for (int off = 0; off < 3; ++off) {
        for (int i = 0; i < n; ++i) {
            if (raw[i] < 0) dec[i] = -1;
            else {
                int sh = (i + off) % 3;
                int v = raw[i] - sh;
                if (v < 0) v += 25;
                dec[i] = AL25_TO_AL26[v];
            }
        }
        float sum = 0.0f; int cnt = 0;
        for (int i = 0; i <= n - 4; ++i) {
            int a = dec[i], b = dec[i+1], c = dec[i+2], d = dec[i+3];
            if ((a|b|c|d) < 0) continue;
            int idx = ((a*26 + b)*26 + c)*26 + d;
            sum += (lm_mode == 2) ? 0.5f*(qg_nosp[idx] + qg_xsp[idx]) : Q[idx];
            ++cnt;
        }
        if (sum > bsc) { bsc = sum; boff = off; bcnt = cnt; }
    }
    best_off = boff; cnt_out = bcnt;
    return bsc;
}

static inline float eval_order(const std::vector<Msg>& msgs, const int* ord, int w, int passes, int lm_mode,
                               int8_t* t1, int8_t* t2) {
    float tot_s = 0.0f; int tot_c = 0;
    for (const auto& m : msgs) {
        int boff = 0, c = 0;
        if (passes == 1) {
            col_dec(m.ct.data(), m.n, ord, w, t1);
            tot_s += score_abc_best_off(t1, m.n, lm_mode, boff, c);
        } else {
            col_dec(m.ct.data(), m.n, ord, w, t1);
            int n2 = m.n - m.nulls;
            if (n2 <= 4) continue;
            col_dec(t1, n2, ord, w, t2);
            tot_s += score_abc_best_off(t2, n2, lm_mode, boff, c);
        }
        tot_c += c;
    }
    return tot_c > 0 ? tot_s / tot_c : -10.0f;
}

static std::string decode_str(const Msg& m, const int* ord, int w, int passes, int lm_mode, int& off_out) {
    std::vector<int8_t> t1(m.n), t2(m.n);
    col_dec(m.ct.data(), m.n, ord, w, t1.data());
    const int8_t* res = t1.data(); int rn = m.n;
    if (passes == 2) { rn = m.n - m.nulls; col_dec(t1.data(), rn, ord, w, t2.data()); res = t2.data(); }
    int boff = 0, c = 0;
    score_abc_best_off(res, rn, lm_mode, boff, c);
    off_out = boff;
    std::string out; out.reserve(rn);
    for (int i = 0; i < rn; ++i) {
        if (res[i] < 0) out.push_back('?');
        else {
            int v = res[i] - ((i + boff) % 3);
            if (v < 0) v += 25;
            out.push_back((char)('A' + AL25_TO_AL26[v]));
        }
    }
    return out;
}

int main(int argc, char** argv) {
    for (int i = 0; i < 26; ++i) AL26_TO_AL25[i] = -1;
    for (int i = 0; i < 25; ++i) AL26_TO_AL25[AL25_TO_AL26[i]] = (int8_t)i;

    if (argc < 11) {
        std::fprintf(stderr, "Usage: %s <nosp.bin> <xsp.bin> <exh|sa> <passes:1|2> <w> <nulls> <lm:0|1|2> <restarts> <iters> <ct1> [ct2...]\n", argv[0]);
        return 1;
    }
    if (!load_quad(argv[1], qg_nosp) || !load_quad(argv[2], qg_xsp)) { std::fprintf(stderr, "quad load fail\n"); return 1; }
    std::string mode = argv[3];
    int passes = std::atoi(argv[4]);
    int w = std::atoi(argv[5]);
    int nulls = std::atoi(argv[6]);
    int lm_mode = std::atoi(argv[7]);
    int restarts = std::atoi(argv[8]);
    int iters = std::atoi(argv[9]);
    std::vector<Msg> msgs; int max_n = 0;
    for (int i = 10; i < argc; ++i) { msgs.push_back(parse_msg(argv[i], nulls)); max_n = std::max(max_n, msgs.back().n); }

    int nthreads = std::min(24, std::max(1, (int)std::thread::hardware_concurrency()));
    struct Hit { float sc; std::vector<int> ord; };
    std::vector<Hit> top;
    std::mutex mtx;
    auto push_hit = [&](float sc, const int* ord) {
        std::lock_guard<std::mutex> lk(mtx);
        for (const auto& h : top) if (std::equal(h.ord.begin(), h.ord.end(), ord)) return;
        top.push_back({sc, std::vector<int>(ord, ord + w)});
        std::sort(top.begin(), top.end(), [](const Hit& a, const Hit& b){ return a.sc > b.sc; });
        if (top.size() > 5) top.resize(5);
    };

    if (mode == "exh") {
        std::vector<std::pair<int,int>> tasks;
        for (int a = 0; a < w; ++a) for (int b = 0; b < w; ++b) if (a != b) tasks.push_back({a, b});
        std::atomic<size_t> nt{0};
        std::vector<std::thread> ths;
        for (int tid = 0; tid < nthreads; ++tid) {
            ths.emplace_back([&]() {
                std::vector<int8_t> t1(max_n+8), t2(max_n+8);
                std::vector<int> ord(w), rest;
                float lb = -1e9f; std::vector<int> lo(w);
                while (true) {
                    size_t ti = nt.fetch_add(1);
                    if (ti >= tasks.size()) break;
                    auto [a, b] = tasks[ti];
                    ord[0] = a; ord[1] = b; rest.clear();
                    for (int x = 0; x < w; ++x) if (x != a && x != b) rest.push_back(x);
                    do {
                        for (int j = 0; j < w - 2; ++j) ord[2+j] = rest[j];
                        float sc = eval_order(msgs, ord.data(), w, passes, lm_mode, t1.data(), t2.data());
                        if (sc > lb) { lb = sc; lo = ord; }
                    } while (std::next_permutation(rest.begin(), rest.end()));
                }
                if (lb > -1e8f) push_hit(lb, lo.data());
            });
        }
        for (auto& t : ths) t.join();
    } else {
        std::atomic<int> nr{0};
        std::vector<std::thread> ths;
        for (int tid = 0; tid < nthreads; ++tid) {
            ths.emplace_back([&, tid]() {
                std::mt19937 rng(0x517cc1b7u ^ (uint32_t)(tid * 2246822519u) ^ (uint32_t)(w * 997 + nulls * 19 + passes * 37));
                std::vector<int8_t> t1(max_n+8), t2(max_n+8);
                std::vector<int> cur(w), cand(w), best_r(w);
                std::uniform_real_distribution<float> U(0.0f, 1.0f);
                while (true) {
                    int r = nr.fetch_add(1);
                    if (r >= restarts) break;
                    std::iota(cur.begin(), cur.end(), 0);
                    std::shuffle(cur.begin(), cur.end(), rng);
                    float cur_sc = eval_order(msgs, cur.data(), w, passes, lm_mode, t1.data(), t2.data());
                    float best_sc = cur_sc; best_r = cur;
                    const float t0 = 0.25f, t1t = 0.004f;
                    const float ratio = std::pow(t1t / t0, 1.0f / std::max(1, iters));
                    float temp = t0;
                    for (int it = 0; it < iters; ++it) {
                        cand = cur;
                        int mv = rng() % 10;
                        if (mv < 5) { std::swap(cand[rng()%w], cand[rng()%w]); }
                        else if (mv < 7) {
                            int i = rng()%w, j = rng()%w;
                            if (i != j) { int v = cand[i]; if (i<j) for(int k=i;k<j;++k) cand[k]=cand[k+1]; else for(int k=i;k>j;--k) cand[k]=cand[k-1]; cand[j]=v; }
                        } else if (mv < 9) {
                            int bl = 2 + (rng() % std::min(3, std::max(1, w-2)));
                            int i = rng()%(w-bl+1), j = rng()%(w-bl+1);
                            if (i != j) { std::vector<int> b(cand.begin()+i, cand.begin()+i+bl); cand.erase(cand.begin()+i, cand.begin()+i+bl); cand.insert(cand.begin()+j, b.begin(), b.end()); }
                        } else {
                            int sh = 1 + (rng() % std::max(1, w-1));
                            std::rotate(cand.begin(), cand.begin()+sh, cand.end());
                        }
                        float cs = eval_order(msgs, cand.data(), w, passes, lm_mode, t1.data(), t2.data());
                        if (cs >= cur_sc || U(rng) < std::exp((cs - cur_sc) / temp)) {
                            cur = cand; cur_sc = cs;
                            if (cs > best_sc) { best_sc = cs; best_r = cand; }
                        }
                        temp *= ratio;
                    }
                    cur = best_r; cur_sc = best_sc; bool imp = true;
                    while (imp) {
                        imp = false;
                        for (int i = 0; i < w; ++i) for (int j = i+1; j < w; ++j) {
                            std::swap(cur[i], cur[j]);
                            float cs = eval_order(msgs, cur.data(), w, passes, lm_mode, t1.data(), t2.data());
                            if (cs > cur_sc + 1e-6f) { cur_sc = cs; imp = true; }
                            else std::swap(cur[i], cur[j]);
                        }
                    }
                    push_hit(cur_sc, cur.data());
                }
            });
        }
        for (auto& t : ths) t.join();
    }

    for (int i = 0; i < std::min((int)top.size(), 3); ++i) {
        std::vector<int> rk(w);
        for (int j = 0; j < w; ++j) rk[top[i].ord[j]] = j + 1;
        std::printf("TOP%d w=%d p=%d nl=%d lm=%d sc=%.4f ranks=[", i+1, w, passes, nulls, lm_mode, top[i].sc);
        for (int j = 0; j < w; ++j) std::printf("%s%d", j?",":"", rk[j]);
        std::printf("]");
        for (size_t mi = 0; mi < msgs.size(); ++mi) {
            int off = 0;
            std::string pt = decode_str(msgs[mi], top[i].ord.data(), w, passes, lm_mode, off);
            std::printf(" | M%zu(off=%d)=%s", mi, off, pt.c_str());
        }
        std::printf("\n");
    }
    return 0;
}
