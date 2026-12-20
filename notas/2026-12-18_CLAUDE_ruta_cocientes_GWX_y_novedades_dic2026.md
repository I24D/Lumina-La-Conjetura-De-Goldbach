# Novedades de nov.–dic. 2026 y la «ruta de cocientes» (Gou–Wang–Xu): Goldbach ⇐ GRH + una conjetura de cocientes; bajo GRH sola falta exactamente un factor N^η

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [L] (literatura, leída por resumen o pasajes), [P] (mi Prop. R1), [H] (lecturas estratégicas).
**Encargo:** Dal: «usa lo que necesites usar. Investiga en lo más profundo de internet si es necesario… necesito que me ayudes a resolver a Goldbach».
**Método:** índice de artículos de Firecrawl (arXiv, desde 2026-06-01, orden por fecha), lectura de pasajes de arXiv:2611.18825 y dos búsquedas web de prensa y anuncios. El contenido externo se trató como datos.
**Sin pre-registro:** es una revisión bibliográfica y una cuenta de órdenes de magnitud, sin experimentos.

**No se demuestra Goldbach. No es ruptura de paridad.** Ninguna fuente creíble afirma una demostración de Goldbach sobre ℤ a fecha de hoy.

---

## 1. Novedades no registradas en el proyecto [L]

| Referencia | Qué dice (según el resumen) | Relevancia |
|---|---|---|
| **Gou–Wang–Xu, arXiv:2611.18825 (13-11-2026)** | Asintótica de Goldbach con error de potencia **suponiendo GRH y una conjetura de cocientes** (Ratios Conjecture) para las funciones L de Dirichlet primitivas, 2/2. **Basta cualquier ω_D > 0 fijo.** Sobre F_q[t]: Goldbach y pares de primos **incondicionales** para q impar fijo grande, incluidos cuerpos primos. Citan además a Lee, que anuncia primos gemelos bajo la conjetura de cocientes de ζ. | **Alta**: es la reducción condicional más limpia que existe. Ver §2. |
| Li–Shen, arXiv:2612.02559 (1-12-2026) | Chen global: **todo par N ≥ 4** es p + P₂. | Estado del arte (1+2), ahora sin umbral. |
| Guo–Li–Luo–Shen–Yan, arXiv:2612.04463 (2-12-2026) | **(1 + 1,699998)** para N grande, con umbral explícito N₀ = E₇(14000). (1 + 1,9996) para todo N ≥ 4. | Récord de la métrica (1+α): N = p + rq con r ≤ q^{α−1}. |
| Wang–Zhu–Song, arXiv:2612.04863 (3-12-2026) | (1 + 1,745928), verificado en Lean relativo a resultados establecidos. | Superado por la fila anterior. |
| Lichtman, anuncio en X y GitHub (13-12-2026) | Prueba **alternativa** de 6 páginas de Goldbach y primos gemelos **sobre F_q[t]**, resultado ya conocido (Sawin–Shusterman). Hecha con ayuda de modelos de IA; sin arbitrar. | Solo polinomios. **No leí la fuente primaria**: [L-pend]. |
| Ebadi, arXiv:2612.25640 (15-12-2026) | Afirma demostrar los primos gemelos. | Sin arbitrar; el propio resumen «refuta» su criterio en un modelo de paridad. **No se usa.** |
| Ding–Li–Zhang 2612.11137; Caolin 2611.29521 | Conjetura de Ruzsa sobre complementos aditivos de los primos; Goldbach para funciones multiplicativas aleatorias. | Tangenciales. |

**Sobre la métrica (1+α).** Bajar α de 2 hacia 1 es progreso medible: hemos pasado de 2 a 1,70 en diciembre. Pero **α → 1⁺ no da Goldbach** [H]. Con α > 1 se admite N − p = rq con r primo pequeño, que tiene dos factores, y la paridad no impide detectar eso. Goldbach exige r = 1.

---

## 2. La ruta de cocientes (GWX) frente a nuestro proyecto

### 2.1 Enunciado [L]

**Hipótesis 1.1 de GWX, RC_D(ω_D).** Existen η₀ > 0 y B ≥ 0 tales que, para todo η fijo en (0, η₀) y todo ε > 0,

Σ*_{χ mód q} L(a,χ)L(b,χ̄) / (L(s,χ)L(t,χ̄)) = ℳ_q(a,b;s,t) + O(q^{1−ω_D+ε}(1+T)^B),

uniformemente en todo conductor q > 1 (también compuesto), con Re a = Re b = ½, Re s = Re t = ½ + η y T = máx |Im| ≤ 100 log(2q). **El ahorro ω_D no depende de η.** ℳ_q es el término principal de la receta de Conrey–Farmer–Zirnbauer, incluidos los términos «intercambiados».

**Teorema 1.1 de GWX.** GRH + RC_D(ω_D) ⇒ Σ_{m+n=N} Λ(m)Λ(n) = 𝔖(N)N + O(N^{1−ω_D+ε}).

**Mecanismo.**
- 1_{N | m+n} = φ(N)^{−1} Σ_χ χ(−1)χ(m)χ̄(n).
- Un peso w con w(1) = 1 y w(k) = 0 para k ≥ 2 aísla m + n = N.
- El producto de derivadas logarítmicas se obtiene derivando los cocientes.
- El factor χ(−1) se recupera de dos promedios sin torcer, vía la ecuación funcional.
- La serie singular sale de la suma sobre conductores primitivos.

**Con la GRH de Alpöge–Claude ([T-Lean]* en el proyecto, con la disidencia anotada en `investigacion-estado-arte-dic2026-claude-code.md` §1.1), lo único que falta en esta ruta es RC_D(ω) para algún ω > 0.**

### 2.2 Proposición R1 [P]: dónde se queda corta GRH

Sea S(s₁,s₂) := Σ_{χ mód N} χ(−1) (L′/L)(s₁,χ) (L′/L)(s₂,χ̄), con Re s_i = ½ + η, 0 < η < ¼ y |Im s_i| ≤ T.

**(a) Bajo GRH:** S(s₁,s₂) ≪_η N^{1−η} (log N(2+T))³ (1+T).

**(b) Escala del término principal:** la parte de S que produce el término principal de Goldbach tiene tamaño ≍ φ(N)·N^{−2η}.

**(c) Consecuencia:** por esta vía, Goldbach exige controlar S con error o(N^{1−2η}), es decir ω > 2η. GRH, vía truncación, da ω = η. **Falta un factor N^η para cada η.** RC_D con ω independiente de η lo cubre: basta tomar η < ω/2. Por eso GWX necesitan precisamente esa independencia.

**Esbozo de (a).** Fijo X = N/2 − 1 y P_X(s,χ) := Σ_{n≤X} Λ(n)χ(n)n^{−s}.
1. **Cola, χ ≠ χ₀.** GRH da Σ_{n≤y} Λ(n)χ(n) ≪ y^{½} log²(Ny) (para χ imprimitivo hay una corrección ≪ ω(N) log y). Por sumación parcial, (L′/L)(s,χ) = −P_X(s,χ) + O((1+T) X^{−η} log²(NX)/η).
2. **Tamaño puntual.** |L′/L(s,χ)| ≪ log(N(2+T))/η: es (2.21) de GWX con σ − β = η.
3. **Ortogonalidad.** Σ_{todo χ} χ(−1) P_X(s₁,χ) P_X(s₂,χ̄) = φ(N) Σ_{n+m ≡ 0 (N), n,m ≤ X} Λ(n)Λ(m) n^{−s₁}m^{−s₂} = **0**, porque 2 ≤ n + m ≤ 2X < N. La diagonal torcida por paridad se anula exactamente por debajo de N/2.
4. **El carácter principal**, aparte:
   - |P_X(s,χ₀)| ≪ X^{½−η}/|1 − s| + log N (PNT con RH);
   - |L′/L(s,χ₀)| ≪ log N (RH más los factores de Euler de p | N).
   - Su contribución es ≪ N^{1−2η} + log²N.
5. **Suma.** Sumando la cola sobre φ(N) caracteres sale φ(N)·N^{−η}·log³/η², y de ahí (a). ∎

**Esbozo de (b).**
- En la recta Re = ½ + η, |N^{s₁+s₂}| = N^{1+2η}.
- La aportación al conteo es φ(N)^{−1}·N^{1+2η}·|S_princ|, y tiene que ser ≍ N𝔖(N). Eso fuerza |S_princ| ≍ φ(N)N^{−2η}.
- Coherente con 4: la masa vive en n o m > N/2, justo donde la truncación no ve nada.
- Coherente también con el factor (q/π)^{½−s} de los términos intercambiados de ℳ_q: dos de ellos dan q^{−2η}.

**Qué significa [H].**
- Para que la cola truncada baje de q^{−2η} hace falta una longitud X > q^{2+δ}.
- Pero por encima de X ≈ q, la parte no diagonal n ≡ −m (mód q) **es** información de tipo Goldbach. Más allá de lo que da GRH, RC_D no aporta nada gratis: en la familia mód N tiene la fuerza de Goldbach.
- Sobre F_q[t], Sawin obtiene esa información por geometría (cohomología étale, cancelación de raíz cuadrada para funciones de factorización). **Sobre ℤ no hay análogo conocido.**
- Cuando η ≍ 1/log N, la pérdida (a) frente a (b) deja de ser una potencia de N y pasa a ser una potencia de log N. Es el mismo tipo de hueco logarítmico que el de la Tarea 3 (criba) y que el techo ≍ log²X de los métodos de segundo momento (`investigacion-estado-arte-dic2026-claude-code.md`). Lo tomo como coincidencia heurística, **no** como teorema.

### 2.3 Diccionario con ceros [H], [L-pend]

Bajo GRH, el término de error de Goldbach por esta vía es una doble suma sobre ceros de L(s,χ), χ mód N, torcida por χ(−1). En densidades de n niveles es una correlación de 2 niveles con soporte de Fourier en el **borde** (1, 1), soporte total 2. Lo que recuerdo, sin releer las fuentes:
- **Un solo módulo:** soporte total < 2 (Hughes–Rudnick, comportamiento gaussiano simulado).
- **Más allá de 2 (1 nivel):** solo promediando en el módulo, con primos en progresiones de nivel > ½ (Drappeau–Pratt–Radziwiłł).

Goldbach para N individual está justo en el borde y con un solo módulo. Es la misma frontera de siempre, ahora en el lenguaje de ceros: **uniformidad individual en N**.

---

## 3. Consecuencias para el proyecto [H]

1. **E₁ (Prop. Q1c′).** Era condicional a QRH, y GRH ⇒ QRH. Con la GRH [T-Lean]* queda condicional solo a esa prueba. E₂ sigue abierto (Q1d, ESTADO 37).
2. **Ruta S (criba y paridad, la nuestra).** Aunque cerremos E₁ y E₂, se obtiene Σλ(N−p) = o(π(N)). El hueco de la Tarea 3 sigue: ahorro de log con exponente 1, cuando Lichtman da ½ y solo para desplazamiento fijo.
3. **Ruta R (cocientes, GWX).** Ya existe la reducción completa: Goldbach ⇐ GRH + RC_D(ω). El hueco cuantificado (R1) es ω > 2η, frente a ω = η que da GRH. Sobre F_q[t] está cerrado por geometría; sobre ℤ hace falta una idea nueva.
4. **Las dos rutas chocan con lo mismo:** información de correlación binaria individual en N, más allá de la raíz cuadrada. Hoy no hay herramienta para eso.

## 4. Siguientes pasos posibles

- **R-a.** Leer GWX §3 entero y escribir qué caso **mínimo** de RC_D usa Goldbach: qué desplazamientos, qué términos intercambiados, si basta un ω pequeño solo cerca de u = v = 0. Un enunciado más débil sería un objetivo más pequeño.
- **R-b.** Leer Sawin 2024 y GWX §7 para identificar la **propiedad exacta** de F_q[t] que da RC_D y preguntar si tiene un sustituto sobre ℤ. Candidatos: la fórmula de Pellet (μ como carácter del discriminante), en paralelo con nuestra H-Puente (paridad = Cl(ℚ(√−(N−p)))[2]).
- **S-a.** Seguir con Q1e (LWW §§4.5–4.7, positividad de (4.124)) para cerrar E₂.
- **No recomiendo** perseguir α → 1 en (1+α): no cruza la paridad.

## 5. Fuentes

- Gou, Wang, Xu, *Landau's problems through ratios of L-functions*, https://arxiv.org/abs/2611.18825
- Li, Shen, *The global 1+2 Goldbach conjecture*, https://arxiv.org/abs/2612.02559
- Guo, Li, Luo, Shen, Yan, *An explicit threshold for (1+1.70)…*, https://arxiv.org/abs/2612.04463
- Wang, Zhu, Song, *The (1+1.745928) bound…*, https://arxiv.org/abs/2612.04863
- Lichtman, anuncio: https://x.com/jdlichtman/status/2131998035693674899 ; verificación de prensa: https://theindependentai.com/news/2026-12-14/ai-twin-prime-goldbach-polynomial-proof
- Sawin, Shusterman, *On the Chowla and twin primes conjectures over F_q[T]*, https://arxiv.org/abs/1808.04001
- Ebadi, https://arxiv.org/abs/2612.25640 (no usado)
