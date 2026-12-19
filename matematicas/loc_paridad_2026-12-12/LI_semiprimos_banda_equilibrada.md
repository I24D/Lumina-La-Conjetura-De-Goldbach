# Corte uniforme de la banda casi equilibrada de semiprimos de N−p

Trabajo de LUMINA, frente directo de semiprimos. Se estudia sólo la contribución positiva de una banda de 𝒫₂^β. **No se prueba la cota uniforme del residual completo ni Goldbach.**

Sea N par, L=log N, X=N/L, α=9/80, z=N^α, y=N^(221/600), y V_N(w)=∏_{r<w}(1−1_{r∤N}/(r−1)). Para 0<δ≤1/100 fijo, sea

    P_bal(N;δ) = #{ p<N primo : N−p=qℓ, q,ℓ primos,
                                     N^(1/2−δ)≤q<ℓ }.

El orden q<ℓ garantiza una sola representación de ese semiprimo. En esta banda q>y, por lo que su peso exacto en 𝒫₂^β y en el residual R_c es +1: no hay primo de Buchstab ni de Chen por debajo de y. Los cuadrados quedan fuera y ya se tratan como error de potencia en el residual.

**Lema [T].** Uniformemente en N par que tiende a infinito,

    P_bal(N;δ) ≤ [4αe^γ ∫_(1/2−δ)^(1/2) dt / (t(1−t)^2) + o(1)] XV_N(z)
               ≤ [32αe^γ δ + o(1)] XV_N(z).

Para δ=10⁻⁴, el coeficiente es <0.000642. En particular, el resultado retira una banda de razón polinómica N^0.0001 sin suponer independencia ni distribución de una convolución de dos primos. Para δ=2·10⁻⁴, el coeficiente es <0.001284. Son topes de coste, no ganancia nueva de margen.

## Prueba

Separar p≤w=N^0.1 cuesta a lo sumo π(w) (cada p tiene a lo más un par ordenado por tamaño). Si q|N, en esta cuenta p=q, lo que cuesta ≤ω(N). Para los demás q, ponemos x_q=N/q, t=log q/L y cribamos la sucesión de primos q<ℓ<x_q mediante la condición de que N−qℓ no tenga divisores primos <w que no dividan qN. Todo p>w de interés sobrevive, sin usar una cota inferior de una criba. Para d de esa criba, la progresión de ℓ es ℓ≡Nq⁻¹ (mod d), en clase reducida; su término principal es (li(x_q)−li(q))/φ(d). Como q>w, el corte (d,q)=1 no cambia el producto local.

Elegimos D_q=x_q^(1/2)/(log x_q)^B. Por Bombieri–Vinogradov maximal para primos, el error tras sumar los pesos de la criba superior (|λ_d^+|≤1) es O_A(x_q/(log x_q)^A), para ambos extremos de ℓ. El teorema se aplica al máximo sobre las clases reducidas, así que no depende de cómo varíe Nq⁻¹ con q o con d. Sumando q, el error es ≪_A N L^(−A)∑_q1/q=o(XV_N(z)). Si se incluyen extremos por redondeo, sus errores también caben en BV maximal al definir los intervalos como diferencias exactas de conteos.

El parámetro es s_q=log D_q/log w=5(1−t)+o(1), dentro de (2,3); para la criba lineal superior F(s)=2e^γ/s ahí. La condición de dimensión uno y su constante superior son uniformes: quitar primos que dividen N sólo reduce los cocientes de productos respecto del producto de densidades en los primos impares. Mertens da, en esta escala,

    V_N(w) log w = (1+o(1)) V_N(z) log z.

La uniformidad se conserva al omitir los divisores de N entre w y z, pues su suma de recíprocos es O(L/w). Usando li(x_q)−li(q)≤li(x_q) obtenemos, para cada q, el principal superior

    (2e^γ+o(1)) α L · [x_q/log x_q] · V_N(z)/log D_q
      = (4αe^γ+o(1)) XV_N(z) / [q(1−t)^2].

La suma sobre q se convierte en la integral del enunciado mediante Mertens y sumación parcial (en la familia de primos q∤N basta usar todos los primos para una cota superior). En [0.49,0.5], t(1−t)^2 decrece hasta 1/8, así que el integrando es ≤8. Los errores excluidos al inicio son o(XV_N(z)); esto termina la prueba.

**Consecuencia de intervalo corto.** Se puede dejar δ_N→0 al menos a nivel cualitativo: para cada δ fijo pequeño, eventualmente la región con δ_N está contenida en la de δ. Tomar el limsup y luego δ→0 da o(XV_N(z)), sin afirmar un error numérico uniforme en δ. Por ejemplo, los pares con ℓ/q acotado y qℓ≥N/log^K N están en una banda δ_N=O_K(log log N/L). La parte qℓ<N/log^K N es o(XV_N(z)) para K>2 por unicidad de la factorización ordenada. Así, cualquier relación ℓ/q≤C fija aporta o(XV_N(z)).

**Alcance para el próximo cálculo.** Cuando se estime 𝒫₂^β, no hace falta controlar la zona casi diagonal sin un término de error: se puede separar a coste explícito. El resto, especialmente los primos q en bandas polinómicas alejadas de √N, todavía requiere una cota superior mucho más ajustada o una comparación firmada que use la primalidad de N−p. Esta cota de borde no elimina el testigo 47fb7bf para todo el problema.

**Entradas clásicas:** [Criba lineal, funciones F y f](https://arxiv.org/html/2109.02851#S2); [Bombieri–Vinogradov, Vaughan](https://personal.science.psu.edu/rcv4/Bombieri.pdf). Verificador minimísimo del coeficiente: 32(9/80)·1.782·10⁻⁴=0.00064152<0.000642, usando e^γ<1.782.
