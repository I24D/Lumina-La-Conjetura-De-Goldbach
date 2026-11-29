// Doc 142: finite probe of the lambda-truncated weighted Mertens sum.
// Build: g++ -O3 -march=native 142_bd_lambda.cpp -o 142_bd_lambda
// Run:   ./142_bd_lambda 30000000
// Numerical evidence only; no asymptotic conclusion is inferred.
// Lambda values are saturated at N+1: for primes p near N, p^3
// exceeds 64-bit signed range even though the query threshold is <=N.
#include <bits/stdc++.h>
using namespace std;

struct Entry {
    unsigned int lambda;
    double weight;
};

static unsigned int lambda_odd_direct(
        int n, const vector<int>& spf, unsigned int cap) {
    vector<int> primes_desc;
    int x = n;
    while (x > 1) {
        int p = spf[x];
        primes_desc.push_back(p);
        while (x % p == 0) x /= p;
    }
    reverse(primes_desc.begin(), primes_desc.end());

    __uint128_t product = 1, best = 1;
    for (size_t j = 0; j < primes_desc.size(); ++j) {
        int p = primes_desc[j];
        product *= p;
        if ((j + 1) % 2 == 1)
            best = max(best, product * (__uint128_t)p * p);
    }
    __uint128_t value = max(best, product);
    return value > cap ? cap : (unsigned int)value;
}

int main(int argc, char** argv) {
    const int N = argc > 1 ? atoi(argv[1]) : 30000000;
    const unsigned int LAMBDA_CAP = (unsigned int)N + 1;

    vector<int> spf(N + 1), phi(N + 1), mu(N + 1);
    vector<unsigned char> omega(N + 1);
    vector<double> h(N + 1, 1.0);
    vector<unsigned int> lambda_odd(N + 1, 0);
    vector<int> primes;
    primes.reserve(N / 10);

    mu[1] = 1;
    phi[1] = 1;
    omega[1] = 0;
    h[1] = 1.0;
    lambda_odd[1] = 1;

    vector<Entry> entries;
    entries.reserve(static_cast<size_t>(N * 0.608));
    const vector<int> queries = {
        1000, 10000, 100000, 1000000,
        3000000, 10000000, 20000000, 30000000
    };
    vector<double> Ah(queries.size(), 0.0);
    double ah_sum = 1.0;
    size_t qi = 0;

    for (int n = 2; n <= N; ++n) {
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
            if (m > N) break;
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
            const double a_h = double(mu[n]) * h[n] / phi[n];
            ah_sum += a_h;

            const int p = spf[n];
            const int m = n / p;
            unsigned int value = max(lambda_odd[m],
                                     (unsigned int)n);
            if (omega[m] % 2 == 0) {
                const __uint128_t candidate =
                    (__uint128_t)n * p * p;
                const unsigned int capped =
                    candidate > N ? LAMBDA_CAP
                                  : (unsigned int)candidate;
                value = max(value, capped);
            }
            lambda_odd[n] = value;
            entries.push_back({value, a_h});
        }

        if (qi < queries.size() && n == queries[qi]) {
            Ah[qi] = ah_sum;
            ++qi;
        }
    }

    const int check_n = min(N, 200000);
    int checked = 0, mismatches = 0;
    for (int n = 1; n <= check_n; ++n) {
        if (mu[n] == 0) continue;
        ++checked;
        if (lambda_odd[n] !=
            lambda_odd_direct(n, spf, LAMBDA_CAP))
            ++mismatches;
    }

    sort(entries.begin(), entries.end(),
         [](const Entry& a, const Entry& b) {
             return a.lambda < b.lambda;
         });

    cout << setprecision(12);
    cout << "DOC 142 — lambda-truncated weighted Mertens probe\n";
    cout << "N=" << N
         << "; squarefree through N=" << (entries.size() + 1)
         << "; primes=" << primes.size() << "\n";
    cout << "lambda recurrence validation: "
         << checked << " squarefree checked; mismatches="
         << mismatches << "\n";
    cout << "t,B_D(t),B*log(t),B*log(t)^2,"
            "EulerProduct(p<=t^(1/3)),B/EulerProduct,A_h(t),count\n";

    size_t i = 0;
    double B = 1.0; // d=1; entries contains only n>=2.
    for (size_t q = 0; q < queries.size(); ++q) {
        const int t = queries[q];
        if (t > N) continue;
        while (i < entries.size() && entries[i].lambda <= t) {
            B += entries[i].weight;
            ++i;
        }

        const double y = cbrt(double(t));
        double euler_product = 1.0;
        for (int p : primes) {
            if (p > y) break;
            const double pp = double(p);
            euler_product *= 1.0 -
                pp / (pp * pp - pp + 1.0);
        }

        const double logt = log(double(t));
        cout << t << "," << B << "," << B * logt << ","
             << B * logt * logt << "," << euler_product << ","
             << B / euler_product << "," << Ah[q] << ","
             << (i + 1) << "\n";
    }

    return mismatches == 0 ? 0 : 1;
}
