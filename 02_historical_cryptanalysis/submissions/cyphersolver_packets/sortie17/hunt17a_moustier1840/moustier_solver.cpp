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
#include <string>
#include <thread>
#include <vector>

using namespace std;

static const int A = 26;
static const int NULL_CH = 26;
static vector<float> Q4;

static void load_q4(const string& path) {
    ifstream f(path, ios::binary);
    if (!f) { cerr << "Cannot open " << path << "\n"; exit(1); }
    Q4.resize(26*26*26*26);
    f.read(reinterpret_cast<char*>(Q4.data()), Q4.size() * sizeof(float));
}

struct Puzzle {
    int nf, ns;
    vector<string> sn;
    vector<vector<int>> frags;
    vector<int> flat;
};

static Puzzle load_pz(const string& path, bool rev) {
    Puzzle p;
    ifstream f(path);
    if (!f) { cerr << "Cannot open " << path << "\n"; exit(1); }
    f >> p.nf >> p.ns;
    p.sn.resize(p.ns);
    for (int i = 0; i < p.ns; ++i) f >> p.sn[i];
    p.frags.resize(p.nf);
    for (int i = 0; i < p.nf; ++i) {
        int L; f >> L;
        p.frags[i].resize(L);
        for (int j = 0; j < L; ++j) f >> p.frags[i][j];
        if (rev) reverse(p.frags[i].begin(), p.frags[i].end());
        for (int x : p.frags[i]) p.flat.push_back(x);
    }
    return p;
}

static float score_sub(const Puzzle& pz, const int* key, bool mono_only, int max_null, int min_dist, bool flat_mode) {
    int used[26] = {0};
    int nd = 0, nn = 0;
    for (int s = 0; s < pz.ns; ++s) {
        int c = key[s];
        if (c == NULL_CH) nn++;
        else {
            if (mono_only && used[c]) return -1e9f;
            if (!used[c]) nd++;
            used[c]++;
        }
    }
    if (nn > max_null) return -1e9f;
    double sum = 0.0;
    int cnt = 0;
    int buf[256];
    auto eval_vec = [&](const vector<int>& v) {
        int m = 0;
        for (int x : v) {
            int c = key[x];
            if (c != NULL_CH) buf[m++] = c;
        }
        for (int j = 0; j <= m - 4; ++j) {
            sum += Q4[((buf[j]*26 + buf[j+1])*26 + buf[j+2])*26 + buf[j+3]];
            cnt++;
        }
    };
    if (flat_mode) eval_vec(pz.flat);
    else for (const auto& f : pz.frags) eval_vec(f);
    if (cnt < 20) return -1e9f;
    double sc = sum / cnt;
    if (nd < min_dist) sc -= 0.30 * (min_dist - nd);
    return (float)sc;
}

static string dec_sub(const Puzzle& pz, const int* key, bool flat_mode) {
    string o;
    if (flat_mode) {
        for (int x : pz.flat) o += (key[x]==NULL_CH ? '.' : (char)('A'+key[x]));
    } else {
        for (int i = 0; i < pz.nf; ++i) {
            if (i) o += '/';
            for (int x : pz.frags[i]) o += (key[x]==NULL_CH ? '.' : (char)('A'+key[x]));
        }
    }
    return o;
}

int main(int argc, char** argv) {
    // mode: mono | homo | vig
    if (argc < 8) {
        cerr << "Usage: moustier_solver <ct> <q4> <mode:mono|homo> <max_null> <restarts> <iters> <threads> [rev:0|1] [flat:0|1] [min_dist:18]\n";
        return 1;
    }
    string ct_p = argv[1], q4_p = argv[2], mode = argv[3];
    int max_null = stoi(argv[4]), restarts = stoi(argv[5]), iters = stoi(argv[6]), threads = stoi(argv[7]);
    bool rev = (argc > 8) ? (stoi(argv[8]) != 0) : false;
    bool flat_mode = (argc > 9) ? (stoi(argv[9]) != 0) : false;
    int min_dist = (argc > 10) ? stoi(argv[10]) : 18;
    bool mono = (mode == "mono");

    load_q4(q4_p);
    Puzzle pz = load_pz(ct_p, rev);

    atomic<int> next_r(0);
    mutex mtx;
    float gbest = -1e9f;
    string gtxt, gmap;

    auto worker = [&](int tid) {
        mt19937_64 rng(0x1840CAFEULL ^ (uint64_t)tid * 0x9E3779B97F4A7C15ULL);
        uniform_int_distribution<int> ds(0, pz.ns - 1);
        uniform_int_distribution<int> dc(0, 25);
        uniform_real_distribution<double> u01(0.0, 1.0);
        vector<int> k(pz.ns), bk(pz.ns);

        while (true) {
            int r = next_r.fetch_add(1);
            if (r >= restarts) break;
            vector<int> pool(26);
            iota(pool.begin(), pool.end(), 0);
            shuffle(pool.begin(), pool.end(), rng);
            int min_n = max(0, pz.ns - 26);
            int tn = min_n + (int)(rng() % (max(1, max_null - min_n + 1)));
            int p_i = 0;
            for (int s = 0; s < pz.ns; ++s) {
                if (mono) k[s] = (s < tn ? NULL_CH : pool[p_i++]);
                else k[s] = (s < min(26, pz.ns - max_null) ? pool[p_i++] : ((max_null && u01(rng)<0.2) ? NULL_CH : dc(rng)));
            }
            shuffle(k.begin(), k.end(), rng);
            float cur = score_sub(pz, k.data(), mono, max_null, min_dist, flat_mode);
            float best = cur; bk = k;
            double T0 = 0.25, T1 = 0.008;
            for (int it = 0; it < iters; ++it) {
                double temp = T0 * pow(T1/T0, (double)it / iters);
                int mv = (int)(rng() % 100);
                int s1 = ds(rng), s2 = ds(rng);
                int o1 = k[s1], o2 = k[s2];
                bool sw = false;
                if (mono) {
                    if (mv < 70) { if (s1==s2) continue; swap(k[s1], k[s2]); sw = true; }
                    else { int nc = (mv < 90 ? dc(rng) : NULL_CH); if (nc==o1) continue; k[s1] = nc; }
                } else {
                    if (mv < 40) { if (s1==s2) continue; swap(k[s1], k[s2]); sw = true; }
                    else if (mv < 85) { int nc = dc(rng); if (nc==o1) continue; k[s1] = nc; }
                    else { if (!max_null) continue; k[s1] = (o1==NULL_CH ? dc(rng) : NULL_CH); }
                }
                float nxt = score_sub(pz, k.data(), mono, max_null, min_dist, flat_mode);
                if (nxt > -1e8f && (nxt >= cur || u01(rng) < exp((double)(nxt - cur) / temp))) {
                    cur = nxt;
                    if (cur > best) { best = cur; bk = k; }
                } else {
                    k[s1] = o1;
                    if (sw) k[s2] = o2;
                }
            }
            lock_guard<mutex> lk(mtx);
            if (best > gbest) {
                gbest = best;
                gtxt = dec_sub(pz, bk.data(), flat_mode);
                gmap.clear();
                for (int s = 0; s < pz.ns; ++s) gmap += pz.sn[s] + "=" + (bk[s]==NULL_CH ? '.' : (char)('A'+bk[s])) + " ";
            }
        }
    };
    vector<thread> ths;
    for (int t = 0; t < threads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    cout << fixed << setprecision(4) << gbest << " | " << gtxt << "\n";
    return 0;
}
