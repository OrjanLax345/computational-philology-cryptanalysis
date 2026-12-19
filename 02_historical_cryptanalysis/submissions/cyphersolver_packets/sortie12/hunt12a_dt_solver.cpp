// hunt12a_dt_solver.cpp — 24-core pure-transposition (single + same-key Ubchi) solver
// Supports BOTH de_nosp_quad.bin and de_xsp_quad.bin (plus blend), joint multi-message scoring,
// exhaustive enumeration (w <= 10 for single or Ubchi), and multi-start SA with swap + block-shift + insert moves.
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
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

struct Msg {
    int n;
    std::vector<int8_t> ct; // 0..25 or -1 for '?'
    int nulls;
};

static bool load_quad(const char* path, float* out) {
    std::ifstream f(path, std::ios::binary);
    if (!f) return false;
    f.read(reinterpret_cast<char*>(out), QSIZE * sizeof(float));
    return f.gcount() == QSIZE * sizeof(float);
}

static Msg parse_msg(const std::string& s, int nulls) {
    Msg m; m.nulls = nulls;
    for (char c : s) {
        if (c >= 'A' && c <= 'Z') m.ct.push_back(static_cast<int8_t>(c - 'A'));
        else if (c >= 'a' && c <= 'z') m.ct.push_back(static_cast<int8_t>(c - 'a'));
        else if (c == '?') m.ct.push_back(-1);
    }
    m.n = static_cast<int>(m.ct.size());
    return m;
}

static inline void col_dec(const int8_t* ct, int n, const int* ord, int w, int8_t* out) {
    int rows = n / w;
    int rem = n % w;
    int pos = 0;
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

static inline void col_dec_rev_fill(const int8_t* ct, int n, const int* ord, int w, int8_t* out) {
    // Write bottom-to-top columns? No, standard is fill rows L-R, read cols by key.
    col_dec(ct, n, ord, w, out);
}

static inline float score_buf(const int8_t* buf, int n, int lm_mode, int& cnt_out) {
    float sum = 0.0f;
    int cnt = 0;
    const float* Q1 = (lm_mode == 0) ? qg_nosp : (lm_mode == 1 ? qg_xsp : qg_nosp);
    for (int i = 0; i <= n - 4; ++i) {
        int a = buf[i], b = buf[i+1], c = buf[i+2], d = buf[i+3];
        if ((a | b | c | d) < 0) continue;
        int idx = ((a * 26 + b) * 26 + c) * 26 + d;
        if (lm_mode == 2) sum += 0.5f * (qg_nosp[idx] + qg_xsp[idx]);
        else sum += Q1[idx];
        ++cnt;
    }
    cnt_out = cnt;
    return sum;
}

static inline float eval_order(const std::vector<Msg>& msgs, const int* ord, int w, int passes, int lm_mode,
                               int8_t* tmp1, int8_t* tmp2) {
    float tot_s = 0.0f;
    int tot_c = 0;
    for (const auto& m : msgs) {
        int c = 0;
        if (passes == 1) {
            col_dec(m.ct.data(), m.n, ord, w, tmp1);
            tot_s += score_buf(tmp1, m.n, lm_mode, c);
        } else {
            col_dec(m.ct.data(), m.n, ord, w, tmp1);
            int n2 = m.n - m.nulls;
            if (n2 <= 4) continue;
            col_dec(tmp1, n2, ord, w, tmp2);
            tot_s += score_buf(tmp2, n2, lm_mode, c);
        }
        tot_c += c;
    }
    return tot_c > 0 ? tot_s / tot_c : -10.0f;
}

static std::string decode_str(const Msg& m, const int* ord, int w, int passes) {
    std::vector<int8_t> t1(m.n), t2(m.n);
    col_dec(m.ct.data(), m.n, ord, w, t1.data());
    const int8_t* res = t1.data();
    int rn = m.n;
    if (passes == 2) {
        rn = m.n - m.nulls;
        col_dec(t1.data(), rn, ord, w, t2.data());
        res = t2.data();
    }
    std::string out; out.reserve(rn);
    for (int i = 0; i < rn; ++i) out.push_back(res[i] < 0 ? '?' : static_cast<char>('A' + res[i]));
    return out;
}

static std::vector<int> order_to_ranks(const int* ord, int w) {
    std::vector<int> rk(w);
    for (int i = 0; i < w; ++i) rk[ord[i]] = i + 1;
    return rk;
}

int main(int argc, char** argv) {
    if (argc < 8) {
        std::fprintf(stderr,
            "Usage: %s <nosp.bin> <xsp.bin> <mode:exh|sa> <passes:1|2> <w> <nulls> <lm:0=nosp|1=xsp|2=blend> <restarts_or_threads> <iters> <ct1> [ct2 ...]\n",
            argv[0]);
        return 1;
    }
    if (!load_quad(argv[1], qg_nosp)) { std::fprintf(stderr, "fail load %s\n", argv[1]); return 1; }
    if (!load_quad(argv[2], qg_xsp))  { std::fprintf(stderr, "fail load %s\n", argv[2]); return 1; }

    std::string mode = argv[3];
    int passes = std::atoi(argv[4]);
    int w = std::atoi(argv[5]);
    int nulls = std::atoi(argv[6]);
    int lm_mode = std::atoi(argv[7]);
    int restarts = std::atoi(argv[8]);
    int iters = std::atoi(argv[9]);
    std::vector<Msg> msgs;
    int max_n = 0;
    for (int i = 10; i < argc; ++i) {
        msgs.push_back(parse_msg(argv[i], nulls));
        max_n = std::max(max_n, msgs.back().n);
    }

    int nthreads = std::min(24, (int)std::thread::hardware_concurrency());
    if (nthreads < 1) nthreads = 1;

    std::mutex mtx;
    struct Hit { float sc; std::vector<int> ord; };
    std::vector<Hit> top;
    auto push_hit = [&](float sc, const int* ord) {
        std::lock_guard<std::mutex> lk(mtx);
        // deduplicate identical order
        for (const auto& h : top) {
            if (std::equal(h.ord.begin(), h.ord.end(), ord)) return;
        }
        top.push_back({sc, std::vector<int>(ord, ord + w)});
        std::sort(top.begin(), top.end(), [](const Hit& a, const Hit& b){ return a.sc > b.sc; });
        if (top.size() > 5) top.resize(5);
    };

    if (mode == "exh") {
        // Exhaustive over all w! permutations by partitioning first element + second element
        std::vector<std::pair<int,int>> tasks;
        for (int a = 0; a < w; ++a)
            for (int b = 0; b < w; ++b)
                if (a != b) tasks.push_back({a, b});
        std::atomic<size_t> next_t{0};
        std::vector<std::thread> ths;
        for (int tid = 0; tid < nthreads; ++tid) {
            ths.emplace_back([&, tid]() {
                std::vector<int8_t> t1(max_n + 8), t2(max_n + 8);
                std::vector<int> ord(w), rest;
                float lbest = -1e9f;
                std::vector<int> lbest_ord(w);
                while (true) {
                    size_t ti = next_t.fetch_add(1);
                    if (ti >= tasks.size()) break;
                    auto [a, b] = tasks[ti];
                    ord[0] = a; ord[1] = b;
                    rest.clear();
                    for (int x = 0; x < w; ++x) if (x != a && x != b) rest.push_back(x);
                    do {
                        for (int j = 0; j < w - 2; ++j) ord[2 + j] = rest[j];
                        float sc = eval_order(msgs, ord.data(), w, passes, lm_mode, t1.data(), t2.data());
                        if (sc > lbest) {
                            lbest = sc;
                            lbest_ord = ord;
                        }
                    } while (std::next_permutation(rest.begin(), rest.end()));
                }
                if (lbest > -1e8f) push_hit(lbest, lbest_ord.data());
            });
        }
        for (auto& t : ths) t.join();
    } else {
        // Multi-start SA with swap + rotate/shift + block-swap + segment-reverse
        std::atomic<int> next_r{0};
        std::vector<std::thread> ths;
        for (int tid = 0; tid < nthreads; ++tid) {
            ths.emplace_back([&, tid]() {
                std::mt19937 rng(0x9e3779b9u ^ (uint32_t)(tid * 2654435761u) ^ (uint32_t)(w * 1009 + nulls * 17 + passes * 31 + lm_mode * 7));
                std::vector<int8_t> t1(max_n + 8), t2(max_n + 8);
                std::vector<int> cur(w), cand(w), best_r(w);
                std::uniform_real_distribution<float> U(0.0f, 1.0f);
                std::vector<Hit> ltop;
                while (true) {
                    int r = next_r.fetch_add(1);
                    if (r >= restarts) break;
                    std::iota(cur.begin(), cur.end(), 0);
                    std::shuffle(cur.begin(), cur.end(), rng);
                    float cur_sc = eval_order(msgs, cur.data(), w, passes, lm_mode, t1.data(), t2.data());
                    float best_sc = cur_sc;
                    best_r = cur;

                    const float t0 = 0.25f, t1_temp = 0.004f;
                    const float ratio = std::pow(t1_temp / t0, 1.0f / std::max(1, iters));
                    float temp = t0;
                    for (int it = 0; it < iters; ++it) {
                        cand = cur;
                        int mv = rng() % 10;
                        if (mv < 5) {
                            // swap two positions
                            int i = rng() % w, j = rng() % w;
                            std::swap(cand[i], cand[j]);
                        } else if (mv < 7) {
                            // move one element to another position (insert)
                            int i = rng() % w, j = rng() % w;
                            if (i != j) {
                                int v = cand[i];
                                if (i < j) { for (int k = i; k < j; ++k) cand[k] = cand[k+1]; }
                                else       { for (int k = i; k > j; --k) cand[k] = cand[k-1]; }
                                cand[j] = v;
                            }
                        } else if (mv < 9) {
                            // move a block of length 2..3
                            int bl = 2 + (rng() % std::min(3, std::max(1, w - 2)));
                            int i = rng() % (w - bl + 1);
                            int j = rng() % (w - bl + 1);
                            if (i != j) {
                                std::vector<int> blk(cand.begin() + i, cand.begin() + i + bl);
                                cand.erase(cand.begin() + i, cand.begin() + i + bl);
                                cand.insert(cand.begin() + j, blk.begin(), blk.end());
                            }
                        } else {
                            // rotate whole key by 1..w-1
                            int sh = 1 + (rng() % std::max(1, w - 1));
                            std::rotate(cand.begin(), cand.begin() + sh, cand.end());
                        }
                        float cs = eval_order(msgs, cand.data(), w, passes, lm_mode, t1.data(), t2.data());
                        float diff = cs - cur_sc;
                        if (diff >= 0.0f || U(rng) < std::exp(diff / temp)) {
                            cur = cand;
                            cur_sc = cs;
                            if (cs > best_sc) {
                                best_sc = cs;
                                best_r = cand;
                            }
                        }
                        temp *= ratio;
                    }
                    // Steepest-ascent polish: all pairwise swaps + all single insertions
                    bool imp = true;
                    cur = best_r; cur_sc = best_sc;
                    while (imp) {
                        imp = false;
                        for (int i = 0; i < w; ++i) {
                            for (int j = i + 1; j < w; ++j) {
                                std::swap(cur[i], cur[j]);
                                float cs = eval_order(msgs, cur.data(), w, passes, lm_mode, t1.data(), t2.data());
                                if (cs > cur_sc + 1e-6f) { cur_sc = cs; imp = true; }
                                else std::swap(cur[i], cur[j]);
                            }
                        }
                    }
                    if (ltop.size() < 3 || cur_sc > ltop.back().sc) {
                        push_hit(cur_sc, cur.data());
                        ltop.push_back({cur_sc, cur});
                        std::sort(ltop.begin(), ltop.end(), [](const Hit& a, const Hit& b){ return a.sc > b.sc; });
                        if (ltop.size() > 3) ltop.resize(3);
                    }
                }
            });
        }
        for (auto& t : ths) t.join();
    }

    int show = std::min((int)top.size(), 3);
    for (int i = 0; i < show; ++i) {
        auto rk = order_to_ranks(top[i].ord.data(), w);
        std::printf("TOP%d w=%d p=%d nl=%d lm=%d sc=%.4f ranks=[", i+1, w, passes, nulls, lm_mode, top[i].sc);
        for (int j = 0; j < w; ++j) std::printf("%s%d", j?",":"", rk[j]);
        std::printf("]");
        for (size_t mi = 0; mi < msgs.size(); ++mi) {
            std::printf(" | M%zu=%s", mi, decode_str(msgs[mi], top[i].ord.data(), w, passes).c_str());
        }
        std::printf("\n");
    }
    return 0;
}
