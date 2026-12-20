#include <algorithm>
#include <atomic>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

using namespace std;
static vector<float> Q4;

static void load_q4(const string& p) {
    ifstream f(p, ios::binary);
    if (!f) { cerr << "Open err " << p << "\n"; exit(1); }
    Q4.resize(26*26*26*26);
    f.read(reinterpret_cast<char*>(Q4.data()), Q4.size()*sizeof(float));
}

static float score_buf(const int* b, int n) {
    double s = 0.0;
    for (int i = 0; i <= n - 4; ++i)
        s += Q4[((b[i]*26 + b[i+1])*26 + b[i+2])*26 + b[i+3]];
    return (float)(s / (n - 3));
}

static string to_str(const int* b, int n) {
    string s(n, ' ');
    for (int i = 0; i < n; ++i) s[i] = (char)('A' + b[i]);
    return s;
}

// Vigenere (mode 0): p = (c - k) % 26
// Beaufort (mode 1): p = (k - c) % 26
// VarBeau  (mode 2): p = (c + k) % 26 (equivalent to Vig with -k)
// Autokey PT (mode 3): p[i] = (c[i] - key_stream[i]) % 26, where key_stream = k[0..L-1] + p[0..]
// Autokey CT (mode 4): p[i] = (c[i] - k[i]) % 26 for i<L, else (c[i] - c[i-L]) % 26
int main(int argc, char** argv) {
    if (argc < 5) {
        cerr << "Usage: moustier_poly <ct_az_string> <q4> <threads> <label>\n";
        return 1;
    }
    string ct_s = argv[1], q4_p = argv[2], label = argv[4];
    int threads = stoi(argv[3]);
    load_q4(q4_p);
    int n = (int)ct_s.size();
    vector<int> ct(n);
    for (int i = 0; i < n; ++i) ct[i] = ct_s[i] - 'A';

    cout << "=== " << label << " (n=" << n << ") ===\n";
    // 1. Vigenere & Beaufort p=2..10 via multi-start coordinate ascent (fast!)
    for (int mode = 0; mode <= 1; ++mode) {
        string mname = (mode == 0 ? "VIG" : "BEAU");
        for (int p = 2; p <= 10; ++p) {
            atomic<int> nr(0);
            mutex mtx;
            float gbest = -1e9f;
            vector<int> gkey(p);
            int restarts = 192;
            auto worker = [&](int tid) {
                mt19937 rng(0xBADC0DE ^ (tid * 1337) ^ (p * 97) ^ (mode * 31));
                vector<int> k(p), buf(n);
                while (true) {
                    int r = nr.fetch_add(1);
                    if (r >= restarts) break;
                    for (int j = 0; j < p; ++j) k[j] = rng() % 26;
                    auto dec = [&]() {
                        for (int i = 0; i < n; ++i)
                            buf[i] = (mode == 0) ? (ct[i] - k[i % p] + 26) % 26 : (k[i % p] - ct[i] + 26) % 26;
                    };
                    dec();
                    float cur = score_buf(buf.data(), n);
                    bool improved = true;
                    while (improved) {
                        improved = false;
                        for (int j = 0; j < p; ++j) {
                            int oldk = k[j], bk = oldk;
                            float bsc = cur;
                            for (int cand = 0; cand < 26; ++cand) {
                                if (cand == oldk) continue;
                                k[j] = cand;
                                dec();
                                float sc = score_buf(buf.data(), n);
                                if (sc > bsc) { bsc = sc; bk = cand; }
                            }
                            if (bk != oldk) { k[j] = bk; cur = bsc; improved = true; }
                            else k[j] = oldk;
                        }
                    }
                    lock_guard<mutex> lk(mtx);
                    if (cur > gbest) { gbest = cur; gkey = k; }
                }
            };
            vector<thread> ths;
            for (int t = 0; t < threads; ++t) ths.emplace_back(worker, t);
            for (auto& th : ths) th.join();
            vector<int> buf(n);
            for (int i = 0; i < n; ++i) buf[i] = (mode == 0) ? (ct[i] - gkey[i % p] + 26) % 26 : (gkey[i % p] - ct[i] + 26) % 26;
            string ks(p, ' ');
            for (int j = 0; j < p; ++j) ks[j] = (char)('A' + gkey[j]);
            if (gbest > -5.1f || p <= 6) {
                cout << "  " << mname << " p=" << setw(2) << p << " qg=" << fixed << setprecision(4) << gbest
                     << " key=" << ks << " | " << to_str(buf.data(), min(n, 60)) << "\n";
            }
        }
    }

    // 2. Autokey-PT (primer length 1..8; exhaustive for 1..2, SA for 3..8)
    for (int L = 1; L <= 8; ++L) {
        float gbest = -1e9f;
        vector<int> gkey(L);
        vector<int> buf(n);
        if (L == 1) {
            for (int a = 0; a < 26; ++a) {
                buf[0] = (ct[0] - a + 26) % 26;
                for (int i = 1; i < n; ++i) buf[i] = (ct[i] - buf[i - 1] + 26) % 26;
                float sc = score_buf(buf.data(), n);
                if (sc > gbest) { gbest = sc; gkey = {a}; }
            }
        } else if (L == 2) {
            for (int a = 0; a < 26; ++a) for (int b = 0; b < 26; ++b) {
                buf[0] = (ct[0] - a + 26) % 26;
                buf[1] = (ct[1] - b + 26) % 26;
                for (int i = 2; i < n; ++i) buf[i] = (ct[i] - buf[i - 2] + 26) % 26;
                float sc = score_buf(buf.data(), n);
                if (sc > gbest) { gbest = sc; gkey = {a, b}; }
            }
        } else {
            mt19937 rng(0xA070 + L);
            vector<int> k(L);
            for (int r = 0; r < 120; ++r) {
                for (int j = 0; j < L; ++j) k[j] = rng() % 26;
                auto eval = [&]() {
                    for (int i = 0; i < L; ++i) buf[i] = (ct[i] - k[i] + 26) % 26;
                    for (int i = L; i < n; ++i) buf[i] = (ct[i] - buf[i - L] + 26) % 26;
                    return score_buf(buf.data(), n);
                };
                float cur = eval();
                bool imp = true;
                while (imp) {
                    imp = false;
                    for (int j = 0; j < L; ++j) {
                        int ok = k[j], bk = ok; float bsc = cur;
                        for (int c = 0; c < 26; ++c) {
                            if (c == ok) continue;
                            k[j] = c;
                            float sc = eval();
                            if (sc > bsc) { bsc = sc; bk = c; }
                        }
                        if (bk != ok) { k[j] = bk; cur = bsc; imp = true; }
                        else k[j] = ok;
                    }
                }
                if (cur > gbest) { gbest = cur; gkey = k; }
            }
        }
        for (int i = 0; i < L; ++i) buf[i] = (ct[i] - gkey[i] + 26) % 26;
        for (int i = L; i < n; ++i) buf[i] = (ct[i] - buf[i - L] + 26) % 26;
        string ks(L, ' ');
        for (int j = 0; j < L; ++j) ks[j] = (char)('A' + gkey[j]);
        if (gbest > -5.1f || L <= 4)
            cout << "  AKPT L=" << setw(2) << L << " qg=" << fixed << setprecision(4) << gbest
                 << " key=" << ks << " | " << to_str(buf.data(), min(n, 60)) << "\n";
    }

    // 3. Autokey-CT (L=1..12)
    for (int L = 1; L <= 12; ++L) {
        vector<int> buf(n);
        for (int i = L; i < n; ++i) buf[i] = (ct[i] - ct[i - L] + 26) % 26;
        float sc = score_buf(buf.data() + L, n - L);
        if (sc > -5.3f || L <= 3)
            cout << "  AKCT L=" << setw(2) << L << " qg=" << fixed << setprecision(4) << sc
                 << " | " << to_str(buf.data() + L, min(n - L, 60)) << "\n";
    }
    return 0;
}
