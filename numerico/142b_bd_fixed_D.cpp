// Doc 142b: profile B_D(t) for fixed D and t beyond D.
// Build: g++ -O3 -march=native 142b_bd_fixed_D.cpp -o 142b_bd_fixed_D
// Run:   ./142b_bd_fixed_D 361201
// Uses unsigned 128-bit lambda values so d*p_j^2 cannot overflow.
#include <bits/stdc++.h>
using namespace std;
using u128 = __uint128_t;

struct Entry { u128 lambda; double weight; };

static string u128str(u128 x) {
    if (x == 0) return "0";
    string s;
    while (x) {
        s.push_back(char('0' + x % 10));
        x /= 10;
    }
    reverse(s.begin(), s.end());
    return s;
}

static u128 lambda_odd_direct(int n, const vector<int>& spf) {
    vector<int> ps;
    int x = n;
    while (x > 1) {
        int p = spf[x];
        ps.push_back(p);
        while (x % p == 0) x /= p;
    }
    reverse(ps.begin(), ps.end());
    u128 product = 1, best = 1;
    for (size_t j = 0; j < ps.size(); ++j) {
        int p = ps[j];
        product *= p;
        if ((j + 1) % 2 == 1)
            best = max(best, product * (u128)p * p);
    }
    return max(best, product);
}

int main(int argc, char** argv) {
    const int D = argc > 1 ? atoi(argv[1]) : 1000000;
    vector<int> spf(D + 1), phi(D + 1), mu(D + 1), primes;
    vector<unsigned char> omega(D + 1);
    vector<double> h(D + 1, 1.0);
    vector<u128> lambda_odd(D + 1, 0);

    mu[1] = 1;
    phi[1] = 1;
    lambda_odd[1] = 1;
    h[1] = 1.0;

    vector<Entry> entries;
    entries.reserve(static_cast<size_t>(D * 0.608));
    double Ah = 1.0;
    double Sbudget = 0.0, Swindow = 0.0;

    for (int n = 2; n <= D; ++n) {
        if (spf[n] == 0) {
            spf[n] = n;
            primes.push_back(n);
            mu[n] = -1;
            phi[n] = n - 1;
            omega[n] = 1;
            h[n] = double(n) * (n - 1) /
                   (double(n) * n - n + 1);
        }

        for (int p : primes) {
            if (p > spf[n]) break;
            long long m = 1LL * n * p;
            if (m > D) break;
            spf[m] = p;
            if (n % p == 0) {
                mu[m] = 0;
                phi[m] = phi[n] * p;
                omega[m] = omega[n];
                h[m] = h[n];
                break;
            }
            mu[m] = -mu[n];
            phi[m] = phi[n] * (p - 1);
            omega[m] = omega[n] + 1;
            h[m] = h[n] * h[p];
        }

        if (mu[n] != 0) {
            const double weight = double(mu[n]) * h[n] / phi[n];
            Ah += weight;
            const int p = spf[n];
            const int m = n / p;
            u128 value = max(lambda_odd[m], (u128)n);
            if (omega[m] % 2 == 0)
                value = max(value, (u128)n * p * p);
            lambda_odd[n] = value;
            entries.push_back({value, weight});
        }
    }

    sort(entries.begin(), entries.end(),
         [](const Entry& a, const Entry& b) {
             return a.lambda < b.lambda;
         });

    const u128 DD = D;
    const u128 D2 = DD * DD;
    const u128 D3 = D2 * DD;
    vector<u128> queries = {
        DD, 3 * DD, 10 * DD, 100 * DD, 1000 * DD,
        D2, 10 * D2, D3 / 1000, D3 / 100,
        D3 / 10, D3 / 2, D3
    };
    const uint64_t z = llround(sqrt((long double)D));
    if (z * z == (uint64_t)D) {
        const u128 L = D2 * z; // z^5 when D=z^2.
        const long double logz = log((long double)z);
        const long double cap = 0.5L * logz;
        Sbudget = double(log((long double)L)); // d=1, omitted from entries.
        for (const Entry& e : entries) {
            const long double lv = (long double)e.lambda;
            if (e.lambda < L)
                Sbudget += e.weight * double(log((long double)L / lv));
            const long double gw =
                min(cap, max(0.0L, log(lv / (long double)z)));
            Swindow += e.weight * double(gw);
        }
        queries.push_back(L);
    }
    sort(queries.begin(), queries.end());
    queries.erase(unique(queries.begin(), queries.end()),
                  queries.end());

    long long positive_jumps = 0, negative_jumps = 0;
    u128 first_positive = 0, first_negative = 0;
    for (size_t j = 0; j < entries.size();) {
        size_t k = j;
        double jump = 0.0;
        while (k < entries.size() &&
               entries[k].lambda == entries[j].lambda) {
            jump += entries[k].weight;
            ++k;
        }
        if (jump > 1e-18) {
            ++positive_jumps;
            if (!first_positive) first_positive = entries[j].lambda;
        }
        if (jump < -1e-18) {
            ++negative_jumps;
            if (!first_negative) first_negative = entries[j].lambda;
        }
        j = k;
    }

    cout << setprecision(12);
    cout << "DOC 142b — fixed D profile; D=" << D
         << "; squarefree=" << (entries.size() + 1)
         << "; A_h(D)=" << Ah
         << "; max_lambda=" << u128str(entries.back().lambda)
         << "\n";
    if (z * z == (uint64_t)D)
        cout << "z=" << z << " L=z^5=" << u128str(D2 * z)
             << " S_budget_log(L/lambda)_plus=" << Sbudget
             << " S_window_band=" << Swindow << "\n";
    cout << "jump groups positive=" << positive_jumps
         << " negative=" << negative_jumps
         << " first_positive=" << u128str(first_positive)
         << " first_negative=" << u128str(first_negative) << "\n";
    cout << "t,B_D(t),B*log(t),B*log(t)^2,count\n";

    size_t i = 0;
    double B = 1.0;
    for (u128 t : queries) {
        while (i < entries.size() && entries[i].lambda <= t) {
            B += entries[i].weight;
            ++i;
        }
        const long double logt = log((long double)t);
        cout << u128str(t) << "," << B << ","
             << double(B * logt) << ","
             << double(B * logt * logt) << ","
             << (i + 1) << "\n";
    }

    const int check_n = min(D, 200000);
    int checked = 0, mismatches = 0;
    for (int n = 1; n <= check_n; ++n) {
        if (mu[n] == 0) continue;
        ++checked;
        if (lambda_odd[n] != lambda_odd_direct(n, spf))
            ++mismatches;
    }
    cout << "direct_lambda_validation=" << checked
         << " mismatches=" << mismatches << "\n";
    return mismatches == 0 ? 0 : 1;
}
