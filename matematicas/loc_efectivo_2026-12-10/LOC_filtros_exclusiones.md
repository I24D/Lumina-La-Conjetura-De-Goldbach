# LOC♭: umbrales efectivos para los filtros con exclusiones

**Lema.** Sea D el producto de los primos ≥5 excluidos, con D ≤ z^C. El 2 se omite; el 3 puede omitirse o permitirse. Sea 1 < r ≤ L/z ≤ z³ un producto cuadrado libre de primos permitidos. Por encima del umbral de la tabla se cumplen, uniformemente en D y r, los filtros Π_z(r) < 1/2 y r s₁(r)³ < L. Por tanto, dentro de la banda L/z^(3/2) < r ≤ L/z, sólo resta el filtro posicional λ(r) < L. Esto hace efectiva la simplificación de la capa, **no** el signo asintótico de LOC♭.

| C | Basta z estrictamente mayor que |
|---:|---:|
| 0 | 79 507 |
| 1 | 226 981 |
| 5 | 2 571 353 |
| 10 | 12 649 337 |
| 20 | 90 518 849 |
| 30 | 310 288 733 |
| 50 | 1 605 723 211 |

## Prueba

Sea A_k el producto de los k primeros primos desde 5 y V_k = A_k/φ(A_k). Si Dr contiene k primos desde 5, A_k ≤ Dr ≤ z^(C+3). Permitir 3 no empeora Π_z ni el menor primo permitido ausente, y no cambia esta cota.

**Producto de Euler.** Para un k fijo, retirar los k primos más pequeños maximiza el producto de los factores restantes (1−1/(p−1)). También se tiene Π_z(r) ≤ 3V_k/log z: cada factor es ≤1−1/p, y el producto inverso completo desde 5 es al menos (1/3) Σ_{n<z} 1/n ≥ (log z)/3, usando el producto de Euler desde 2. La razón log A_k/V_k crece, pues al añadir el primo p, el aumento equivale a (p−1)log p > log A_k, lo cual sigue de A_k ≤ p^k y k < p−1. Si b = floor(log₂ A_k) satisface b > 9(C+3)V_k, entonces log A_k ≥ b log 2 > 6(C+3)V_k. Por monotonía la misma desigualdad para log A_j/V_j vale para j ≥ k. Como log z ≥ log A_j/(C+3), la cota de Euler ya da <1/2 para esos j. Para j < k, basta hallar un primo p₀ tal que el producto desde el k-ésimo primo hasta p₀ sea <1/2. El código lo certifica por redondeo dirigido hacia arriba a denominador 10³⁰. Cada p₀ es menor que el umbral de su fila.

**Primo ausente.** Póngase x = z^(1/3), d = 3(C+3). Si el producto de los primos 5 ≤ p < x supera x^d, no todos dividen Dr; alguno está permitido y no divide r. Por tanto s₁ < x y r s₁³ < rz ≤ L. En cada intervalo entre primos basta comprobar el extremo derecho, donde el producto de los primos estrictamente menores aún no incluye dicho extremo. Para certificar toda la cola sin enumerar hasta infinito, tome m = ceil(x)−1. El mínimo común múltiplo de 1,…,m es ≥ 2^m/(m+1): cada binomial de la fila m lo divide, porque su valoración p-ádica suma a lo sumo una unidad por cada potencia de p hasta m. Retirar las potencias repetidas de primos cuesta a lo sumo m^sqrt(m), ya que sólo afectan a primos ≤ sqrt(m), y retirar 2 y 3 cuesta 6. Así el producto de los primos desde 5 hasta m es ≥ 2^m/[6(m+1)m^sqrt(m)]. Esta cota supera (m+1)^d desde cualquier M ≥ 128 donde se verifique la desigualdad: tras tomar logaritmos y dividir por m, los términos log 6/m, (d+1)log(m+1)/m y log m/sqrt(m) son decrecientes. El código usa ceil(sqrt(M)) para comprobar M con enteros. En el tramo anterior enumera sólo los extremos primos y el borde M+1. La tabla da el cubo del último extremo que no verifica el criterio de producto.

**Agudeza sin exclusiones.** En z = 43³, r = 50708377254535 (el producto de los primos de 5 a 41) y L = zr satisfacen la banda y λ(r) < L. Sin embargo s₁ = 43, luego r s₁³ = L y falla el filtro estricto. Así 79 507 es el umbral estricto mínimo para garantizar ambos filtros en el modelo sin exclusiones. Considerado por separado, el filtro Π < 1/2 tiene umbral estricto mínimo 1117, verificado comparando cada rango de k hasta k = 14. No se afirma agudeza para C > 0.

Reproducir con `python loc_filtros.py`, sin librerías externas. Contexto: [capa original, §2](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/130e9ccd840a27c7d146da07127ee8a5b7c3fc85/matematicas/loc_gram_2026-12-03/loc_asintotico.md#2-la-capa-y-los-primos-a-partir-de-sqrt-z) y [modelo de exclusiones](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/130e9ccd840a27c7d146da07127ee8a5b7c3fc85/matematicas/loc_gram_2026-12-03/exclusiones_y_gram.md).
