#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <numeric>
#include <random>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

using namespace std;

static const int A = 24;
static const int NULL_CH = 24;
static const char ALPH24[] = "ABCDEFGHIKLMNOPQRSTUWXYZ";

static vector<float> Q4, T3, B2;

static vector<float> load_bin(const string& path, size_t expect) {
    ifstream f(path, ios::binary);
    if (!f) { cerr << "Cannot open " << path << "\n"; exit(1); }
    vector<float> v(expect);
    f.read(reinterpret_cast<char*>(v.data()), expect * sizeof(float));
    if (f.gcount() != (streamsize)(expect * sizeof(float))) {
        cerr << "Short read " << path << "\n"; exit(1);
    }
    return v;
}

struct Puzzle {
    int n_frags, n_syms;
    vector<string> sym_names;
    vector<vector<int>> frags;
    int total_toks;
};

static Puzzle load_puzzle(const string& path, bool reverse_frags) {
    Puzzle p;
    ifstream f(path);
    if (!f) { cerr << "Cannot open " << path << "\n"; exit(1); }
    f >> p.n_frags >> p.n_syms;
    p.sym_names.resize(p.n_syms);
    for (int i = 0; i < p.n_syms; ++i) f >> p.sym_names[i];
    p.frags.resize(p.n_frags);
    p.total_toks = 0;
    for (int i = 0; i < p.n_frags; ++i) {
        int L; f >> L;
        p.frags[i].resize(L);
        for (int j = 0; j < L; ++j) f >> p.frags[i][j];
        if (reverse_frags) reverse(p.frags[i].begin(), p.frags[i].end());
        p.total_toks += L;
    }
    return p;
}

// doubler_sym >= 0: repeats previous (dir=0) or next (dir=1) emitted/raw letter
// mode: 0 = HOMO_NULL, 1 = MONO_NULL (injective on non-nulls)
static float score_key(
    const Puzzle& pz,
    const int* map_sym,
    int max_nulls,
    bool mono_only,
    int doubler_sym,
    int doubler_dir,
    int min_distinct,
    int& out_nletters,
    int& out_distinct,
    int& out_nulls
) {
    int n_null_syms = 0;
    int letter_used[24] = {0};
    int n_dist = 0;
    for (int s = 0; s < pz.n_syms; ++s) {
        if (s == doubler_sym) continue;
        int c = map_sym[s];
        if (c == NULL_CH) {
            n_null_syms++;
        } else {
            if (mono_only && letter_used[c]) return -1e9f;
            if (!letter_used[c]) n_dist++;
            letter_used[c]++;
        }
    }
    if (n_null_syms > max_nulls) return -1e9f;
    out_nulls = n_null_syms;
    out_distinct = n_dist;

    double qsum = 0.0;
    int qcnt = 0;
    double tsum = 0.0;
    int tcnt = 0;
    int tot_let = 0;
    int buf[128];

    for (const auto& frag : pz.frags) {
        int m = 0;
        int L = (int)frag.size();
        for (int j = 0; j < L; ++j) {
            int s = frag[j];
            if (s == doubler_sym) {
                if (doubler_dir == 0) {
                    if (m > 0) buf[m] = buf[m - 1], m++;
                } else {
                    if (j + 1 < L && frag[j + 1] != doubler_sym) {
                        int c2 = map_sym[frag[j + 1]];
                        if (c2 != NULL_CH) buf[m++] = c2;
                    }
                }
                continue;
            }
            int c = map_sym[s];
            if (c != NULL_CH) buf[m++] = c;
        }
        tot_let += m;
        if (m >= 4) {
            for (int j = 0; j <= m - 4; ++j) {
                qsum += Q4[((buf[j] * A + buf[j+1]) * A + buf[j+2]) * A + buf[j+3]];
                qcnt++;
            }
        }
        if (m >= 3) {
            for (int j = 0; j <= m - 3; ++j) {
                tsum += T3[(buf[j] * A + buf[j+1]) * A + buf[j+2]];
                tcnt++;
            }
        }
    }
    out_nletters = tot_let;
    if (qcnt < 50) return -1e9f;
    double avg_q = qsum / qcnt;
    double avg_t = (tcnt > 0) ? (tsum / tcnt) : -6.0;
    double sc = avg_q + 0.08 * avg_t;
    // Soft penalty for collapsing below min_distinct letters
    if (n_dist < min_distinct) sc -= 0.35 * (min_distinct - n_dist);
    // Tiny penalty per dropped token to prevent cheating by deleting rare noisy tokens
    // Wait: real nulls DO drop tokens, so keep this very gentle (0.0005 per dropped token)!
    // Actually real English quadgram beats random by +1.5..+2.0/quad, whereas dropping 1 noise token helps by only ~0.015/quad.
    // So a mild 0.0012 * (dropped / total) won't suppress true nulls but stops greedy deletion of real low-freq letters!
    int dropped = pz.total_toks - tot_let;
    if (doubler_sym >= 0) dropped = max(0, dropped);
    sc -= 0.0004 * dropped;
    return (float)sc;
}

static string decode_text(const Puzzle& pz, const int* map_sym, int doubler_sym, int doubler_dir) {
    string out;
    for (int fi = 0; fi < pz.n_frags; ++fi) {
        if (fi > 0) out += " | ";
        const auto& frag = pz.frags[fi];
        int L = (int)frag.size();
        char prev = 0;
        for (int j = 0; j < L; ++j) {
            int s = frag[j];
            if (s == doubler_sym) {
                if (doubler_dir == 0 && prev) out += prev;
                else if (doubler_dir == 1 && j + 1 < L && frag[j+1] != doubler_sym) {
                    int c2 = map_sym[frag[j+1]];
                    if (c2 != NULL_CH) out += ALPH24[c2];
                }
                continue;
            }
            int c = map_sym[s];
            if (c == NULL_CH) {
                out += '.';
            } else {
                char ch = ALPH24[c];
                out += ch;
                prev = ch;
            }
        }
    }
    return out;
}

struct Result {
    float score;
    int nletters, ndist, nnulls;
    vector<int> key;
    string text;
};

int main(int argc, char** argv) {
    if (argc < 8) {
        cerr << "Usage: davison_solver <data> <dir> <mode:homo|mono> <max_nulls> <restarts> <iters> <threads> [rev:0|1] [doubler_idx:-1..28] [doubler_dir:0|1] [min_dist:17]\n";
        return 1;
    }
    string data_path = argv[1];
    string lm_dir = argv[2];
    string mode = argv[3];
    int max_nulls = stoi(argv[4]);
    int restarts = stoi(argv[5]);
    int iters = stoi(argv[6]);
    int threads = stoi(argv[7]);
    bool rev = (argc > 8) ? (stoi(argv[8]) != 0) : false;
    int doubler_sym = (argc > 9) ? stoi(argv[9]) : -1;
    int doubler_dir = (argc > 10) ? stoi(argv[10]) : 0;
    int min_dist = (argc > 11) ? stoi(argv[11]) : 17;
    bool mono_only = (mode == "mono");

    Q4 = load_bin(lm_dir + "/eme24_quad.bin", (size_t)24*24*24*24);
    T3 = load_bin(lm_dir + "/eme24_tri.bin", (size_t)24*24*24);
    B2 = load_bin(lm_dir + "/eme24_bi.bin", (size_t)24*24);
    Puzzle pz = load_puzzle(data_path, rev);

    atomic<int> next_r(0);
    mutex mtx;
    vector<Result> top;

    auto worker = [&](int tid) {
        mt19937_64 rng(0xD4150A9ULL ^ (uint64_t)tid * 0x9E3779B97F4A7C15ULL ^ (uint64_t)(doubler_sym + 7) * 1337ULL);
        uniform_int_distribution<int> ds(0, pz.n_syms - 1);
        uniform_int_distribution<int> dc(0, A - 1);
        uniform_real_distribution<double> u01(0.0, 1.0);
        vector<int> key(pz.n_syms), best_k(pz.n_syms);

        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;

            // Random initialization
            if (mono_only) {
                vector<int> pool(A);
                iota(pool.begin(), pool.end(), 0);
                shuffle(pool.begin(), pool.end(), rng);
                int idx = 0;
                // Choose number of nulls = min(max_nulls, max(0, active_syms - A)) .. max_nulls
                int active = pz.n_syms - (doubler_sym >= 0 ? 1 : 0);
                int min_n = max(0, active - A);
                int target_n = min_n + (int)(rng() % (max(1, max_nulls - min_n + 1)));
                vector<int> syms_idx;
                for (int s = 0; s < pz.n_syms; ++s) if (s != doubler_sym) syms_idx.push_back(s);
                shuffle(syms_idx.begin(), syms_idx.end(), rng);
                for (int i = 0; i < (int)syms_idx.size(); ++i) {
                    if (i < target_n) key[syms_idx[i]] = NULL_CH;
                    else key[syms_idx[i]] = pool[idx++];
                }
                if (doubler_sym >= 0) key[doubler_sym] = NULL_CH;
            } else {
                vector<int> pool(A);
                iota(pool.begin(), pool.end(), 0);
                shuffle(pool.begin(), pool.end(), rng);
                int p_idx = 0;
                int null_cnt = 0;
                for (int s = 0; s < pz.n_syms; ++s) {
                    if (s == doubler_sym) { key[s] = NULL_CH; continue; }
                    if (p_idx < min(A, pz.n_syms - max_nulls - 1)) {
                        key[s] = pool[p_idx++];
                    } else if (max_nulls > 0 && null_cnt < max_nulls && u01(rng) < 0.25) {
                        key[s] = NULL_CH; null_cnt++;
                    } else {
                        key[s] = dc(rng);
                    }
                }
            }

            int nl=0, nd=0, nn=0;
            float cur = score_key(pz, key.data(), max_nulls, mono_only, doubler_sym, doubler_dir, min_dist, nl, nd, nn);
            float best = cur;
            best_k = key;
            int b_nl = nl, b_nd = nd, b_nn = nn;

            double T0 = 0.28, T1 = 0.008;
            for (int it = 0; it < iters; ++it) {
                double frac = (double)it / iters;
                double temp = T0 * pow(T1 / T0, frac);

                int move = (int)(rng() % 100);
                int s1 = ds(rng), s2 = ds(rng);
                if (s1 == doubler_sym) continue;

                int old1 = key[s1], old2 = key[s2];
                bool did_swap = false;

                if (mono_only) {
                    if (move < 65) {
                        if (s2 == doubler_sym || s1 == s2) continue;
                        swap(key[s1], key[s2]);
                        did_swap = true;
                    } else {
                        // Replace s1 with an unused letter or NULL
                        int c_new = (move < 85) ? dc(rng) : NULL_CH;
                        if (c_new == old1) continue;
                        key[s1] = c_new;
                    }
                } else {
                    if (move < 40) {
                        if (s2 == doubler_sym || s1 == s2) continue;
                        swap(key[s1], key[s2]);
                        did_swap = true;
                    } else if (move < 82) {
                        int c_new = dc(rng);
                        if (c_new == old1) continue;
                        key[s1] = c_new;
                    } else {
                        if (max_nulls == 0) continue;
                        int c_new = (old1 == NULL_CH) ? dc(rng) : NULL_CH;
                        key[s1] = c_new;
                    }
                }

                int tnl=0, tnd=0, tnn=0;
                float nxt = score_key(pz, key.data(), max_nulls, mono_only, doubler_sym, doubler_dir, min_dist, tnl, tnd, tnn);
                float diff = nxt - cur;
                if (nxt > -1e8f && (diff >= 0.0f || u01(rng) < exp((double)diff / temp))) {
                    cur = nxt;
                    if (cur > best) {
                        best = cur;
                        best_k = key;
                        b_nl = tnl; b_nd = tnd; b_nn = tnn;
                    }
                } else {
                    key[s1] = old1;
                    if (did_swap) key[s2] = old2;
                }
            }

            if (best > -1e8f) {
                lock_guard<mutex> lk(mtx);
                string txt = decode_text(pz, best_k.data(), doubler_sym, doubler_dir);
                top.push_back({best, b_nl, b_nd, b_nn, best_k, txt});
                sort(top.begin(), top.end(), [](const Result& a, const Result& b){ return a.score > b.score; });
                if (top.size() > 25) top.resize(25);
            }
        }
    };

    vector<thread> pool;
    for (int t = 0; t < threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    // Deduplicate identical plaintexts
    vector<Result> uniq;
    for (const auto& r : top) {
        bool dup = false;
        for (const auto& u : uniq) if (u.text == r.text) { dup = true; break; }
        if (!dup) uniq.push_back(r);
        if (uniq.size() >= 5) break;
    }

    cout << "MODE=" << mode << " MAX_NULL=" << max_nulls << " REV=" << rev
         << " DOUBLER=" << (doubler_sym >= 0 ? pz.sym_names[doubler_sym] : "NONE")
         << " DDIR=" << doubler_dir << " MIN_DIST=" << min_dist << "\n";
    for (size_t i = 0; i < uniq.size(); ++i) {
        const auto& u = uniq[i];
        cout << "RANK " << (i+1) << " SCORE=" << fixed << setprecision(4) << u.score
             << " NLET=" << u.nletters << " NDIST=" << u.ndist << " NNULL=" << u.nnulls << "\n";
        cout << "MAP ";
        for (int s = 0; s < pz.n_syms; ++s) {
            if (s == doubler_sym) cout << pz.sym_names[s] << "=* ";
            else cout << pz.sym_names[s] << "=" << (u.key[s] == NULL_CH ? '.' : ALPH24[u.key[s]]) << " ";
        }
        cout << "\nTXT " << u.text << "\n";
    }
    return 0;
}
