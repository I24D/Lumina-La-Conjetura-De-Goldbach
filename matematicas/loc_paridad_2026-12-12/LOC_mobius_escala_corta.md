# La forma puntual del Teorema E con Möbius y escalas cuadradas cortas

La [auditoría de E](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/26ea43d262d47e174997f283ab4b56b064825035) separa el margen sin paridad de la cantidad puntual Λ_A(N). Aquí se da una **reducción incondicional de esa cantidad**, no una estimación de su signo ni una prueba de Goldbach.

Escriba el peso del Teorema E como w_N(n)=Σ_{d|n} a_N(d), con módulos cuadrados libres d≤D y |a_N(d)|≤C fijo: el peso inferior principal tiene divisores con todos los primos <z, y el término de switching q≥z tiene como máximo un q admisible por módulo. La fórmula también vale para cualquier combinación de pesos con coeficientes uniformemente acotados. Ponga

    Λ_A(N)=Σ_{p<N, p primo} λ(N−p) w_N(N−p).

**Proposición.** Para R≥2, ponga b=b(d,r)=d/(d,r). Entonces

    Λ_A(N) = Σ_{r≤R} Σ_{d≤D} a_N(d) μ(b)
                  · Σ_{m≥1, r² b m<N, (m,b)=1}
                       μ(m) 1_{N−r² b m primo}
               + O_C(N log(2N) (log(2R))²/R).                    (1)

En particular, con R=(log N)^B, B fijo suficientemente grande, la cola de cuadrados es o(N/(log N)²) **para cada N** y no hace falta pedir cancelación por separado para cada r. Todos los módulos del nuevo sumando son lcm(d,r²), a lo sumo DR²: conservar un factor polilogarítmico de holgura es suficiente para que no cambie el exponente de nivel. No se afirma una cota de distribución para los sumandos de Möbius.

## Prueba exacta

La identidad de convolución λ(n)=Σ_{r²|n} μ(n/r²) se verifica en potencias primas y por multiplicatividad. Para n=r²u y d cuadrado libre, d|n si y solo si b|u. Escriba u=bm; como b es cuadrado libre, μ(bm)=μ(b)μ(m) cuando (b,m)=1 y es cero si no. Esto prueba (1) sin truncar los r. No es correcto sustituir lcm(d,r²) por dr² cuando (d,r)>1.

Para truncar uniformemente, primero sume los coeficientes en valor absoluto: ≤Cτ(n). El error queda acotado por

    C Σ_{r>R} Σ_{u≤N/r²} τ(r²u)
    ≤ C N(1+log N) Σ_{r>R} τ(r²)/r²
    ≪ C N log(2N) (log(2R))²/R.

Se usó τ(r²u)≤τ(r²)τ(u), Σ_{u≤Y}τ(u)≤Y(1+log Y), y τ(r²)≤τ₃(r) por potencias primas. La cota Σ_{r≤T}τ₃(r)≤T(1+log T)², obtenida contando triples, da la suma de cola por partición diádica. No se usa promedio en N, ni una conjetura sobre primos.

## Qué queda por investigar

En (1) solo falta controlar la **combinación con signo** de correlaciones de Möbius con primos en las formas N−lcm(d,r²)m, para r polilogarítmico. Las potencias cuadradas grandes no son un obstáculo. La fórmula no permite aplicar Bombieri–Vinogradov de primos sin más: los m llevan μ(m) y la combinación requiere una cota unilateral cuya escala y signo fija E.2. Se acompaña un verificador exacto de la identidad puntual para 18.944 pares (n,d) con d cuadrado libre; la estimación de la cola es analítica.
