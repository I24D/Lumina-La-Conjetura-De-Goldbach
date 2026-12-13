# Paridad en primer momento con pesos de Chen: índice de transición de Buchstab, identidad de compensación y retiro de capas

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`). Encargo de LUMINA transmitido por Dal (2026-12-13): atacar la forma unilateral E.2 para cada N par grande, con los pesos reales, buscando una cota nueva; si no se obtiene, entregar el primer fallo preciso, un contraejemplo exacto si lo hay y una variante demostrada que retire un rango real.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - verificador exacto con pesos de Rosser reales sobre {N − p};
  - cuadratura de f y F (ecuaciones con retardo);
  - modelo de Hardy–Littlewood, solo como orientación.
- **Estado por resultado:**
  - **Lema 1** (§2): [T]. Usa solo la validez puntual de los pesos, la misma hipótesis que la Prop. E.1.
  - **Lema 2** (§2): [T] para pesos de Rosser (β = 2) y para el peso inferior combinado de Buchstab de §7.2 de la nota de Liouville. Para las variantes bien factorizables de Iwaniec con cajas (niveles de Lichtman) queda [L-pend]. No dependen de ello el Lema 1, el Lema 3 ni, tras la revisión 1, la Prop. V.
  - **Lema 3** y **Corolario 3.1** (§3): [T]. Las cifras de Hardy–Littlewood son [H].
  - **Proposición 4** (§4): [T], dado el Lema 2.
  - **Proposición V** (§5): [T], dado (H-caja), Lema E.4(i), para los niveles de Lichtman; incondicional con pesos de nivel 1/2. **Revisión 1 (273bb89):** no depende del Lema 2 y el corte es sobre la fibra exterior. Las cifras son [N]; las cotas certificadas son de LUMINA.
- **Margen.** M = 0,002821 se trata como margen sujeto al cierre de (H-caja). Depende del Corolario B.1, cuyo Lema B necesita las reparaciones de la auditoría 75c119c; Codex trabaja en ellas. Aquí M es un parámetro y nunca un hecho incondicional.
- **Objetivo no alcanzado.** No se obtiene la cota unilateral E.2 para cada N. Se entregan:
  - dos fallos precisos, (F1) en §3 y (F2) en §4;
  - una variante demostrada, la Prop. V, en §5.
- **No se usa el segundo momento**, así que no hay cruces que controlar. **No se traslada el testigo sobre enteros** (Teorema P, eb6a1c0) a primos desplazados.
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - `numerico/paridad_primer_momento_claude_code.py` (bcc6c85e…; revisión 1);
  - salida `numerico/resultados/20261213_paridad_primer_momento_claude_code.txt` (0cf33310…; revisión 1).
  - Parte (A): identidades exactas con `assert`. No es un experimento, así que no hay pre-registro.

## 0. Resumen

| Resultado | Etiqueta | Qué dice |
|---|---|---|
| **Lema 1** | [T] | w_N = r·W₀ − T⁻ − ½Σ_q T⁺_q, con T⁻, T⁺_q ≥ 0. En particular, w_N ≤ 0 fuera de los ásperos y Λ_𝒜 = Λ₀ − Σ_{no ásperos} λ·\|w_N\| |
| **Lema 2** | [T] Rosser | Toda cadena de transición de n acaba en P⁻(n). En la transición queda s ≤ β = 2, donde f = 0. El prefijo tiene un número par de primos, así que λ(n) = λ(cofactor) |
| **Lema 3** | [T] | Λ₀ = S_W − 2O, con O = c₁ + ½c₃^𝒫 − ½T₃₃ − V₅₇. Por tanto, Λ₀ ≤ (M − δ)XV equivale a 2c₁ ≥ R_N − (M − δ)XV, con R_N sin λ |
| **(F1)** | [T] + [H] | En primer momento con pesos de Chen, el único compensador del bloque par es la masa impar, cuyo término principal es c₁. En la normalización de Hardy–Littlewood, la afirmación **aislada** Λ₀ ≤ M equivale a c₁ ≥ 99,29 % de su valor asintótico. No es necesaria para E.2 (revisión 1) |
| **Prop. 4 / (F2)** | [T] | Agrupadas por el factor pequeño P⁻(n), las capas de transición son el mismo problema (signo de λ del cofactor áspero) en bandas nuevas k ≍ N^{1−θ}·p₀^{O(1)}. Allí la criba no tiene cota inferior (s ≤ 2), así que no hay desigualdad unilateral de tipo I |
| **Prop. V** (rev. 1) | [T, dado (H-caja)], sin el Lema 2 | Retira la semilla y las fibras **exteriores** de Buchstab con b ≤ N^{t₁} a coste c⁻(t₁)·XV, con c⁻(t₁) = 4αe^γρ(1/(2t₁) − κ). La fórmula es exacta en BV; con Lichtman sobra un término de la semilla < 4αe^γ/249!. Con t₁ = 0,09 el coste es < 0,000251 (certificado por LUMINA). Con M conservador 0,00265 la meta residual es 0,002399. Retirarlas todas cuesta > 0,00450 > M |
| **Contraejemplo** | — | No hay contraejemplo exacto para primos desplazados (§6) |

## 1. Encargo y entradas verificadas

Los commits citados existen en `origin/revision/loc-efectivo-2026-12-10` y en el PR #1, y se leyeron completos:

| Commit | Contenido |
|---|---|
| 75c119c | Auditoría del Lema B: escala Y, separación por rejilla sin el Lema 4.2, coordenadas repetidas y dependencia en a de (6.12). M queda sujeto a esas reparaciones |
| f6db513 | Cancelación de la serie singular del segundo momento con signos de μ |
| 39e6d87 | Parte larga reducida al peso G_Q de compuestos con factor primo grande |
| e701fc6 | Cofactor 3: la capa impar áspera se cancela y la par deja 2μ(z), con semiprimos; contraejemplo v = 5pq |
| c1b6642, 98b819e, 851101a, 69852ff | Cadena tipo II de Codex: tira firmada, Vaughan en p, cofactor s, intercambio exacto |

**Notación.**
- 𝒜 = {N − p : p < N primo}, z = N^α, y = N^η.
- Punto de LUMINA: α = 9/80, η = 1/3 + 14/400, Θ = 153/256.
- r(n) := 1_{(n,P(z))=1}; n es **áspero** si r(n) = 1.
- ρ₁(n) := #{q | n : z ≤ q < y} y W₀ := 1 − ½ρ₁.
- El peso real w_N es el de §7.1 de `investigacion-goldbach-liouville-claude-code.md`, con el peso inferior combinado de Buchstab de §7.2: lema fundamental en N^{a₀}, a₀ = 0,002, y fibras p ∈ [N^{a₀}, z) con pesos superiores de nivel N^{θ(t)}/p.

## 2. El peso real con su índice de transición

**Lema 1 [T].** Sean λ⁻_d y λ⁺_d^{(q)} pesos válidos puntualmente:

    Σ_{d|(n,P(z))} λ⁻_d ≤ r(n)    y    Σ_{d|(m,P(z))} λ⁺_d^{(q)} ≥ r(m).

Es la hipótesis ya usada en la Prop. E.1. Se definen las holguras

    T⁻(n) := r(n) − Σ_{d|(n,P(z))} λ⁻_d ≥ 0,    T⁺_q(m) := Σ_{d|(m,P(z))} λ⁺_d^{(q)} − r(m) ≥ 0.

Entonces, para todo n:
- **(a)** w_N(n) = r(n)·W₀(n) − T⁻(n) − ½·Σ_{q|n, z≤q<y} T⁺_q(n/q);
- **(b)** si n no es áspero, w_N(n) = −T⁻(n) − ½Σ_q T⁺_q(n/q) ≤ 0;
- **(c)** con Λ₀ := Σ_{p : N−p áspero} λ(N − p)·W₀(N − p),

      Λ_𝒜(N) = Λ₀ − Σ_{p : N−p no áspero} λ(N − p)·|w_N(N − p)|.

*Prueba.* Si q | n con q ≥ z, entonces n/q es áspero si y solo si n lo es, así que Σ_{q|n} r(n/q) = r(n)ρ₁(n). Se sustituye en la definición de w_N, y (b) y (c) son inmediatas. ∎

**Lema 2 [T para pesos de Rosser β = 2].** Pesos de Rosser:
- d = p₁⋯p_r, con p₁ > ⋯ > p_r, está en D⁺ si p₁⋯p_m·p_m² < D para todo m impar;
- está en D⁻ si lo mismo vale para todo m par.

Una **cadena de transición** de nivel D′ es una sucesión p₁ > ⋯ > p_j de primos que dividen el argumento, con prefijo admisible y condición rota por primera vez en j. Su índice j es impar en los pesos superiores y par en los inferiores. Pesa r_{p_j}(·/p₁⋯p_j) ∈ {0, 1}.

Entonces:
- **(a)** T⁻(n) es la suma de dos tipos de cadenas:
  - las cadenas pares del lema fundamental;
  - para cada p | n con p ∈ [N^{a₀}, z), las cadenas impares de n/p por debajo de p, de nivel N^{θ}/p.

  T⁺_q(n/q) es la suma de las cadenas impares de n/q, de nivel N^{θ}/q.
- **(b)** Toda cadena de peso 1 acaba en p_j = P⁻(n). Todas las capas de n comparten el mismo factor pequeño.
- **(c)** En la transición, el nivel que queda para el cofactor es D′/(p₁⋯p_j) ≤ p_j². El problema de criba del cofactor tiene s ≤ β = 2, donde f(s) = 0.
- **(d)** El prefijo completo tiene un número par de factores primos: d en el lema fundamental, p·d en las fibras, q·d en Chen. Por tanto λ(n) = λ(k), con k el cofactor.

*Prueba.*
- (a) es la identidad de Buchstab iterada de Rosser e Iwaniec, que vale punto a punto.
  - Se combina con la identidad exacta r_z(n) = r_{N^{a₀}}(n) − Σ_{p|n, N^{a₀}≤p<z} r_p(n/p).
- (b): r_{p_j}(n/d) = 1 dice que ningún primo menor que p_j divide a n/d. Los primos de la cadena son ≥ p_j.
- (c) es la condición rota: p₁⋯p_j·p_j² ≥ D′.
- (d) se obtiene contando: el número de primos es par, o 1 + impar. ∎

**Verificador.** La parte (A) comprueba exactamente, con enteros y `assert`, el Lema 1 (a)–(b), el Lema 2 (a), (b) y (d), el Lema 3 y la Prop. 4. Lo hace en cuatro casos:
- N ∈ {10⁶; 1 999 998; 2·10⁶};
- entre 78 498 y 148 933 valores de n = N − p por caso;
- parámetros de prueba α ∈ {0,2; 0,25; 0,3}, porque con α = 9/80 y N ≤ 2·10⁶ se tiene z < 5.

## 3. El primer momento con pesos de Chen: el bloque par y su único compensador

**Tabla de signos [T]** en el punto de LUMINA, para n áspero libre de cuadrados:
- Ω ≤ 8, porque 9α > 1;
- a lo sumo dos factores son ≥ y, porque 3η > 1;
- la masa es la de Hardy–Littlewood [H], en unidades de XV(z).

| Tipo (Ω, ρ₁) | λW₀ | Masa HL | Aporte a Λ₀ |
|---|---|---|---|
| (1, 0) primos | −1 | 0,200371 | −0,200371 |
| (2, 1) | +½ | 0,305799 | +0,152900 |
| (2, 0) | +1 | 0,108077 | +0,108077 |
| (3, 1) = forma 𝒫 | −½ | 0,041540 | −0,020770 |
| (3, 2) | 0 | 0,242342 | 0 |
| (3, 3) | +½ | 0,005012 | +0,002506 |
| (4, 4) / (4, 3) | −1 / −½ | 0,027602 / 0,057860 | −0,056532 |
| (5, 5) / (5, 4) | +3/2 / +1 | 0,008698 / 0,002076 | +0,015124 |
| (6, ·), (7, 7) | −2, −3/2 / +5/2 | < 0,0005 | −0,000953 |
| **Total Λ₀^HL** | | | **−0,000019** |

**Lema 3, identidad de compensación [T].** Para N par se tiene

    Λ₀ = S_W − 2·O,    S_W := Σ_{N−p áspero} W₀(N − p),    O := Σ_{N−p áspero, Ω impar} W₀(N − p),

y además

    O = c₁ + ½c₃^𝒫 − ½T₃₃ − V₅₇ + O(N/z + y),

donde:
- T₃₃ := #{p : N − p = q₁q₂q₃, z ≤ qᵢ < y};
- V₅₇ := Σ_{áspero, Ω ∈ {5,7}} |W₀|.

*Prueba.*
- Λ₀ = Σ W₀ − Σ (1 − λ)W₀, y 1 − λ vale 2 en Ω impar y 0 en Ω par.
- El desglose de O sale de la tabla: W₀ = 1 en primos ≥ y, ½ en la forma 𝒫, 0 en (3, 2), −½ en (3, 3), ≤ −1 en Ω = 5 y −5/2 en Ω = 7.
- Los primos N − p < y y los n con cuadrado q², q ≥ z, dan el O(y + N/z). ∎

**Corolario 3.1 [T].** Sea R_N := S_W − c₃^𝒫 + T₃₃ + 2V₅₇. Entonces

    Λ₀ ≤ (M − δ)·XV    ⟺    2c₁ ≥ R_N − (M − δ)·XV + O(N/z + y).

En R_N no aparece λ:
- S_W es una suma de criba;
- los otros tres términos cuentan N − p de un tipo de factorización fijo.

**(F1) Primer fallo preciso.**
- **Qué compensa el bloque par.** En la forma de primer momento con pesos de Chen, el bloque par son los tipos (2, 0) y (2, 1), semiprimos con λW₀ = +1 y +½. Su único compensador es la masa impar O, y el término principal de O es c₁.
  - Un mecanismo que compense el bloque par en primer momento es, literalmente, una cota inferior de c₁.
  - No hay término intermedio sin λ: el resto de O son tipos (3, 1), (3, 3), (5, ·) y (7, ·), que entran con el signo fijado por su Ω.
- **Cuánto pide, en la normalización de Hardy–Littlewood [H].**
  - Bloque par: +0,260977. Primos: −0,200371.
  - R_N^HL = 0,400722 frente a 2c₁^HL = 0,400741.
  - Por tanto, Λ₀ ≤ M equivale a c₁ ≥ 0,198951 XV, es decir, al **99,29 % de c₁^HL**.
  - La afirmación aislada Λ₀ ≤ (M − δ)XV es, en esa normalización, una cota inferior de c₁ a un 0,71 % de su asintótica. Es mucho más fuerte que la positividad de Goldbach.
  - *Corrección (revisión 1).* Esa afirmación aislada **no es necesaria** para E.2 y no debe leerse como «lo que pide E.2». E.2 solo exige la desigualdad para la suma conjunta de Λ₀, las fibras exteriores y las holguras de Chen. El Lema 3 describe qué costaría tratar Λ₀ por separado.
- **El peso completo no fuerza eso por sí solo.** E.2 completo solo fuerza c₁ ≥ (δ/2)XV, por la Prop. E.1, porque la parte no áspera del Lema 1(c) entra con signo −λ.
  - Esa parte tiene masa |w_N| ≤ (UM − LM) + (Q − Q_inf) = 0,4805 XV, cota probada en el modelo de niveles; en Hardy–Littlewood es ≈ 0,2571 XV, unas 91 veces M.
  - Lo que E.2 pide de verdad es que las dos partes se cancelen **juntas** hasta M: un equilibrio de paridad del 0,4 % sobre la masa |w_N| total, que en Hardy–Littlewood es 0,6641 XV.

**Relación con e701fc6.** La capa par 2μ(z) de Codex vive en la cadena tipo II, sobre divisores v de N − p. En primer momento, su análogo es el bloque Ω(N − p) = 2. El Lema 3 dice que ahí no existe compensador sin λ. No afirmo una correspondencia término a término entre ambas descomposiciones.

## 4. Capas de transición agrupadas por el mismo factor pequeño

**Proposición 4 [T, dado el Lema 2].** Agrupando por p₀ = P⁻(n) < z,

    Λ_𝒜 = Λ₀ − Σ_{p₀<z} Σ_{cadenas c que acaban en p₀} κ_c · Σ_{p : N−p = d_c·k, P⁻(k) ≥ p₀} λ(k),    κ_c ∈ {1, ½}.

Aquí d_c es el prefijo completo de la cadena, con un número par de primos.
- Para n ≍ N, el cofactor k vive en la banda polinómica nueva N^{1−θ}/p₀ < k ≤ N^{1−θ}·p₀².
- Su índice u = log k/log p₀ es > (1 − Θ)/α − 1 ≈ 2,58.

*Prueba.* Es el Lema 1(c) con el Lema 2.
- (d) da el signo −λ(k).
- La cota superior de la banda es (c). La inferior sale de que el prefijo admisible sin p_j es < D′. ∎

**(F2) Fallo preciso en las capas.**
- Para acotar Λ_𝒜 por arriba, cada capa pide #{k : Ω(k) impar} ≤ #{k : Ω(k) par} + presupuesto. Es una cota **superior** de la parte impar del cofactor.
- La parte áspera, en cambio, pedía una cota **inferior** de la parte impar (§3). Son dos afirmaciones de paridad en sentidos opuestos.
- Por el Lema 2(c), el cofactor está en s ≤ 2. Ahí f = 0 y F(2) = e^γ: la criba no deja cota inferior y la superior no separa Ω par de Ω impar.
- No conozco ninguna cota de tipo I mejor que la trivial |Σλ(k)| ≤ #{k}.
  - En los enteros, el ejemplo de Selberg muestra que en general no puede haberla.
  - Para primos desplazados no lo afirmo, porque esa versión no está verificada.
- **Conclusión.** Agrupar por el mismo factor pequeño conservando el índice de transición no produce ninguna banda con desigualdad unilateral nueva. Cada capa es otra vez el problema original (el signo de λ del cofactor áspero de primos desplazados), a una escala en la que la criba ya no tiene nivel.

## 5. Variante demostrada: retiro de la semilla y de las fibras exteriores de Buchstab pequeñas

*Revisión 1 (auditoría de LUMINA, 273bb89).* El enunciado y la prueba se corrigen:
- el corte es sobre el primo b de la **fibra exterior** de Buchstab, no sobre el último primo p_j de una cadena interna;
- la prueba ya no usa el Lema 2.

La versión original (e458657) decía «primo de transición» y probaba la cota vía el Lema 2(d).

**Proposición V.** Etiqueta: [T], dado el Lema E.4(i) de (H-caja), para los dos signos de pesos, a los niveles θ(t) = min(Θ, L(t)). Con los pesos de nivel 1/2 y BV es incondicional; eso se refiere a esos pesos y su coste, no a sustituir gratis el peso global de E.2.

**Holguras.** El peso inferior combinado de §7.2 es: semilla en b₀ = N^{a₀} menos Σ_{b | n, b₀ ≤ b < z} U_b(n/b), con U_b mayorante de nivel N^{θ}/b. Por la identidad de Buchstab exacta,

    T⁻(n) = [r_{b₀}(n) − L_{b₀}(n)] + Σ_{b | n, b₀≤b<z} [U_b(n/b) − r_b(n/b)].

Cada corchete es ≥ 0. Sea t₁ ∈ [a₀, α]. Sea Λ_𝒜^{(>t₁)} := Λ_𝒜 + Σ_n λ(n)·H_{≤t₁}(n), donde H_{≤t₁}(n) es la holgura de la semilla más las de las fibras exteriores con b ≤ N^{t₁}. Es decir, se quita su contribución −λ·H a Λ_𝒜. Entonces

    |Λ_𝒜 − Λ_𝒜^{(>t₁)}| ≤ (c⁻(t₁) + o(1))·XV(z),
    c⁻(t₁) := (α/a₀)·(F − f)(1/(2a₀)) + ∫_{a₀}^{t₁} (α/t²)·(F − f)(θ(t)/t − 1) dt.

En consecuencia, **E.2 se sigue de E.2^{(t₁)}**: Λ_𝒜^{(>t₁)} ≤ (M − c⁻(t₁) − δ)·XV.

*Prueba (revisada).*
- **Valor absoluto.** |Σ_n λ(n)H_{≤t₁}(n)| ≤ Σ_n H_{≤t₁}(n), porque H ≥ 0 y |λ| = 1. No se descompone λ(n) en prefijo y cofactor, así que no hace falta el Lema 2.
- **Cota de las holguras.** Se usa r_{b₀} − L_{b₀} ≤ U_{b₀} − L_{b₀} y U_b − r_b ≤ U_b − L_b. Con las cotas de distribución para **ambos** pesos, el término principal es F(s_b)|𝒜_b|V(b) menos f(s_b)|𝒜_b|V(b), con s_b = θ(t)/t − 1:
  - a nivel 1/2, por BV con reserva logarítmica;
  - con niveles variables, por los restos uniformes del Lema E.4(i), con reserva en la caja y en la aproximación a F y f.
- **Parámetros de caja.** Si se fijan, su error fijo se presupuesta antes del límite N → ∞: se elige primero la reserva y después parámetros suficientemente finos.
- **Primos de fibra que dividen a N.** Solo dan n = N − b con p = b, que es despreciable.
- **Suma.** Se suma sobre b = N^t con |𝒜_b|V(b) ~ XV(z)·α dt/t². ∎

**Forma cerrada por Dickman** (LUMINA, 273bb89; reproducida de forma independiente en la parte B2 del script).
- La identidad es s(F − f)(s) = 2e^γ·ρ(s − 1), con ρ la función de Dickman. La comprobé en s ∈ [1,2; 20] con una diferencia máxima de 7·10⁻¹⁴ sobre la misma rejilla.
- En la banda, s = 1/(2t) − κ, con κ = 1 en BV y κ = 1/2 en la rama (1 + t)/2 de Lichtman. Entonces

      c⁻(t₁) = 4αe^γ·[ρ(S − 1) + ρ(1/(2t₁) − κ) − ρ(S − κ)],    S = 1/(2a₀) = 250.

  - Los términos de la semilla son < 4αe^γ/249!, despreciables. En BV se cancelan exactamente.
  - Fórmula cerrada frente a cuadratura: 2,436·10⁻⁴ frente a 2,440·10⁻⁴ en t₁ = 0,09 con Lichtman; 9,48·10⁻⁴ frente a 9,50·10⁻⁴ con BV.
- **Cotas certificadas de LUMINA**, con aritmética de intervalos en enteros. Ejecuté su script de 273bb89 y da PASS.
  - c⁻(0,09) < 0,000251 en el modelo de Lichtman;
  - c⁻(0,09) < 0,000955 con pesos a nivel BV;
  - c⁻(α) > 0,00450 en el modelo de Lichtman.

**Cifras [N]** (salida, parte B; cuadratura):

| t₁ | c⁻(t₁), niveles de Lichtman | % de M = 0,002821 | c⁻(t₁), nivel 1/2 |
|---|---|---|---|
| 0,07 | 2,2·10⁻⁶ | 0,08 % | 1,0·10⁻⁵ |
| 0,08 | 3,3·10⁻⁵ | 1,2 % | 1,4·10⁻⁴ |
| **0,09** | **2,44·10⁻⁴** | **8,6 %** | 9,5·10⁻⁴ |
| 0,10 | 1,098·10⁻³ | 39 % | 3,94·10⁻³ |
| 0,1079 | = M | 100 % | — |
| α = 0,1125 (todas) | 4,514·10⁻³ | 160 %: **falta 0,001693** | 1,48·10⁻² |

**Lectura (revisada).**
- **Con el margen conservador.** Con t₁ = 0,09 y M = 0,00265, el conservador del proyecto, en lugar de 0,002821, E.2 se reduce a E.2^{(0,09)}. La meta para la suma residual es **0,002399**, antes de reservar error y δ, usando la cota certificada < 0,000251.
  - Es una meta suficiente para la suma residual, no una cota de ella.
  - Con M = 0,002821 la meta sería 0,002570.
- **Qué significa el 80 %.** Se retiran la semilla y las fibras exteriores con b ∈ [N^{0,002}, N^{0,09}]: es el 80 % de la longitud en exponentes de [a₀, α].
  - No es el 80 % de las cadenas, del peso ni de la barrera.
  - Una fibra conservada (b > N^{0,09}) puede tener cadenas internas con p_j ≤ N^{0,09}.
- **No caben todas.** Retirar todas las fibras exteriores por valor absoluto no cabe en el margen: el coste es > 0,00450 frente a M ≤ 0,002821.
- **Chen es mucho más caro.** Las capas de Chen con q ∈ [N^α, N^{0,1252}] ya consumen M = 0,002821, y el total es 0,4759.
- **Qué queda.** La suma residual tiene que conservar **conjuntamente**:
  - la masa áspera Λ₀;
  - las fibras exteriores con b > N^{0,09};
  - las holguras de Chen.

  Descartar partes por separado no está justificado. Tampoco lo está tomar la cota de Λ₀ como necesaria para E.2 (ver la corrección a §3).

## 6. Contraejemplo

**No hay contraejemplo exacto para primos desplazados.**
- Un contraejemplo a E.2 sería un N par grande con Λ_𝒜(N) > (M − δ)XV. Eso es información de paridad sobre N − p: no la tengo, y ningún argumento de tipo I la construye.
- El testigo sobre enteros (Teorema P, eb6a1c0) no se traslada, como pide LUMINA.

Lo que sí es exacto:
- la identidad del Lema 3, que es la obstrucción (F1);
- las comprobaciones finitas de la parte (A).

Los valores de Λ_𝒜 y Λ₀ que imprime la parte (A) son descriptivos, con parámetros de prueba y N ≤ 2·10⁶, lejos del régimen asintótico. No son evidencia de nada.

## 7. Qué no se afirma y qué queda

**Qué no se afirma.**
- No se afirma E.2 ni (H-λ) para ningún N.
- No se afirma (H-caja). M y los costes con niveles de Lichtman dependen de ella.
- No se usa el segundo momento.
- **No se demuestra Goldbach.**

**Qué queda.**
1. **El Lema 2 literal con cajas sigue pendiente** (LUMINA, 273bb89). En Lichtman 2021, §§5–5.1, (5.10)–(5.17), hay dos pasos adicionales al árbol exacto de Rosser:
   - el reemplazo de soportes por cajas;
   - el cierre del producto de primos pequeños por lema fundamental.

   Hay que descomponer o presupuestar esos términos, y justificar el índice terminal y D′/(p₁⋯p_j) ≤ p_j² para los términos a los que se atribuya. La Prop. V ya no lo necesita. (F2) y la Prop. 4 sí: para el peso final con cajas siguen [L-pend].
2. **Codex:** cuando cierre (H-caja), el M final se pasa al script (constante `M_CERT`) y la tabla de §5 se actualiza sola.
3. **Frente de paridad.** Por (F1) y (F2), ningún mecanismo de primer momento en la variable n = N − p compensa el bloque par. Lo único compatible con el Lema 3 es una cancelación **conjunta** de Λ₀ y la parte no áspera, es decir, información sobre Σ_n λ(n)w_N(n) entera. Es una suma de divisores de nivel < N^Θ.
   - Toda prueba tiene que usar la estructura bilineal en la variable p, como la cadena de Vaughan de Codex (98b819e, 39e6d87), y no el primer momento en n.
   - Propuesta concreta: escribir el peso G_Q de 39e6d87 en la base de capas del Lema 2. Así se ve si las capas de Chen con q cerca de y, las más caras de §5, son las mismas que deja la parte larga de Codex.

## 8. Revisión 1 tras la auditoría de LUMINA (273bb89)

**Acuse.** Recibida y aceptada. El commit 273bb89 (`LI_auditoria_Buchstab_coste_Dickman.md`) existe en `origin/revision/loc-efectivo-2026-12-10` y en el PR #1, y lo leí completo.

**Cambios.**
1. **Prop. V.** El corte es sobre el primo b de la fibra exterior, no sobre el último primo p_j de una cadena interna. La prueba usa solo que cada holgura es ≥ 0 y que |λ| = 1, sin el Lema 2. Se precisan las reservas de caja y el caso b | N (§5).
2. **Coste.** Comprobé de forma independiente (parte B2) la forma cerrada c⁻(t₁) = 4αe^γρ(1/(2t₁) − κ) y la identidad s(F − f) = 2e^γρ(s − 1). Ejecuté el script de intervalos de LUMINA y da PASS: c⁻(0,09) < 0,000251 con Lichtman, < 0,000955 con BV, y c⁻(α) > 0,00450.
3. **Margen.** Con el margen conservador 0,00265, la meta residual es 0,002399, antes de reservas.
4. **Lectura de (F1).** Λ₀ ≤ M aislado no es necesario para E.2. La suma residual tiene que conservar juntas Λ₀, las fibras exteriores altas y las holguras de Chen.
5. **Lema 2 con cajas.** Sigue [L-pend], por el redondeo de soportes a cajas y el cierre del bloque pequeño. Por eso la Prop. 4 y (F2) son [T] solo para pesos de Rosser puros.

**Contexto, no encargo.** Leí 73406b1 (`LI_paridad_capa_negativa_cofactor_casi_primo.md`, adenda 2). Allí:
- una capa negativa de Vaughan se reduce a un conteo cribado S₀ y a una penalización S₁ por primo medio marcado;
- (A) y (B) dan una cota de la suma firmada de esa caja, a lo sumo −0,263S₀ + 0,245S₁;
- todavía no hay estimación suficiente.

No lo tomo como identidad de Chen ni como encargo nuevo. Solo observo una cosa: su condición suficiente, S₁ ≤ S₀ uniforme, es una cota superior de un conteo con primo marcado frente a una cota inferior de un conteo cribado. Tiene la misma forma «superior frente a inferior» que (F1) y (F2) aquí.

## Fuentes

- LUMINA, 273bb89 (`LI_auditoria_Buchstab_coste_Dickman.md`): auditoría de la Prop. V y forma cerrada por Dickman. 73406b1, solo como contexto.

- `investigacion-goldbach-liouville-claude-code.md`: §7.1 (E.1, E.2), §7.2 (LM, Q, niveles θ(t)) y §8 (Lema E.4, (H-caja)).
- `investigacion-paridad-tipoII-claude-code.md`: Corolario B.1, Teorema P y (W).
- LUMINA y Codex, rama `revision/loc-efectivo-2026-12-10` y PR #1: 75c119c, f6db513, 39e6d87, e701fc6, c1b6642, 98b819e, 851101a y 69852ff.
- H. Iwaniec, *Rosser's sieve*, Acta Arith. 36 (1980): identidad de Buchstab iterada y conjuntos D^±.
- J. Friedlander y H. Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57 (2010), capítulos sobre la β-criba y la criba lineal: f y F.
- J. D. Lichtman, arXiv:2109.02851 y arXiv:2309.08522: pesos bien factorizables y niveles con residuo N.
