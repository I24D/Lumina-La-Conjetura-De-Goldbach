// Codex (GPT-6), 2026-12-03. Cotas racionales de integrales, nota loc_asintotico.md.
// Compilar con g++ -O2 -std=c++17. No requiere bibliotecas externas.
#include <algorithm>
#include <cassert>
#include <iomanip>
#include <iostream>
#include <vector>

using Int = __int128_t;
using Vec = std::vector<Int>;
constexpr int bins = 1000;
constexpr int width = 5;  // Cada intervalo de u tiene longitud width / bins.
constexpr int cells = bins / width;
constexpr long long unit = 1000000;
constexpr Int scale3 = Int(unit) * unit * unit;
constexpr Int scale5 = scale3 * unit * unit;
static_assert(bins % 20 == 0 && bins % width == 0);

Int ceil_div(Int num, Int den) { return (num + den - 1) / den; }

Vec prefix(const Vec& weights) {
    Vec sums(weights.size() + 1);
    for (size_t k = 0; k < weights.size(); ++k) sums[k+1] = sums[k] + weights[k];
    return sums;
}

Int range(const Vec& sums, int lo, int hi) {
    lo = std::max(lo, 0);
    hi = std::min(hi, int(sums.size()) - 2);
    return lo <= hi ? sums[hi+1] - sums[lo] : 0;
}

void show(Int n) {
    if (n>=10) show(n/10);
    std::cout << int(n%10);
}

int main() {
    Vec lower(bins), lower_min(bins), upper(bins), upper_min(bins);
    for (int i = 0; i < bins; ++i) {
        lower[i] = unit / (i+1);
        lower_min[i] = Int(unit) * bins / ((i+1)*(i+1));
        if (i >= bins/2) {
            upper[i] = ceil_div(unit, i);
            upper_min[i] = ceil_div(Int(unit)*bins, i*i);
        }
    }

    // Pares altos estrictamente posteriores al índice central j, por suma d+e.
    Vec strict(2*bins), weak(2*bins);
    // Pares bajos a<b<j, por 3a+b. El primer factor ya lleva 1/x_min.
    Vec low_pairs(4*bins);
    const int first = bins/20;
    for (int d = first; d < bins; ++d)
        for (int e = d+1; e < bins; ++e) strict[d+e] += lower[d]*lower[e];
    for (int d = bins/2; d < bins; ++d)
        for (int e = d; e < bins; ++e) weak[d+e] += upper[d]*upper[e];

    Vec interior3(cells), interior5(cells), exterior3(cells);
    for (int j = first; j < bins; ++j) {
        for (int e = j+1; e < bins; ++e) strict[j+e] -= lower[j]*lower[e];
        const Vec high_sums = prefix(strict);
        const Vec weak_sums = prefix(weak);
        const Vec low_sums = prefix(low_pairs);
        for (int cell = 0; cell < cells; ++cell) {
            const int u0 = 3*bins + cell*width, u1 = u0 + width;
            interior3[cell] += lower_min[j]*range(high_sums, u1-3*j, 2*bins);
            if (j >= bins/2) {
                exterior3[cell] += upper_min[j]*range(
                    weak_sums, u0-3*j-5, u1-3*bins/2);
            }
            const int max_v = std::min(2*bins-2, u0-3*j-5);
            // Cubos semiabiertos: 3x3+x4+x5 es estrictamente menor que
            // (3j+v+5)/bins, aun cuando este extremo coincide con u0.
            for (int v = std::max(2*j+3, u1-5*j); v <= max_v; ++v) {
                const Int eligible = range(low_sums, u1-j-v, 4*bins);
                interior5[cell] += lower[j]*strict[v]*eligible;
            }
        }
        for (int a = first; a < j; ++a) low_pairs[3*a+j] += lower_min[a]*lower[j];
        if (j >= bins/2)
            for (int e = j; e < bins; ++e) weak[j+e] -= upper[j]*upper[e];
    }

    // Las operaciones que certifican los signos son enteras. Solo se convierte
    // a decimal el margen final que se muestra al usuario.
    long double smallest = 1;
    int worst = 0;
    for (int cell = 0; cell < cells; ++cell) {
        const int h0 = 3*bins/2 + cell*width;
        const Int reserve = interior3[cell]*unit*unit + interior5[cell];
        // En la primera celda estas mismas cajas dan prefijos válidos para u=3.
        // Reescalando con log(L^(1/3)) son válidos para cualquier u <= 3.
        if (cell == 0 && reserve <= 136*(scale5/1000)) {
            std::cerr << "Reserva normalizada inferior a la requerida\n";
            return 1;
        }
        // 2(log 2)^5/120 < 27/10000.
        const Int margin = (2*h0-bins)*reserve
            - 2*h0*(exterior3[cell]*unit*unit + 27*(scale5/10000));
        std::cout << h0 << " "; show(reserve); std::cout << " ";
        show(exterior3[cell]*unit*unit + 27*(scale5/10000)); std::cout << "\n";
        if (margin <= 0) {
            std::cerr << "Fallo en celda " << cell << "\n";
            return 1;
        }
        long double value = static_cast<long double>(margin)/(2*h0*static_cast<long double>(scale5));
        if (value < smallest) { smallest = value; worst = cell; }
    }
    std::cout << cells << " intervalos certificados; menor margen > "
              << std::fixed << std::setprecision(7) << (smallest-0.0000001L)
              << " en u desde " << 3.0L+static_cast<long double>(worst*width)/bins << "\n";
}

