# Blanco de paridad mínimo (T1 confirmado) y por qué los amplificadores de primos pequeños no lo ven

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. **Encargo:** Dal: «Continúa, debemos encontrar esa solución».
**Pre-registro:** `notas/PREREG_20261220_blanco_paridad_minimo_claude_code.md` (sha256 dff2b2f2…), sellado antes de escribir el script.
**Scripts y salidas** (sha256 en ESTADO 43). Son LP de clases en coma flotante, [N], sin datos de primos:
- `numerico/d1_blanco_paridad_minimo_claude_code.py` → `numerico/resultados/20261220_d1_blanco_paridad_minimo_claude_code.txt`
- `numerico/d1_niveles_lichtman_por_test_claude_code.py` → `numerico/resultados/20261220_d1_niveles_lichtman_{ks_V1,ks_V2,ks_V3,rp_V2}_claude_code.txt`
  - Segundo pre-registro: `notas/PREREG_20261220_niveles_lichtman_por_test_claude_code.md`.
**Estado:** etiquetas en cada punto. **No se demuestra Goldbach. No hay ruptura de paridad.**

---

## 0. Resumen

1. **El blanco de paridad mínimo es el del Teorema T1 (ESTADO 18). Se confirma, no es nuevo [N].**
   - En el LP de T2 (ϑ = 1/2, BV, Chen y H_λ(s) en los 32 tests) el dual usa exactamente 11 filas de paridad:
     - la constante, con signo ≤ y y = 1/2;
     - los 10 tests de grado 1 de tipo A, con signo ≥ y y = 1/4.
   - Agregadas, son **una sola desigualdad unilateral** sobre Σ_p r_z(N−p)·λ(N−p)·½(1 − ρ(N−p)/2), donde ρ es el número de factores primos de tipo A. Es el funcional T₁ − ½T_ρ de T1.
   - Umbral: s* = 0,0017. En la familia ν_c excluye c > **0,0066**.
2. **Más información de tipo I en ϑ = 1/2 no ayuda [N].** Con los 64 monomios de Σhi < 1/2, G₀ y s* son idénticos a los de 32 tests.
   - Con H_λ(0) en los 64, el mínimo de Σμ·w_𝒯 es 0,56·Sh_𝒯, y H_½ pide 0,958. **H_½ no se sigue de la paridad en el nivel BV:** pide información de capas (P3 confirmada).
3. **Frontera nivel–paridad con todos los monomios [N, condicional a un EH(ϑ) que no está probado]:** ver §2. La tolerancia salta ×15 entre ϑ = 0,55 y 0,6. Con paridad exacta y nivel ≥ 0,8, H_½ queda implicada.
3b. **Con niveles PROBADOS por test (Lichtman, uniformes en a = N) el blanco de paridad se debilita unas 10 veces [N, condicional al Lema E.4(i) pendiente desde el 13-12]** (§2b).
   - Basta mejorar las cotas superiores de las fibras de Chen de un primo.
   - El blanco queda en **una sola desigualdad unilateral de Liouville** que tolera c ≤ **0,070** en ν_c, frente a 0,0066 con BV solo.
4. **Por qué ningún método moderno de ruptura de paridad da T1 [T trivial + P].**
   - El funcional de T1 vive entero en los n = N − p que son N^{9/80}-ásperos. Esos n caen **todos** en el conjunto excepcional de la identidad de Ramaré con la que amplifican Matomäki–Radziwiłł–Tao y Lü–Wang–Wu: allí no hay ningún primo del amplificador que dividir.
   - El ahorro o(1) sobre π(N) de esos métodos viene de la parte no áspera. La parte áspera, que es ≍ π(N)/log N, solo se acota trivialmente.
   - Es la razón estructural del salto «o(1) frente a ≈ 64·log N» de ESTADO 35 y 38.
5. **Corrección mía.** La identidad ω_λ(u) = −ρ(u−1)/u que usé en ESTADO 42 ya estaba en el proyecto como **Lema Ω′ (ESTADO 12, 13-12)**. En el informe a Dal la llamé «nueva», y no lo es. Lo nuevo de ESTADO 42 es su uso para las amplitudes por bloque.

## 1. El dual de T2 y la fila agregada [N]

| filas de paridad | G₀(s = 0)/XV | s* | c excluida en ν_c |
|---|---|---|---|
| ninguna | 0 | — | — |
| solo la constante, bilateral | 0 | 0 | — |
| constante + grado 1, bilateral | 0,001350 | 0,00170 | — |
| las 11 activas del dual | 0,001350 | 0,00170 | — |
| **una fila agregada unilateral** (Ψ = ½ − ¼·Σ_{t∈A} v_t) | **0,001350** | **0,00170** (norma Σ\|c\|S = 0,796) | **0,0066** |
| 64 monomios, H_λ bilateral | 0,001350 | 0,00170 | — |

- Holgura absoluta de la fila agregada: 0,00135·XV.
- Como escala común:
  - H_λ(s*) bilateral excluye c > 0,0017;
  - la fila agregada excluye c > 0,0066;
  - H_½ excluye c > 0,36, pero además pide capas.
- Por tanto, en la dirección de paridad, **el blanco agregado es unas 4 veces más tolerante que H_λ y unas 55 veces menos que H_½.** Ninguna de estas cifras es una «mejora» entre normas distintas: las tres se miden con el mismo c.
- **P1 falló en número:** usa 11 filas, no ≤ 6. Acertó en estructura: constante y grado 1 de tipos pequeños.
- **P2 se cumple:** c* = 0,0066 ≲ 0,01.

## 2. Frontera nivel–paridad con todos los monomios [N, condicional]

- **Supuesto:** nivel ϑ para **todos** los monomios de Σhi < ϑ, uniforme en el residuo a = N. Para ϑ > 1/2 + 1/1000 es una forma de EH que no está probada (Maynard III da solo 1/2 + 1/1000).

| ϑ | tests | G₀ sin paridad | G₀ con H_λ(0) | s* (= c* en ν_c) | s* con 32 tests (ESTADO 18) | mín Σμw_𝒯/Sh_𝒯 con H_λ(0) |
|---|---|---|---|---|---|---|
| 0,50 | 64 | 0 | 0,001350 | 0,0017 | 0,0017 | 0,5616 |
| 0,55 | 93 | 0 | 0,001552 | 0,0018 | 0,0017 | 0,6404 |
| 0,60 | 134 | 0 | 0,039589 | **0,0257** | 0,0017 | 0,7213 |
| 0,65 | 193 | 0 | 0,074611 | 0,0477 | ≈ 0,02 | 0,7893 |
| 0,70 | 265 | 0 | 0,110374 | 0,0928 | 0,042 | 0,8539 |
| 0,75 | 374 | 0 | 0,156122 | 0,1252 | 0,056 | 0,9292 |
| 0,80 | 521 | 0 | 0,175520 | 0,1427 (cota inferior: 20 LP sin terminar) | — | **0,9651** |
| 0,90 | 942 | 0 | 0,191935 | 0,1645 | — | 0,9880 |
| 1,00 | 1675 | 0 | fallo numérico | — | 0,067 | — |

- En ϑ = 0,8, 20 LP de la bisección agotaron su tope de tiempo y cuentan como «G no positivo». El valor de s* de esa fila es una cota inferior.
- En ϑ = 1, HiGHS falla sin llegar a una solución, ni con símplex dual ni con punto interior. Lo dejo sin resolver; no cambia la lectura.

**Lectura.**
1. **Sin paridad, G₀ = 0 en todos los niveles**, también con todos los monomios: ningún nivel de tipo I basta solo. Confirma ESTADO 18 con muchos más tests.
2. **Con todos los monomios, la paridad que hace falta se relaja mucho antes que con 32 tests.**
   - En ϑ = 0,6, s* pasa de 0,0017 a **0,0257** (×15).
   - En ϑ = 3/4, de 0,056 a 0,125.
   - Los 32 tests de T2 eran demasiado pocos por encima de 1/2. En 1/2 no: allí los monomios nuevos solo aportan cotas superiores flojas, porque f(s) = 0 cuando s ≤ 2, es decir Σhi ≥ 0,275.
3. **H_½ y H_λ se reconcilian con nivel alto.** Con paridad exacta y todos los monomios:
   - en ϑ = 0,8, el mínimo de Σμw_𝒯 es 0,9651·Sh_𝒯 ≥ 0,9577, así que **H_λ(0) + EH(0,8) ⇒ H_½** en el modelo;
   - en ϑ = 1/2 no (0,56): ahí H_½ pide información de capas que la paridad no da (ESTADO 41).
4. **La frontera útil está entre 0,55 y 0,6.** De 0,55 a 0,6, s* salta de 0,0018 a 0,0257 y G₀ multiplica por 25.
   - Un nivel uniforme en a = N de 0,6 para los monomios cortos haría el problema de paridad **15 veces más tolerante**. Sigue siendo paridad, pero con sesgo admisible del 2,6 % en vez del 0,17 %.
   - Ese nivel no existe hoy: solo Maynard III (1/2 + 1/1000) y los niveles estructurados de Lichtman para ciertas formas del módulo (ESTADO 6, uniformidad en a = N).
   - **Qué fija el salto:** el dual en ϑ = 0,6 usa sobre todo cotas superiores F de las fibras de un primo A0–A4 y cotas inferiores f de los pares A_i·A_j con Σhi ∈ [0,28; 0,36]. Eso lleva a §2b.

## 2b. Niveles PROBADOS por test: Lichtman (2309.08522, Prop. 6.6), uniformes en a = N [N, condicional a (H-caja)]

**Pre-registro:** `notas/PREREG_20261220_niveles_lichtman_por_test_claude_code.md` (0f8cf098…).
**Script:** `numerico/d1_niveles_lichtman_por_test_claude_code.py`. Reutiliza las definiciones de `d1_blanco_paridad_minimo_claude_code.py` y comprueba su sha256.

**Niveles.** Para un módulo cuyo mayor primo es N^t, Lichtman da nivel ϑ₁(t), uniforme en 0 < |a| < x^{1+ε}:
- ϑ₁(t) = (1+t)/2 para t ≤ (1−θ)/4;
- ϑ₁(t) = 1 − (θ+3t)/2 para t > (1−θ)/4;
- con θ = 7/32 (Kim–Sarnak, probado) o θ = 0 (Ramanujan–Petersson).

A cada test le asigno el **peor** ϑ₁ dentro del tipo de su mayor primo, nunca por debajo de 1/2. La constante se queda en 1/2. Por tipo, con θ = 7/32:

| A0 | A1 | A2 | A3 | A4 | A5 | A6–A9 |
|---|---|---|---|---|---|---|
| 0,556 | 0,565 | 0,575 | 0,585 | 0,576 | 0,538 | 1/2 |

**Variantes,** para separar lo casi probado de lo que pide un lema nuevo:
- **V2 (alcance exacto de la Prop. E.5 de la nota de Liouville §8.2):** solo cotas **superiores** de fibras de **un** primo, y solo con la barrera de soporte Q² < N^θ. Todo lo demás, a nivel 1/2. Es [T dado el Lema E.4(i)].
- **V3:** todos los tests con nivel de Lichtman, pero con soporte conservador: Q_max² < N^θ y Q·Q_max < N^θ.
- **V1:** todos los tests con nivel de Lichtman.

| variante | θ | G₀/G^g con H_λ(0) | s* (H_λ bilateral, 134 tests) | **una fila agregada:** c excluida en ν_c | holgura absoluta |
|---|---|---|---|---|---|
| solo BV (§1) | — | 0,0067 | 0,0017 | 0,0066 | 0,00135·XV |
| **V2** | 7/32 | **0,0723** | **0,0101** | **0,0702** | **0,0144·XV** |
| V3 | 7/32 | 0,0835 | 0,0130 | 0,0758 | 0,0165·XV |
| V1 | 7/32 | 0,0835 | 0,0130 | 0,0758 | 0,0165·XV |
| V2 | 0 | 0,1155 | 0,0163 | 0,1116 | 0,0229·XV |

**Lectura.**
1. **Basta mejorar las cotas superiores de las fibras de Chen de un primo (A0–A5)** con niveles de Lichtman: la paridad que hace falta se vuelve **unas 10,6 veces más débil**, de c ≤ 0,0066 a c ≤ 0,070.
   - Es la misma palanca que en el Teorema E′ (U₃^eff = 3,44) y en la ganancia neta de §9.9: el margen de Chen m₀ = 0,0027 es diminuto, y pequeñas mejoras de nivel en las fibras lo multiplican.
2. Las cotas inferiores de pares (V1, V3) añaden poco: de 0,0702 a 0,0758.
3. **Blanco resultante, una sola desigualdad unilateral:**

   Σ_{p<N} r_z(N−p)·λ(N−p)·Ψ(N−p) ≤ (T_Ψ + s·Σ|c_k|S_k)·XV, con s < 0,01005.

   - Ψ = 0,65 − 0,55·Σ_{t∈A0…A5} v_t − 0,475·v_{A6} − 0,40·(v_{A8} + v_{A9}) − … (más términos de grado 2–4 con pesos menores; lista completa en la salida).
   - En la familia ν_c excluye c > 0,0702. Su holgura absoluta es 0,0144·XV, ≈ 7 % de la masa esperada de Goldbach G^g·XV (con BV solo era ≈ 0,7 %).
4. **Resultado del pre-registro:**
   - L1: s* = 0,0130 está dentro de (0,0017; 0,0257), pero por encima de mi estimación 0,003–0,01, que era baja.
   - L2 se cumple: 0,0163 > 0,0101.
   - L3 se cumple: sin paridad, G₀ = 0.
5. **Lo que sigue condicional:**
   - el Lema E.4(i) ((H-caja), [L-pend]): que la prueba de la Prop. 6.6 de Lichtman 2023 da la estimación por cajas uniforme en a = N. Está pendiente desde el 13-12. **Lectura literal del 20-12 (HTML v1, §§5–6; §7 sin leer):**
     - (6.2) es ϑ_α(t) = min((1+t)/2, (1 − (3/2 − 2θ)t)/(1+θ), 1 − (αθ + 3t)/2). Con α = 1 coincide con la que uso en t ≤ 0,235: el término del medio no es activo.
     - (6.11): 𝐃_r^well(D) = {D₁⋯D_{m−1}D_m² < D para todo m}. En m = 1 es la barrera Q² < N^θ que ya impongo en V2 y V3.
     - (6.12) vale para λ̃^± (los dos signos), pero está escrita con «≪_{a,A,ε}», es decir **con a fijo**. Las estimaciones uniformes en 0 < |a| < x^{1+ε} son las Props. 3.1 y 5.2, y la función de nivel lleva el rango de a (término αθ).
     - La aplicación de Lichtman a Goldbach para cada N, con a = N, necesita esa uniformidad. Por eso es muy probable que la prueba la dé, **pero el enunciado no lo dice**. La grieta concreta es comprobar que la prueba de la Prop. 6.6 («igual que [25, Prop. 5.4] con la Prop. 6.1») hereda la uniformidad de la Prop. 5.2.
   - todo es modelo de clases [N], con la holgura 10⁻³ de T2. Para un teorema haría falta certificar el dual en aritmética exacta, como D1 (ESTADO 41) y T2 (LUMINA d0c6d8a);
   - **y la desigualdad de Liouville misma, que sigue siendo paridad.** Con holgura ≈ 7 % de G, el ahorro necesario sobre π(N) baja de ≈ 100·log N a ≈ 10·log N. Sigue siendo una potencia entera de log (§3).

## 3. Por qué el blanco vive donde la amplificación no llega: densidad logarítmica acotada [T + P]

**Hecho 1 [T, Mertens].** Si n < N es z-áspero con z = N^α y α = 9/80, la densidad logarítmica de sus posibles divisores primos es **acotada**:

Σ_{z ≤ p ≤ N} 1/p = log(1/α) + o(1) = log(80/9) + o(1) = **2,1848… + o(1)**.

Para enteros cualesquiera esa suma es log log N → ∞.

**Hecho 2 [T, trivial].** Si 𝒫 es un conjunto de primos < z y n es z-áspero, entonces ω_𝒫(n) = #{p ∈ 𝒫 : p | n} = 0.

**Cómo amplifican los métodos actuales [P, lectura de Q1–Q1d y de la literatura de ESTADO 30].** La identidad de Ramaré

f(n)·1_{ω_𝒫(n)≥1} = Σ_{p∈𝒫, pm=n} f(pm)/(ω_𝒫(m) + 1_{p∤m})

es la entrada común de Matomäki–Radziwiłł, MRT y Lü–Wang–Wu. Dos propiedades suyas chocan con los Hechos 1 y 2:
- El conjunto {n : ω_𝒫(n) = 0} se descarta de forma **trivial**, porque Π_{p∈𝒫}(1 − 1/p) es pequeño. Con 𝒫 de primos de tamaño exp(L^{a}), a < 1 (los 𝒫_i de LWW §5), **todos** los z-ásperos están en ese conjunto descartado: Hecho 2.
- El ahorro que se extrae es proporcional a la **densidad logarítmica** Σ_{p∈𝒫} 1/p, que en MR es ≍ log log N por usar rangos de primos pequeños. Si en cambio se toma 𝒫 en un rango diádico de primos de tamaño N^δ > z, el Hecho 2 ya no estorba, pero la densidad logarítmica cae a O(1/log N) y el ahorro se evapora.
- El techo absoluto para los z-ásperos es el Hecho 1: **2,1848**, es decir O(1), nunca log log N.

**Consecuencia [P].**
- Los funcionales de T1, H_λ, H_½ y la cola 𝔗 de ESTADO 42 son sumas sobre n = N − p **z-ásperos**, de masa XV ≍ π(N)/log N.
- Un teorema del tipo Σ_p λ(N−p) = o(π(N)), aun probado para cada N, no dice nada de esa parte: hace falta un ahorro ≫ log N sobre π(N). Es el «≈ 64·log N» de ESTADO 11 y 35, ahora con su razón estructural.
- Equivalentemente: hace falta un mecanismo de paridad para enteros con **≤ 8 factores primos, todos ≥ N^{9/80}**, donde la densidad logarítmica disponible es O(1).

**Confirmación en la literatura [L, lectura parcial: texto literal hasta §2, el resto por resumen].** Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815 (9-12-2026), método de determinantes de Lü–Wang–Wu con amplificador:
- **Teorema 1:** Σ_{n≤x} g(a₁n+b₁)f(a₂n+b₂) ≪ x·L^{−1/2+η}, uniformemente en f multiplicativa con |f| ≤ 1, si g es de tipo Möbius. Con los dos factores de tipo Möbius o Liouville, x·L^{−1+η}.
- **Teorema 3:** los primos se comparan con el modelo cribado Λ_w, con w ≤ exp(L^{1/2}), y error x·L^{−1/2+η}.
- **Prop. 4:** para métodos uniformes en f el error no puede ser o(x/L). En la comparación del Teorema 3 hay una f con discrepancia ≫ x(log L)/L. El autor lo llama «forma uniforme de la obstrucción de paridad».
- **Corolario 10:** controla primos con P⁻(p + ν) > Z₀ solo para log Z₀ ≤ L^{1/2−2η}. **Nosotros necesitamos log z = 0,1125·L.**
- **Teorema 7:** el ahorro es L^{−δ/2+η}, con Σ_{q≤x}F(q)/q = δ log L + O(1). En el soporte z-áspero del Hecho 1, esa suma es O(1), así que **δ = 0: ahorro nulo**. Es exactamente el Hecho 1.

**La herramienta que falta, cuantificada [P].**
- El margen de T1 es G ≥ ½(m₀ − Λ^g − 1,59·s)·XV, es decir ≈ 0,7 % de la masa esperada de Goldbach G^g·XV. Así que el insumo de paridad tiene que acertar con error ≲ 1 % de G(N) ≍ π(N)/log N. Respecto de la cota trivial π(N), eso es un ahorro de ≈ 100·log N.
- Lo mejor conocido, y con desplazamiento fijo:
  - (log)^{1/2−η} con un primo (Hughes, Teoremas 1 y 3; Lichtman);
  - (log)^{1−η} para dos factores de Liouville sobre enteros, sin primos (Hughes, Teorema 1).
- Para métodos uniformes en f hay un techo demostrado ≈ log/log log (Prop. 4).
- **Lo que haría falta:** un método **específico de λ (no uniforme en f)**, con un factor primo y con desplazamiento N ≍ x, uniforme en N, que ahorre **más que una potencia entera de log**. No existe ni con desplazamiento fijo.

**Matiz (obstáculo de un método ≠ condición necesaria).**
- No afirmo que ningún método pueda dar T1. Afirmo que los mecanismos cuyo ahorro escala con la densidad logarítmica de los primos amplificados no pueden, por el Hecho 1.
- El ahorro (log)^{1/2−ε} de Lichtman queda por debajo de log N y además es de desplazamiento fijo. No he verificado si su mecanismo es de este tipo [L-pend].
- Una comprobación numérica no tiene sentido a escalas computables: con N = 2·10⁶, z ≈ 5,1 y exp(√log N) ≈ 45, así que el régimen asintótico ni siquiera ha empezado. Lo comprobé y es un artefacto; no lo uso como evidencia.

## 4. Dónde tendría que estar el mecanismo [P]

Los objetos que ven λ en todos los enteros, ásperos incluidos, son de tipo algebraico, no multiplicativo:
- **Géneros y grupos de clases (ESTADO 27).** λ(N−p) = (−1)^{rk₂ Cl(D)}·s(n mod 4) para N − p libre de cuadrados. Vale igual en los ásperos, pero promediar el 2-rango sobre p **es** el problema de paridad. El 4-rango (Rédei, ESTADO 40) es ciego a la primalidad.
- **F_q[t] (Pellet, ESTADO 39).** μ(f) se lee del discriminante para **todo** f, áspero o no. Por eso allí la paridad cae.
  - En ℤ no hay análogo conocido: el discriminante del polinomio de dígitos falla por los acarreos (ESTADO 27).
- **Pista de Gross–Zagier (ESTADO 27–28), pendiente desde el 15-12.** Los módulos singulares J(−4p, −4(N−p)) ligan una ecuación aditiva a la reducción supersingular. Es el único candidato del proyecto que todavía no se ha medido.

## 5. Estado

- **[N]:** §§1, 2 y 2b (LP de clases en coma flotante).
- **[T]:** los Hechos 1 y 2 de §3.
- **[L, lectura parcial]:** Hughes 2612.15815.
- **[P]:** la lectura de los amplificadores y la consecuencia de §3; los candidatos de §4.
- **Condicional:**
  - el Lema E.4(i) de Lichtman ((H-caja), [L-pend]) para §2b;
  - un EH(ϑ) no probado para §2 con ϑ > 1/2 + 1/1000.
- **[H]:** la desigualdad de Liouville agregada sigue sin demostrar: s < 0,0017 con BV, o s < 0,01005 (c ≤ 0,070) con los niveles de Lichtman en las fibras. Es la entrada de paridad.
- **No se demuestra Goldbach. No hay ruptura de paridad.**

## 6. Siguiente

1. **Lema E.4(i), de [L-pend] a [L]:** extraer de la prueba de la Prop. 6.6 de Lichtman 2023 la estimación por cajas uniforme en a = N, línea a línea. Es lo único que separa §2b de un enunciado incondicional en el lado del nivel. No toca la paridad.
2. **Certificar el dual de V2 en aritmética exacta**, como D1 (ESTADO 41). Daría un **Teorema T1′**: BV + Chen + Lema E.4(i) + una desigualdad de Liouville con tolerancia c ≤ 0,07 ⇒ Goldbach para N grande.
3. **El insumo de paridad** sigue fuera del alcance de los métodos conocidos (§3). Los candidatos estructurales son los de §4.
