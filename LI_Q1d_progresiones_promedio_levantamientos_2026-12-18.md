# Q1d: progresiones auxiliares sin pérdida de raíz del máximo común divisor

18 dic. 2026. Continuación de a0f040bd. Sea v=b+Qj, u≥1, c=−v⁻¹ mod u cuando v es unidad, t={Mc/u}. Defina g=(Q,u), n=u/g, h=(M,u), m=u/h y δ=(g,m). Si (b,g)>1 no hay unidades. En caso contrario, en un período de n valores de j, la fase se reparte entre las unidades x mod m que satisfacen x≡−(M/h)b⁻¹ (mod δ), cada una con multiplicidad φ(u)/φ(m.c.m.(g,m)). En efecto, inversión y multiplicación reducida imponen, respectivamente, una clase de c mod g y otra mod m; el CRT y la reducción sobreyectiva de unidades cuentan los levantamientos.

Ejemplo: u=12,Q=6,b=M=1 da las fases 5/12 y 11/12. El arco [1/2,3/4) queda vacío, aunque la malla no restringida contiene 7/12. Promediar con una densidad no coloreada puede cambiar el principal, no solo el error.

## Cota de modos no nulos

Sea L_t la norma Fourier ℓ¹ normalizada del peso objetivo en la malla m. Para un intervalo de J enteros j, al restar J/n veces la suma exacta de un período, el error es

    O(L_t √u τ(u) σ_{−1/2}(n) σ_{−1/2}(rad(g)) log(2n)).

Para n=1 es exactamente cero. La estimación evita el factor √g y vale uniforme en una sola clase b.

**Prueba.** Completar el intervalo residual en j mod n. El carácter a≠0 se traduce a e_u(A(v−b)) en la fibra v≡b mod g, con A(Q/g)≡a mod n. La indicatriz de la fibra da un promedio de g sumas K_u(A+ln,−Mk), 0≤l<g, para cada frecuencia objetivo k. Se aplica Weil–Estermann a cada suma, pero en lugar de maximizar el gcd de los levantamientos se promedia su raíz. Por CRT ese promedio factoriza. Localmente p^α∥u, p^β∥g, y n tiene exponente α−β. Si v_p(A)<α−β, la valuación no cambia. En caso contrario, tras dividir el levantamiento por p^(α−β), sus residuos recorren módulo p^β uniformemente. Su promedio local, dividido por p^((α−β)/2), es

    (1−1/p) Σ_{i=0}^{β−1} p^(−i/2) + p^(−β/2)
      = 1+p^(−1/2)−p^(−(β+1)/2).

Se incluye β=0. Así el promedio de √gcd(A+ln,u) queda acotado por √gcd(a,n)·σ_{−1/2}(rad g), y dominar el gcd triplo por ese gcd doble es válido. La norma Fourier de un intervalo, ponderada por √gcd(a,n) y sin el modo cero, es O(σ_{−1/2}(n)log(2n)), por la suma armónica sobre múltiplos de cada divisor. Esto da la cota.

Sumada en u∼A, el error es O(L_t,max A^(3/2)log²(2A)), sin un factor extra dependiente de Q. Para ello basta σ(n)σ(rad g)≤σ(u)², con σ=σ_{−1/2}, y Σ_{u≤X}τ(u)σ(u)²≪X log(2X). Al abrir σ², la serie resultante es Σ_{d,e}τ([d,e])/(√(de)[d,e])<∞: escriba d=rs,e=rt con (s,t)=1 y domine por el producto de series con exponentes 2,3/2,3/2. El tamaño de muestra aún se reduce al restringir la progresión: el error no promete un ahorro relativo si quedan pocos j. También queda presupuestar cuántas clases se suman, la malla coloreada y el ensamblaje firmado. No se cierra E₂.

Chequeo aritmético de la cota del promedio (8298 casos): para 2≤u≤100, g|u y 0≤a<u/g, enumerar l=0,…,g−1 y comparar el promedio de √gcd(a+l·u/g,u) con √gcd(a,u/g)∏_{p|g}(1+p^(−1/2)). Es control numérico auxiliar; la prueba del promedio es la factorización anterior.
