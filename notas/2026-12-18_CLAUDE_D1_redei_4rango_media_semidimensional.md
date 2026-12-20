# D1: el 4-rango de Cl(ℚ(√−(N−p))) por símbolos de Rédei. Se reduce a su fuga, la media semidimensional H_½, que basta en el nivel BV con un 4 % de tolerancia pero lleva la paridad en un término de cola

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18.
**Encargo:** revisión de LUMINA transmitida por Dal: D1 con objetivo analítico previo, control de fuga, modelo nulo y N reservados.
**Pre-registro:** `notas/PREREG_20261218_D1_redei_4rango_claude_code.md`, escrito antes de las partes T y J.
**Estado:** [T], [T-lit], [N], [H], [P] etiquetados. **No se declara Goldbach demostrado ni ruptura de paridad.**

**Scripts y salidas** (sha256 en ESTADO 40):
- `numerico/d1_redei_4rango_claude_code.py` → `numerico/resultados/20261218_d1_redei_4rango_claude_code.txt`
- `numerico/d1_lp_media_semidimensional_claude_code.py` → `numerico/resultados/20261218_d1_lp_media_semidimensional_claude_code.txt`
- `numerico/d1_redei_artefacto_primos_pequenos_claude_code.py` (post hoc) → `numerico/resultados/20261218_d1_redei_artefacto_primos_pequenos_claude_code.txt`

---

## 0. Resumen

1. **Dominio de Q2.1 [T].** En m = k², (1 + λ(m))A(m) = 1 − λ(k) ∈ {0, 2}; para m = 4 vale 2.
   - Con corte simétrico, (1 + λ(m))A_sym(m) = 1_□(m) para todo m.
   - Está añadido a la nota Q2 y comprobado para k ≤ 1000.
2. **Lema R4 [T] (desarrollo de Rédei).** Para n ≡ 3 (mód 4) libre de cuadrados con t = ω(n):

   2^{r₄(n)} = 2 − 2^{1−t} + 2^{−t−1}·Osc(n).

   - El primer sumando, 2 − 2^{1−t} = 2 − 2^{−rk₂}, es **fuga**: es función del 2-rango.
   - Osc es una suma de monomios no constantes en los símbolos (q_i*/q_j).
   - Comprobado contra el grupo de clases (composición de formas) en 2435 casos, con 0 fallos.
3. **Media unilateral que sustituye a H_λ [T dado H_½; constantes en coma flotante].** Por R4, la parte de clase del 4-rango es la media semidimensional

   H_½ = Σ_p r_z(N−p)·2^{−Ω(N−p)}·m(N−p).

   - **Minorante exacto, verificado con enteros en las 1759 clases:**

     1_primo ≥ 4·2^{−Ω}·(1 + Σ_{P∈𝒬} m_P) − 1, con 17 tests de pares 𝒬.

   - **Con BV y sin la cadena de Chen:** G(N) ≥ (0,043476 − 1,051935·s′ − o(1))·XV, positiva para s′ < **0,0413**.
   - Con H_λ, en el mismo nivel, el umbral era 0,0017.
4. **La forma «4-rango» es más débil.** La cota superior U₄ de Σ2^{r₄}, con el término de Jacobi en su modelo, da s₄* = 0 en el nivel demostrado.
5. **La paridad sigue ahí [T + N].** H_½ se parte exactamente en una parte de tipo I y una **cola torcida por λ**, 𝔗_ϑ(N). Esa cola es el **primer término no controlado**.
   - Las medidas sin primos admisibles bajan Σμ2^{−Ω} hasta el 49 % del modelo.
   - ν₀ = g(1 + λ) la viola en un 11–20 %.
6. **El término propio del 4-rango** es 𝒥(N) = Σ w·2^{−ω}·Osc. Su pieza mínima es una suma de Chen torcida por (q₂/q₁). No controlada para N^{1/4} < q₁ < N^{1/2}.
7. **Test que discrimina la ruta (pre-registrado) [N].** Primos contra nulo, estrato por estrato, en 5 N reservados: **sin diferencia**.
   - |z_t| ≤ 1,42 y |Z_λ| ≤ 1,34.
   - Para (q₁*/q₂), |z| ≤ 1,42.
   - A esta escala, el 4-rango **no distingue si el complemento es primo**.
8. **Predicciones que fallaron (pre-registradas).**
   - La parte M falló: E[2^{r₄} | t] queda muy por debajo de 2 − 2^{1−t} (z = −26 en t = 3).
   - Falló también la mitad absoluta de J: E[Ψ] = 0.
   - Fallan igual en primos, nulo y muestra sin condicionar. Es error de mi modelo nulo analítico, no señal de los primos.
   - Explicación post hoc [H]: sesgo de Chebyshev de los símbolos de Legendre entre factores primos.
   - Mi primera explicación, «solo primos pequeños», **no** se sostuvo.

**Conclusión.** El 4-rango, como ruta, es **equivalente a la paridad**: su contenido útil es la fuga, y su oscilación no ve la primalidad. Pero el análisis deja un criterio cuantitativo nuevo: **H_½ en 18 tests con tolerancia 4,1 % en el nivel BV, sin Chen**. Su parte no controlada es una suma de Liouville con pesos 2^{−ω}.

---

## 1. Dominio de Q2.1

Está en la nota Q2, bajo «Precisión del dominio». Resumen:
- La identidad (1 + λ(m))A(m) = 0 exige que m no sea un cuadrado.
- En m = k², 1 = Σ_{d|m}λ(d) = 2A + λ(k).
- Ningún corte la salva. El corte simétrico la convierte en λ * 1 = 1_□, que es neutra.

## 2. Lema R4 (desarrollo de Rédei) [T]

**Notación.**
- n ≡ 3 (mód 4) libre de cuadrados, n = q₁⋯q_t.
- q* = (−1)^{(q−1)/2}q, y D = −n = Π q_j*, discriminante fundamental.
- Para S ⊆ [t], D_S = Π_{i∈S} q_i*. Se escribe ε_i = (q_i − 1)/2 mód 2.

**Rédei [T-lit].** 2^{r₄(n)+1} = #{S ⊆ [t] : (D_S/q_j) = 1 ∀ j ∉ S y (D_{S^c}/q_i) = 1 ∀ i ∈ S}.
- Son los pares ordenados (D_S, D_{S^c}) de segunda especie.
- En las 2435 n ≤ 12 000 coincide con |Cl[4]|/|Cl[2]|.
- |Cl[4]| y |Cl[2]| se calcularon por composición de formas (Cohen, Alg. 5.4.7), con comprobaciones de grupo: identidad, inversos, f^h = 1 y |Cl[2]| = 2^{t−1}.

**Lema R4.** 2^{r₄(n)} = 2 − 2^{1−t} + 2^{−t−1}·Osc(n), donde

Osc(n) = Σ_{∅≠S≠[t]} Σ_{(T,U) ∉ {(∅,∅),(S^c,S)}} Π_{j∈T}(D_S/q_j)·Π_{i∈U}(D_{S^c}/q_i),

con T ⊆ S^c y U ⊆ S.

*Prueba.*
1. Cada indicatriz es Π(1 + símbolo)/2. Desarrollando,

   2^{r₄+1} = 2^{−t} Σ_S Σ_{T⊆S^c, U⊆S} Π_{j∈T}(D_S/q_j)·Π_{i∈U}(D_{S^c}/q_i).

2. S = ∅ y S = [t] dan 2^t cada uno.
3. Para S intermedio, el término (∅, ∅) vale 1. El término (S^c, S) vale

   Π_{i∈S, j∉S}(q_i*/q_j)(q_j*/q_i) = Π(−1)^{ε_iε_j} = (−1)^{(Σ_S ε)(Σ_{S^c} ε)} = 1,

   porque Σ_{todos} ε es impar (n ≡ 3 mód 4) y uno de los dos factores es par.
4. Escribiendo y_{ij} = (q_i*/q_j) para i ∈ S, j ∉ S, cualquier otro término es ±Π y_{ij}^{[j∈T]+[i∈U]}. Solo es constante si [j∈T] = [i∈U] para todo par, es decir, en (∅, ∅) y (S^c, S).
5. Total determinista: 2^{−t}[2·2^t + 2(2^t − 2)] = 4 − 2^{2−t}. Se divide entre 2. ∎

**Forma de cuatro factores.** 2^{r₄+1} = 2^{−t} Σ_{n=d₁d₂d₃d₄} ((d₁d₂)*/d₃)·((d₃d₄)*/d₁).
- Es la forma con la que Fouvry–Klüners promedian 2^{r₄} sobre todos los discriminantes [T-lit; la referencia exacta del lema está sin recotejar, L-pend].

**Suma ponderada (uniforme: es puntual).** Sea w(p) = 1_{N−p≡3(4)}·μ²(N−p)·r_z(N−p), o el peso de Chen W₀ si se quiere. Entonces

Σ_p w·2^{r₄(N−p)} = 2W − 2H_½(N) + ½𝒥(N),

con W = Σw, H_½(N) = Σ w·2^{−ω(N−p)} y 𝒥(N) = Σ w·2^{−ω(N−p)}·Osc(N−p).

**Control de fuga.**
- Para n ≡ 3 (4) libre de cuadrados, λ(n) = (−1)^t = −(−1)^{rk₂}. Con χ₋₄(n) = −1 esto es la fórmula del género.
- El sumando de clase, 2 − 2^{1−t}, depende solo de rk₂: es fuga.
- Ψ := 2^{r₄} − 2 + 2^{1−t} = 2^{−t−1}Osc es el residuo sin fuga. Dentro de cada estrato t, λ es constante.
- Medido en los datos: corr(2^{r₄}, λ) va de +0,04 a +0,31 según N, y corr(Ψ, λ) de −0,006 a +0,016. La fuga se elimina.

## 3. La media unilateral y su presupuesto

### 3.1 El LP de T2, reconstruido y validado [N]

El script original del LP de T2 no está en esta copia. Lo reconstruí con la configuración 9+3 y las funciones de masa de `paridad_lambda_estrella`. En la primera ejecución dejé fuera las clases de masa nula (1600 clases) y no validaba (C₀ = 0,0620). El adversario puede usar esas clases, así que las incluí.

| | Reconstrucción | T2 |
|---|---|---|
| Clases (Σlo ≤ 1 ≤ Σhi) | 1759 | 1759 |
| Tests | 32 | 32 |
| ϑ = 3/4: min G(s = 0) | 0,058072 | 0,058025 |
| ϑ = 3/4: s* | 0,05644 | 0,0564 |
| ϑ = 1/2 y 153/256: min G(s = 0) | 0,0067·G^g | 0,0067·G^g |
| ϑ = 1/2 y 153/256: s* | 0,00169 | 0,0017 |

### 3.2 Resultados [N]

Se sustituye H_λ(s) por la media de 2^{−Ω} (o de 2 − 2^{1−Ω}, la parte de clase de 2^{r₄}). Cada celda es min G(s′ = 0) / umbral.

| ϑ | H_½ constante | H_½ 32 tests, unilateral | H_½ 32 tests, bilateral | H_½·W₀ constante | U₄ constante | U₄ 32 tests |
|---|---|---|---|---|---|---|
| 1/2 | 0 / 0 | **0,04348 / 0,0413** | 0,04348 / 0,0413 | 0 / 0 | 0 / 0 | 0 / 0 |
| 153/256 | 0 / 0 | 0,05019 / 0,0477 | 0,08119 / 0,0688 | 0 / 0 | 0 / 0 | 0 / 0 |
| 3/4 | 0,03690 / 0,0294 | 0,07506 / 0,0572 | 0,12488 / 0,1010 | 0,00266 / 0,0041 | 0,03487 / 0,0090 | 0,04528 / 0,0107 |
| 1 | 0,04511 / 0,0358 | 0,08526 / 0,0641 | 0,13124 / 0,1073 | 0,01000 / 0,0153 | 0,04311 / 0,0111 | 0,08212 / 0,0174 |

- **La cadena de Chen no interviene.** Sin la restricción B ≥ m₀, la columna H_½ unilateral de 32 tests sale idéntica en los cuatro niveles.
- **El peso de Chen W₀ empeora la media.** El peso de criba real que importa es r_z. Lo pidió LUMINA y aquí queda medido.
- **U₄ (el 4-rango como cota superior)** no sirve en el nivel demostrado. Una cota superior de Σ(2 − 2^{1−Ω})m solo da H_½ si se conoce Σm por abajo, y en los tests de pares f(s_m) = 0.

### 3.3 Proposición D1 [T dado H_½(s′); minorante exacto; segundos miembros en coma flotante]

**Minorante.** Sea 𝒬 el conjunto de 17 tests de pares de tipos pequeños.
- ~~Todos los pares en [α, 0,19) × [α, 0,21), más [α, 0,15) × [0,21, 0,263)~~.
- **Corregido (§7):** 𝒬 = {(s, t) : hi_s + hi_t ≤ 2/5}, es decir, todos los tests de pares de T2. La descripción tachada incluía de más A1·A6.

En las 1759 clases, verificado con enteros y con holgura mínima 0,

4·(1 + Σ_{P∈𝒬} m_P(v)) ≤ 2^{Ω(v)}·(1 + 1_primo(v)),

es decir, 1_primo ≥ 4·2^{−Ω}(1 + Σ_𝒬 m_P) − 1.
- En un primo hay igualdad.
- Con Ω = 3 admite a lo sumo un par de 𝒬, con Ω = 4 tres, con Ω = 5 siete.

**Hipótesis H_½(s′).** Para m ∈ {1} ∪ 𝒬:

Σ_p r_z(N−p)·2^{−Ω(N−p)}·m(N−p) ≥ (1 − s′)·Sh_m^g·XV.

**Conclusión.** Sumando el minorante sobre los N − p y acotando Σ_p r_z(N−p) por arriba con la criba lineal al nivel de BV (F(40/9) = 1,007452, con holgura 10⁻³):

G(N) ≥ (1,051935·(1 − s′) − 1,008459 − o(1))·XV = (0,043476 − 1,051935·s′ − o(1))·XV.

Es positiva para s′ < 0,0413. **Solo usa BV, que está demostrado, y H_½.**

**Comparación con T2 en el mismo nivel.**
- H_λ necesita s < 0,0017.
- En la familia ν_c = g(1 + cλ), H_λ(s*) excluye c > 0,0017. H_½(s′*) excluye c > 0,36 con la constante y c > 0,21 con el test más sensible de los 32 (que puede no estar en 𝒬).
- **Lectura correcta:** ninguna de las dos es demostrable hoy. Pero H_½ pide ver la paridad con un error del ~36 % de su componente, no del 0,17 %.

## 4. Por qué H_½ no escapa de la paridad, y cuál es el primer término no controlado

**Lema D1-c [T] (partición exacta).** Para n libre de cuadrados y cualquier ϑ:

2^{−ω(n)} = Σ_{d|n, d<N^ϑ} (−½)^{ω(d)} + λ(n)·2^{−ω(n)}·Σ_{e|n, e≤n/N^ϑ} (−2)^{ω(e)}.

*Prueba.*
- 2^{−ω(n)} = Σ_{d|n}(−½)^{ω(d)}.
- Para d ≥ N^ϑ se escribe d = n/e. Entonces (−½)^{ω(n)−ω(e)} = λ(n)2^{−ω(n)}(−2)^{ω(e)}. ∎

**Por tanto H_½(N) = I_ϑ(N) + 𝔗_ϑ(N):**
- I_ϑ son sumas de tipo I con módulo < N^ϑ, acotadas por EH(ϑ) y la criba.
- **𝔗_ϑ(N) = Σ_p r_z(N−p)·λ(N−p)·2^{−ω(N−p)}·Σ_{e|N−p, e≤(N−p)/N^ϑ} (−2)^{ω(e)}.**

**𝔗_½ es el primer término aritmético que no se controla [T + N].**
- Es una suma de Liouville sobre N − p, con peso 2^{−ω} y un divisor corto con signo.
- No se deduce de tipo I: las medidas admisibles sin primos llevan Σμ2^{−Ω} hasta 0,4886·modelo en ϑ = 1/2.
- ν₀ = g(1 + λ) cumple todo el tipo I y viola la media constante en un 11,3 %, y el test más sensible en un 20 %. En el modelo, Σgλ2^{−Ω} = −0,0278.

**Término propio del 4-rango (si se quisiera llegar a H_½ por Σ2^{r₄}).** Hace falta 𝒥(N).
- Su pieza t = 2 es 𝒥₂(N) = Σ_{N−p = q₁q₂, q₁<q₂} w·(q₂/q₁): una suma de tipo Chen torcida por un carácter módulo q₁.
- **Con q₁ ≤ N^{1/4}:** si 1_{q₂ primo} se cambia por pesos de criba de tipo I, el carácter depende de p mód q₁². BV da término principal 0.
- **Con N^{1/4} < q₁ < N^{1/2}:** queda la suma bilineal de Jacobi 𝒪(N; A, B) = Σ_{a~A, b~B} α_aβ_b (a*/b)·1_{N−ab primo}, con A, B > N^{1/4}. No controlada.
- Además, ninguna vía conocida acota Σ_p 2^{r₄(N−p)} sin pasar por los símbolos de Rédei. El paso por el 4-rango es **circular**.

## 5. Test que discrimina la ruta (pre-registrado) [N]

**Diseño.**
- Lado de los primos: n = N − p, p ∈ (50, N/2], n ≡ 3 (4) libre de cuadrados.
- Nulo: n = N − m, m compuesto impar 50-áspero y coprimo con N.
- Estratos t = ω(n).

| N (reservado) | casos primos/nulo | máx \|z_t\| | Z_λ | (q₁*/q₂): z primos − nulo |
|---|---|---|---|---|
| 2 162 160 | 41 394 / 32 317 | 0,69 | +0,31 | +0,69 |
| 3 000 002 | 42 663 / 34 937 | 1,42 | +0,37 | −1,42 |
| 4 084 080 | 74 829 / 64 891 | 0,41 | −0,54 | −0,35 |
| 4 194 304 | 58 250 / 50 510 | 1,30 | −0,15 | −1,30 |
| 4 999 994 | 68 547 / 61 143 | 1,41 | +1,34 | +1,41 |

- Todas las comparaciones primos contra nulo se cumplen, con umbrales 3,5 / 3 / 3.
- Los errores típicos suponen independencia. Los n que comparten un par de factores están correlacionados, así que los z reales son aún menores.
- **El 4-rango (Ψ, sin fuga) no distingue N − p de N − m:** es ciego a la primalidad del complemento, como el Lema R de ESTADO 27.

**Predicciones que fallaron.**
- **M:** E[2^{r₄} | t] fue 1,671, 1,690 y 1,676 frente a 1,75, 1,875 y 1,9375 en t = 3, 4, 5 (z ≤ −19).
- **J absoluta:** media de Ψ de −0,011 a −0,067 (z de −5 a −27), igual en los primos y en el nulo.
- Por la regla pre-registrada, el veredicto formal es **«fenómeno candidato»**. Pero el fallo no separa primos de nulo: también ocurre en la muestra sin condicionar M. Es un **error de mi modelo nulo analítico** (símbolos independientes y uniformes), no una señal de los primos.

**Comprobación post hoc (no pre-registrada).**
- Exigir que todos los factores superen L = 20 o L = 100 no elimina el déficit. Mi primera explicación, «primos pequeños», queda descartada.
- El sesgo de x = (q₁*/q₂) decrece con q₂: −0,22, −0,064 y −0,025 en (2, 20], (20, 100] y (100, 1000].
- **[H]** Es compatible con el sesgo de Chebyshev de los restos cuadráticos entre primos (exceso de no-restos, de orden q^{−1/2}).
- En el régimen asintótico de clases (factores ≥ N^α) sería O(N^{−α/2}). No afecta al LP, que trabaja con el modelo g.
- No hice la comprobación mód 8 ni ℓ > 50 que el pre-registro mencionaba.

## 6. Qué cambia y qué no

- **No cambia:** Goldbach sigue abierto. Toda hipótesis suficiente de este análisis (H_λ, H_½, U₄) lleva una suma de Liouville sobre N − p que no se sabe acotar.
- **D1 se cierra** como vía nueva: el 4-rango = fuga (H_½) + oscilación ciega (𝒥).
- **Queda un criterio nuevo [T dado H_½; constantes N]:** BV + H_½(s′) en 18 tests con s′ < 0,0413 ⇒ G(N) > 0, sin la cadena de Chen.
  - La parte no controlada es 𝔗_½, una cola de Liouville con pesos 2^{−ω}.
  - El minorante 1_primo ≥ 4·2^{−Ω}(1 + Σ_𝒬 m_P) − 1 es exacto y elemental.
- **Siguientes pasos razonables** (no hechos):
  - (i) Certificar los segundos miembros de §3.3 con aritmética dirigida, como d0c6d8a.
  - (ii) Medir en datos la cola 𝔗_½(N) frente a H_½ para ver qué fracción de la paridad tendría que verse.
  - (iii) Buscar en la literatura medias de z^{Ω(N−p)} con 0 < z < 1 sobre primos desplazados (Selberg–Delange en primos desplazados).

## 7. Correcciones tras la segunda revisión de LUMINA (certificado, 2026-12-18)

Detalle y pruebas en `notas/2026-12-18_CLAUDE_D1_certificado_H_medio.md`. Corrijo aquí lo que esta nota afirmó mal o sin precisión:

1. **Dominio del minorante.** El minorante de §3.3 se verificó en las 1759 clases, pero **no vale en todo el soporte**.
   - Falla en n = 1 (p = N − 1): 0 ≥ 3 es falso.
   - Falla en 342 vectores de tipo con Σhi < 1, todos con Σhi ≤ 99/100. El peor es A3³·A4².
   - Vale para todo n z-áspero en [N^{99/100}, N). El coste del resto es E(N) ≤ N^{99/100} + 2 = o(XV).
2. **𝒬 estaba mal descrito.** Son los 17 tests de pares de T2, {hi_s + hi_t ≤ 2/5}. Corregido en §3.3.
3. **Basta una sola hipótesis agregada** H_½^𝒯 sobre w_𝒯 = 2^{−Ω}(1 + Σ_𝒬 m_P): los 18 multiplicadores duales valen 4.
4. **Umbral.** El 0,0413 en coma flotante usaba en la fila de criba F·S₁^g·(1 + 10⁻³), heredado de T2.
   - La cota real es F(40/9)·XV, con F(40/9) en forma cerrada.
   - Certificado con redondeo dirigido: G/XV ≥ 0,0444496509580824 − 1,0519011753941332·s′ − o(1). **Basta s′ < 0,042256.**
5. **La comparación con T2 queda retirada como mejora.** La frase «~36 % de su componente frente al 0,17 %» solo vale en la familia ν_c (c* ∈ [0,3588; 0,3604] frente a 0,0017).
   - En el LP de clases, H_λ y H_½^𝒯 son **incomparables**: H_λ(0) solo implica Σμw_𝒯 ≥ 0,531·Sh_𝒯 en ϑ = 1/2, y 0,710 en ϑ = 1.
   - H_½ pide también información de capas Ω, no solo de paridad.
