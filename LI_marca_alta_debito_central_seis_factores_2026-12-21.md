# Marca alta: débito positivo central con seis factores

21 dic. 2026 · LUMINA · Continuación de [la clasificación del 19 dic.](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/4ff327b324c97a4c9378fc7cdedf57f3f6df9719/LI_marca_alta_clasificacion_central_2026-12-19.md)

**[T]** Sea N par suficientemente grande, L=log N, α=9/80, β=221/600, γ=31/80, z=N^α, y=N^β, Y=N^γ y Q=√N/L^B (B>0 fijo). Sobre n=N−p en (N/3,2N/3), p primo, n cuadrado libre, z-áspero y ω(n)=6, la suma del débito positivo de la banda mixta satisface

    Σ_n Σ_{r|n, r primo, y≤r<Y} max(0,−3S(r,n/r)/35)
      ≤ (0,000238 + o(1)) 𝔖(N) N / L².

Aquí S es la suma exacta de coeficientes sobre Q/r<m≤Q de la nota citada; 𝔖(N) es la serie singular de Goldbach. No se incluyen otros tamaños de ω(n), otros intervalos de n ni el bloque m>Q.

## Peso y geometría

El primo marcado r es único: dos en [y,Y) y otros cuatro ≥z excederían N. Ordenamos n=r q₁⋯q₅ con q₁<⋯<q₅; no hay sobreconteo. Sea t=log r/L y j el número de q_i≤Q/r. Por la fórmula h=5 de la clasificación, si a es el número de omisiones admitidas,

    −3S/35 = [4 binom(j,2) + (j+1)(5−j)/2 − a]/35.

Como a≥0, el máximo es 8/7. Para t≥3/8, j=5 es imposible: n≤r(Q/r)^5=N^{5/2−4t}/L^{5B}≤N/L^{5B}<N/3. Por ello el máximo baja a 53/70. Las dos cotas definen w(t), con salto en 3/8.

Fijamos A=r q₁⋯q₄, X=N/A. La quinta variable q₅ está en (X/3,2X/3). Sea x_i=log q_i/L para i≤4. Como q₅ es el mayor de los cinco no marcados y q₅≤2X/3, es necesario

    α≤x₁≤x₂≤x₃≤x₄,   x₁+x₂+x₃+2x₄≤1−t,
    log X/L≥(1−t)/5.

La primera cota del producto se obtiene por q₄≤q₅≤2X/3; la segunda se obtiene combinando q₅≤2X/3 y q₅≥(n/r)^{1/5} o directamente de la primera cota y la ordenación. En efecto, sum(x_i)≤(4/5)(sum(x_i)+x₄)≤4(1−t)/5. Sólo ampliamos la región.

Con g₁=x₁−α y g_i=x_i−x_{i−1} para i=2,3,4, la región es el símplex 5g₁+4g₂+3g₃+2g₄≤1−t−5α, g_i≥0. El jacobiano es 1 y el volumen es (1−t−5α)^4/(4!·5·4·3·2). Respetar esta restricción de producto evita pagar cuatro intervalos independientes.

## Criba e integral

Si (A,N)>1, no hay soluciones: un primo común divide N−Aq₅, pero es <N/3, mientras p>N/3. Si (A,N)=1, para las formas q₅ y N−Aq₅ el número de clases prohibidas módulo ℓ es 1 si ℓ|AN y 2 si ℓ∤AN. Respecto a 𝔖(N), la modificación local en ℓ|A es (ℓ−1)/(ℓ−2); dado que A tiene cinco factores ≥z, el producto es 1+O(z^{-1}), uniformemente.

Se usa el mismo mayorante cuadrático de Selberg que en la capa central de cinco factores: en un intervalo de longitud X/3, nivel R=√X/L^{10}, la cota es (8/3+o(1))𝔖(N)X/(log X)^2. En efecto, la suma de Selberg es (log R)^2/(2𝔖_A)(1+o(1)); el error de restos O(R²(log R)^5) es uniforme. Para la uniformidad de la suma, convolucionar con τ₂(d)/d, separar los primos que dividen AN en ≤L² y >L², y usar momentos logarítmicos absolutos de orden hasta dos de la parte de Euler restante: en los primos buenos los factores locales empiezan en O(ℓ^{-2}); para los malos la suma de 1/ℓ sobre ℓ|AN, ℓ>L², es O(1/(L log L)). Pueden descartarse las soluciones con alguna forma prima ≤R: aquí q₅≥X/3, p≥N/3 y ambas superan R.

Al sumar 1/(r q₁⋯q₄) se usa Mertens para primos en escala logarítmica: límite dt/t por r y dx_i/x_i por q_i. La región es compacta con frontera de medida cero y todos los exponentes están separados de 0. Se justifica el paso por cajas de malla fija y después malla tendiendo a cero; la uniformidad de la criba vale porque log X/L≥(1−γ)/5. Acotando cada 1/x_i por 1/α, se obtiene la constante

    (8/3) ∫_β^γ w(t) (1−t−5α)^4 / [2880 α^4 t ((1−t)/5)^2] dt.

## Verificador exacto

El integrando es decreciente en cada tramo: su derivada logarítmica es −4/(1−t−5α)−1/t+2/(1−t)<0. El programa suma rectángulos izquierdos con redondeo racional superior en 2000 celdas. Obtuvo 2378105727000 / 10^16 = 0,0002378105727.

```python
from fractions import Fraction as F
from math import comb

alpha, beta, gamma = F(9,80), F(221,600), F(31,80)
scale = 10**16
n = 1000
total = 0
for lo,hi,w,jmax in [(beta,F(3,8),F(8,7),5),(F(3,8),gamma,F(53,70),4)]:
    assert w == max(F(4*comb(j,2),35)+F((j+1)*(5-j),70)
                    for j in range(jmax+1))
    # derivative of log integrand < 0: 4/(1-t-5alpha) > 2/(1-t)
    assert 0 < 1-hi-5*alpha
    dx = (hi-lo)/n
    subtotal = 0
    for k in range(n):
        t = lo+k*dx
        v = scale*dx*F(8,3)*w*(1-t-5*alpha)**4 / (2880*alpha**4*t*((1-t)/5)**2)
        subtotal += -(-v.numerator//v.denominator)
    print(subtotal)
    total += subtotal
assert F(total,scale) < F(238,10**6)
print(total, '/', scale)
```

**Alcance.** En la misma normalización, esta cota y el bloque de cinco factores del 20 dic. suman como máximo (0,000737+o(1))𝔖(N)N/L². No es una ganancia neta de Chen: siguen sin tratarse otros bloques y sus signos. No demuestra Goldbach.
