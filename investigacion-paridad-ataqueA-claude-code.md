# Ataque A sobre el residual firmado con corte c = N^0,095: descomposición por el mayor primo, signos por franja, barrera de tipo I cuantificada y funcional bilineal

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13). A partir de 218e7b7 y de la auditoría 9aab818: con c = N^0,095 y los pesos originales de Chen, demostrar R_c(N) ≤ 0,002079·X·V_N(z) para cada N par grande, mediante el «Ataque A»:
  - descomposición por el mayor primo ℓ de n = ℓm;
  - peso auxiliar B_N restado;
  - desigualdad unilateral por franjas de m.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - verificador exacto en aritmética entera, con el mayor primo calculado por una criba independiente;
  - Dickman por la forma integral estable con Richardson, y cota rigurosa por la transformada de Laplace;
  - tablas de la criba lineal (F, f) y masas de Hardy–Littlewood, marcadas [H].
- **Estado por resultado:**
  - **Prop. A** (descomposición exacta) y **Lema S** (signos en la franja [z, zy)): [T]. Comprobados además con `assert` en 4 casos.
  - **Teorema B** (barrera de tipo I cuantificada para mayorantes y modelos restados): [T], pendiente de auditoría. Usa:
    - Bombieri–Vinogradov para primos y para λ, y el lema fundamental [L];
    - el Lema Ω′ de 218e7b7;
    - el término principal 𝔐 de 0fe600d;
    - la relación (W-sem) entre β y w_N, que es [L-pend] junto con (W-comb).
  - **Prop. F** (funcional bilineal que las densidades no fijan): [T].
  - **Lema U** (cota superior del lado positivo de la franja): [T] dado BV para convoluciones [L]. No compensa nada.
  - **Términos aparte** (§2): ajuste 0,09 → 0,095 [T dado (H-caja)]; arcos mayores con κ₀′ [T, pendiente de auditoría]; |κ₀′| ≤ 7,63·10⁻¹⁰ [T].
  - Masas por franja: [H] (Hardy–Littlewood) y [N] (casos de juguete). No se usan como prueba.
- **Objetivo no alcanzado.** No se demuestra R_c ≤ 0,002079·XV para cada N.
  - No se prueba ningún lema de compensación en una franja real: el entregable mínimo pedido **no** se alcanza.
  - Se entrega el primer déficit cuantificado (§4, §5, §7) y la forma más débil que aún serviría (§8).
  - **Presupuesto liberado: 0.** **No se demuestra Goldbach.**
- **Restricciones respetadas:**
  - Sin nuevo promedio en N.
  - No se declara necesaria la cota sobre d = 1.
  - No se usa el segundo momento en d ni pares de primos (tarea de Codex).
  - No se supone nada sobre la distribución del desplazamiento móvil N − p que no esté probado: la única entrada sobre primos es BV.
  - No se traslada el modelo de Selberg sobre enteros a primos desplazados: la medida de prueba ν del Teorema B vive en los enteros y solo se compara con primos a través de sumas de tipo I ya evaluadas por BV.
  - No se afirma que (1 ± λ(N−p))·1_P(p) cumpla los axiomas de criba.
- **Evidencia:** `numerico/paridad_ataqueA_claude_code.py` y su salida `numerico/resultados/20261213_paridad_ataqueA_claude_code.txt` (sha256 en ESTADO.md, sección (13)).
  - Parte (A): identidades exactas con `assert`. No son experimentos y no requieren pre-registro.
  - Partes (C) y (D): descriptivas. No se contrasta ninguna hipótesis empírica.

## 0. Resumen

| Resultado | Etiqueta | Qué dice |
|---|---|---|
| **Fuerza del objetivo** (§1.2) | [T] dada la cadena del proyecto | R_c ≤ 0,002079·XV para cada N grande, junto con 0fe600d, 273bb89, V′ y (H-caja), da c₁ > 0, es decir Goldbach para N grande. Toda prueba del encargo prueba Goldbach (condicional a la cadena); toda hipótesis suficiente lo implica |
| **Términos aparte** (§2) | [T] dado (H-caja) / [T, pend. auditoría] | Ajuste 0,09 → 0,095: coste < 0,000301 (V′, certificado por LUMINA). Arcos mayores: \|R_𝔐\| ≤ (C₀\|κ₀′\| + o(1))·XV, con κ₀′ = −3,11·10⁻¹¹ y \|κ₀′\| ≤ 7,63·10⁻¹⁰ |
| **Prop. A** (§3) | [T] | R_c = [n = 1] + [ℓ² ∣ n] + Σ_m (−λ(m))·A_m(N), con ℓ = P⁺(n). β = 0 si P⁺(n) < c. Para ℓ ≥ y, β(ℓm) = β_N(m): la parte principal es una **forma bilineal** Σ_m a_m Σ_ℓ 1_P(ℓ)·1_P(N − ℓm), con a_m = −λ(m)β_N(m) y las cajas intactas sobre m |
| **Lema S** (§4) | [T] | En la franja m ∈ [z, zy), con zy = N^0,4808 y sin q² ∣ m para q ≥ z, todo término de signo negativo tiene λ(m) = −1, Ω(m) ≥ 3 y β < 0. Los m primos solo aportan +β ∈ {0, ½, 1}. Contraejemplo exacto si no se apartan los cuadrados: n = 593·41², N = 10⁶ |
| **Déficit 1** (§4) | [H] + [N] | La franja de m primos en [z, zy) pesa +0,2456·XV bajo HL (no es o(1)). Para compensarla dentro de la franja haría falta Q_𝓕 ≥ 0,2435·XV. En los juguetes Q/P = 0,003–0,18 y el saldo de la franja es positivo (+0,28 a +0,53 XV). La compensación de R es **entre franjas** (m = 1 frente a m primo): no se puede hacer franja a franja |
| **Teorema B** (§5) | [T, pend. auditoría] | Si B = Σ_{d∣n} b(d) es de tipo I y evaluable (BV, o el teorema de distribución que admita los módulos), y B ≥ β en {λ = +1} ∩ sop g, entonces Σ_p B(N−p) ≥ (𝔐 − \|κ₀′\| − o(1))·XV ≥ 0,14983·XV. Restar cualquier modelo de tipo I reproduce la barrera. **Déficit: factor 72** frente a 0,002079 |
| **Prop. F** (§6) | [T] | 𝔉_N[ω] = Σ λβω es bilineal en (ℓ, m) antes de elevar al cuadrado. Las medidas ν± = g(1 ± λ) tienen las mismas sumas de tipo I hasta o(XV) a cualquier nivel ≤ N^{1−δ}, pero 𝔉[ν⁺] − 𝔉[ν⁻] ≥ 0,2996·XV. Es un funcional genuino; no se prueba ninguna cota de él |
| **Lema U** (§7) | [T] dado [L] | P_𝓕^prim ≤ (4·0,245596 + o(1))·XV por conmutación de Chen con nivel N^{1/2}. Cota del lado equivocado: no libera presupuesto |
| **Déficit 2** (§7) | [N] (funciones F, f) | Cualquier información de tipo I de nivel N^θ sobre una sucesión de tamaño N da, para los primos, el intervalo [2e^{−γ}f(2θ), 2e^{−γ}F(2θ)]: [0, 4] con θ = ½ y [0, 2] con θ = 1. Hace falta ≥ 0,9896, lo que exige nivel N^1,609 > N |
| **Formas más débiles** (§8) | [D] | (W1) cota unilateral del sesgo bilineal con los coeficientes concretos a_m; (W2) distribución tipo II de {N − ℓm} para un N fijo; (W3) acoplamiento m = 1 / m primo. Cada una implica Goldbach para N grande vía la cadena |

## 1. Encargo, fuerza del objetivo y notación

### 1.1 Notación

Igual que en la nota anterior (investigacion-paridad-residual-conjunto-claude-code.md, §1), con el corte nuevo:
- N es par y grande; n = N − p; X = N/log N; L = log N.
- α = 9/80, η = 221/600, z = N^α, y = N^η.
- **c = N^{a_c} con a_c = 0,095**.
- V_N(w) = Π_{p<w}(1 − 1_{p∤N}/(p−1)). XV := X·V_N(z) = (1 + o(1))·(N/L²)·(e^{−γ}/α)·𝔖(N).

El peso residual es

  β(n) = β_{N,c}(n) = r_c(n) − Σ_{b∣n, c≤b<z} U_b(n/b) − ½·Σ_{q∣n, z≤q<y} U^{(q)}(n/q),    R_c(N) = Σ_{p<N} λ(N−p)·β(N−p).

Los pesos U_b y U^{(q)} son los superiores de 0fe600d: cajas de Iwaniec con cortes de Rosser, a niveles D/b y D_q/q.

Hechos de la nota anterior (Prop. 2):
- β = r_z·W₀ − (holguras ≥ 0), con W₀ = 1 − ½ρ₁ y ρ₁(n) = #{q ∣ n primo : z ≤ q < y};
- en particular β = W₀ en los n z-ásperos y β ≤ 0 en los demás.

**(W-sem).** El peso de Chen de E.1 es w_N = S₀ − Σ_{w₀≤b<z} U_b(n/b) − ½Σ_q U^{(q)}(n/q), con semilla inferior S₀ ≤ r_{w₀}. Por la identidad de Buchstab r_{w₀} = r_c + Σ_{w₀≤b<c, b∣n} r_b(n/b):

  β_{N,c} − w_N = (r_{w₀} − S₀) + Σ_{w₀≤b<c, b∣n} (U_b(n/b) − r_b(n/b)) ≥ 0  punto a punto.

Es la identidad que hace que «el coste de las fibras hasta c ya esté presupuestado»:
- R_c − Σλw_N = Σ λ·(holguras retiradas);
- la parte b ∈ (N^0,09, N^0,095] la cubre V′.

Que la semilla y las cajas de 0fe600d tengan exactamente esta forma queda [L-pend], junto con (W-comb).

**Meta:** R_c(N) ≤ 0,002079·XV para cada N par grande. Es la meta suficiente de 218e7b7 con niveles de Lichtman, con la reserva 0,000019 intacta.

### 1.2 Fuerza del objetivo [T dada la cadena]

E.1 (nota de Liouville) da 2c₁ ≥ Σw_N − Σλ(N−p)w_N(N−p) − c₃^𝒫 − O(N/z). 0fe600d acota Σw_N − c₃^𝒫 − O(N/z) ≥ (0,0026817 − o(1))·XV con márgenes conservadores (margen 0,00265).

Si R_c ≤ 0,002079·XV, entonces Σλw_N ≤ R_c + 0,000251 + 0,000301 + o(1) < 0,00265·XV, usando:
- las fibras b ≤ N^0,09 (273bb89, certificado);
- la franja (N^0,09, N^0,095] (V′, 9aab818, certificado, con (H-caja)).

Luego 2c₁ > 0, es decir, N = p + p′.

Por tanto:
- el encargo, tal como está, **es Goldbach para N grande** dentro de la cadena del proyecto;
- toda hipótesis suficiente para él implica Goldbach;
- no se puede esperar una prueba con las herramientas conocidas, y esta nota no la reclama.

Lo que sí se puede hacer, y es lo que se hace, es:
- probar lo exacto;
- cuantificar exactamente dónde y por cuánto falla cada mecanismo propuesto.

## 2. Términos aparte (pedidos por LUMINA)

**T1. Ajuste 0,09 → 0,095.** R_{0,09} − R_{0,095} es la parte de R que contiene las holguras de las fibras b ∈ (N^0,09, N^0,095]. Por la Prop. V′ (218e7b7, §5.2), |R_{0,09} − R_{0,095}| ≤ coste V′ < 0,000301·XV (niveles de Lichtman; certificado por LUMINA, 9aab818). [T dado (H-caja)]. Este coste ya está descontado en la meta 0,002079.

**T2. Arcos mayores con el corte nuevo.** La Prop. M′ (218e7b7, §10.3) solo usa el corte c a través del Lema Ω′, con u = 1/a_c ≥ 1 + ε. La prueba es la misma con a_c = 0,095, y las constantes de Siegel–Walfisz son uniformes en a_c ∈ [0,09, 0,1]. Da

  |R_𝔐| ≤ (C₀·|κ₀′| + o(1))·XV,   κ₀′ = −e^γ·(α/a_c)·ρ(1/a_c − 1)/(1/a_c),   C₀ = Π_{p≥3}((p−1)² + 1)/(p(p−2)) < 2,15.

[T, pendiente de auditoría como M′].

Valores (verificador, parte B):
- **Numérico [N]:** ρ(9,5263) = 1,55193·10⁻¹⁰. Control: ρ(3), ρ(4) y ρ(10) coinciden con la literatura en 7, 6 y 4 cifras. Resulta **κ₀′ = −3,110·10⁻¹¹ < 0**.
- **Cota rigurosa [T]:**
  - Transformada de Laplace de Dickman: ∫₀^∞ ρ(u)e^{au} du = exp(γ + I(a)), con I(a) = ∫₀^a (e^t − 1)/t dt. Comprobada numéricamente en a = 1 y a = 2.
  - Como ρ es decreciente, ρ(v)·e^{av}(1 − e^{−a})/a ≤ ∫_{v−1}^{v} ρ(u)e^{au} du ≤ exp(γ + I(a)).
  - Con a = 3,51: ρ(9,5263) ≤ 3,806·10⁻⁹.
  - Luego |κ₀′| ≤ 7,63·10⁻¹⁰ y C₀|κ₀′| ≤ 1,64·10⁻⁹.
  - Contraste: el método de LUMINA (9aab818) da ρ ≤ 8,57·10⁻⁹.

Ninguno de los dos términos es el obstáculo; juntos consumen < 0,000302·XV, ya descontado.

## 3. Descomposición por el mayor primo (Prop. A) [T]

Para n = N − p > 1 sean ℓ = P⁺(n) (orden canónico) y m = n/ℓ.

**Proposición A.**

**(a) Soporte.** β(n) = 0 si n > 1 y P⁺(n) < c.
- r_c(n) = 0, y no hay fibra b ≥ c ni primo de Chen q ≥ z que divida n.

**(b) n = 1.** Solo ocurre si N − 1 es primo. Aporta λ(1)β(1) = 1. Coste ≤ 1 = o(XV).

**(c) Cuadrados ℓ² ∣ n.**
- |U_b(m)| ≤ τ(m) y |U^{(q)}(m)| ≤ τ(m), luego |β(n)| ≤ 1 + 2ω(n)τ(n) ≤ N^{o(1)}.
- Los n < N con ℓ² ∣ n para algún primo ℓ ≥ c son ≤ Σ_{ℓ≥c} N/ℓ² ≤ N/c.
- Coste ≤ N^{1 − a_c + o(1)} = N^{0,905 + o(1)} = o(XV).

**(d) Clases no reducidas.** Si (m, N) > 1, un primo q ∣ (m, N) divide N − n = p, luego p = q.
- Hay a lo sumo ω(N) términos, con coste N^{o(1)}.
- Es también la única forma de que la congruencia ℓm ≡ N (mod d) deje de ser reducida.

**(e) Signo y peso bilineal.** Si ℓ² ∤ n, entonces λ(n) = −λ(m). Si además ℓ ≥ y, entonces

  β(ℓm) = β_N(m),

el mismo peso evaluado en m. Prueba:
- r_c(ℓm) = r_c(m) porque ℓ ≥ c.
- Toda fibra b ∈ [c, z) y todo q ∈ [z, y) que divida ℓm divide m, porque ℓ ≥ y.
- ℓ ∤ P(b) y ℓ ∤ P(z), así que U_b(ℓm/b) = U_b(m/b) y U^{(q)}(ℓm/q) = U^{(q)}(m/q). □

Las cajas d = b·e, q·e viven en m con sus mismos coeficientes: **la descomposición conserva los pesos en cajas**, sin usar (W-comb).

**(f) Identidad por franjas.** Sean

  A_m(N) := Σ_{ℓ>P⁺(m), ℓ∤m, ℓm<N} β(ℓm)·1_P(ℓ)·1_P(N − ℓm)   (con signo; A_m puede ser negativo),
  R_M := −Σ_{m∼M} λ(m)·A_m(N)   (M diádico).

Entonces R_c = [n = 1] + [ℓ² ∣ n] + Σ_M R_M.

Por (e), la parte con ℓ ≥ y es la forma bilineal

  R^{(≥y)} = Σ_{m<N/y} a_m · Σ_{ℓ ≥ max(y, P⁺(m)⁺), ℓm<N} 1_P(ℓ)·1_P(N − ℓm),   a_m := −λ(m)·β_N(m).

La parte con c ≤ ℓ < y (n y-liso) es también bilineal, pero con un corte de nivel que depende de ℓ:
- β(ℓm) = β_N(m) − ½U^{(ℓ)}(m) si ℓ ∈ [z, y);
- β(ℓm) = r_c(m) − U_ℓ(m) − Σ_{b∣m} U_b(m/b) − ½Σ_{q∣m} U^{(q)}(m/q) si ℓ ∈ [c, z).

**(g) Desigualdad unilateral exacta por franja.** Escríbase R_M = P_M − Q_M, donde:
- P_M es la suma de los términos −λ(m)β(ℓm)·1_P(ℓ)1_P(N−ℓm) > 0;
- Q_M es el valor absoluto de los negativos.

La meta equivale a

  Σ_M P_M ≤ Σ_M Q_M + (0,002079·XV − [n = 1] − [ℓ² ∣ n]),

y la versión «franja a franja» pide P_M ≤ Q_M + η_M·XV con Σ_M η_M ≤ 0,002079 − o(1).

**Verificación [N, exacta].** En los 4 casos del verificador (parte A, incluido el caso con los exponentes reales α = 9/80, η = 221/600, a_c = 0,095 y N = 4·10⁶) se comprueba con `assert`:
- (a), y (b)+(c)+(f) como identidad;
- ℓ = P⁺(n) de la criba independiente;
- λ(n) = −λ(m);
- (d), con p ∣ (m, N) en las 1–5 clases no reducidas de cada caso;
- (e) en 72 719 – 259 462 términos por caso.

## 4. Signos en una franja auténtica con m > 1 (Lema S) y primer déficit

**Franja.** 𝓕 = {m : z ≤ m < zy}, con zy = N^{α+η} = N^0,4808. Se apartan los m con q² ∣ m para algún q ≥ z: su coste es ≤ N^{1−α+o(1)} = N^0,8875+o(1), como en 3(c).

**Lema S.** Sea m ∈ 𝓕 sin cuadrados de primos ≥ z, ℓ = P⁺(n) ∤ m, y n = ℓm < N.
1. Si −λ(m)β(ℓm) < 0, entonces λ(m) = −1, Ω(m) ≥ 3 y β(ℓm) < 0.
2. Si m es primo, entonces −λ(m)β(ℓm) = β(ℓm) ∈ {0, ½, 1}.

*Prueba.*
- Un término negativo es (a) λ(m) = +1 con β > 0, o (b) λ(m) = −1 con β < 0.
- β > 0 obliga a n z-áspero con ρ₁(n) ≤ 1.
- Con Ω(m) par ≥ 2, n tiene ≥ 3 factores primos, todos ≥ z y distintos, porque no hay cuadrados de primos ≥ z: q² ∣ m está excluido y ℓ ∤ m.
- Como a lo sumo uno está en [z, y), al menos dos son ≥ y. Con cuatro o más factores harían falta tres ≥ y, y entonces n ≥ y³ = N^1,105 > N.
- Luego n = q₁q₂ℓ con q₁ ∈ [z, y) y q₂ ≥ y, y m ≥ q₁q₂ ≥ zy, fuera de 𝓕: (a) es vacío.
- En (b), Ω(m) impar: si m es primo ≥ z, n es z-áspero y β = W₀ ≥ 0. Luego Ω(m) ≥ 3.
- Para (2): n = ℓm es z-áspero y W₀ = 1 − ½(1_{m∈[z,y)} + 1_{ℓ∈[z,y)}). □

**Contraejemplo exacto si no se apartan los cuadrados [T].** N = 10⁶ (caso 1: α = 1/4, η = 0,36), p = 3167, n = 996 833 = 593·41², m = 41², λ(m) = +1:
- ρ₁(n) cuenta 41 una sola vez, luego β(n) = ½ > 0;
- el término es negativo y del tipo (a);
- el verificador registra 66, 0, 346 y 2812 términos de este tipo en los cuatro casos; todos quedan dentro del cubo apartado.

**Masas.**
- **[H], Hardy–Littlewood, unidades XV:** los m primos de 𝓕 aportan
  P_𝓕^prim = αe^γ·[½·ln-ratio(α, η) + ln-ratio(η, α+η)] = **+0,245596**,
  con ln-ratio(a, b) = ln(b/(1−b)) − ln(a/(1−a)). No es o(1).
- **[N], parte A del verificador:**

| Caso | P_𝓕^prim | P_𝓕^otros (λ(m) = +1, β < 0) | Q_𝓕 | Q/P | R_𝓕 = P − Q |
|---|---|---|---|---|---|
| N = 10⁶ (α = ¼) | +0,3604 | +0,2951 | 0,1203 | 0,18 | +0,535 |
| N = 1 999 998 (α = 0,3) | +0,3050 | +0,2891 | 0,0916 | 0,15 | +0,502 |
| N = 3 999 998 (α = 0,22) | +0,3516 | +0,2139 | 0,1019 | 0,18 | +0,464 |
| N = 4·10⁶, exponentes reales | +0,2837 | +0,0027 | 0,0010 | 0,003 | +0,285 |

**Primer déficit (franja con m > 1).**
- La desigualdad de franja P_𝓕 ≤ Q_𝓕 + η_𝓕·XV exige Q_𝓕 ≥ 0,245596 − 0,002079 = 0,2435·XV.
- Por el Lema S, Q_𝓕 solo contiene términos con Ω(m) ≥ 3 impar y β < 0. Dentro de 𝓕, los demás términos negativos no existen.
- **Ninguna cota inferior de Q_𝓕 está probada.** Sería una cota inferior de primos en {N − ℓm} con m de Ω impar ≥ 3, con la misma barrera de §5–§7.
- Además, en todos los juguetes Q_𝓕 < P_𝓕 por un factor ≥ 5.

El mecanismo «franja a franja» falla en la primera franja con m > 1 y masa no o(1):
- el saldo de la franja es positivo y de tamaño ≍ 0,25–0,5 XV;
- bajo HL, R ≈ κ₀′XV ≈ 0 solo porque esa masa se cancela **entre franjas**:
  - m = 1 (n primo): −αe^γ = −0,200371;
  - m primo: +0,260966;
  - n = q₁q₂ℓ con β = ½: −0,020765, con m ≥ zy;
  - los n no z-ásperos completan el total [H].

Es decir, la compensación necesaria acopla «N − p primo» con «N − p = ℓq», que es exactamente la paridad de Goldbach frente a Chen.

## 5. Teorema B: barrera de tipo I cuantificada para mayorantes y modelos restados [T, pendiente de auditoría]

**Medida de prueba (sobre enteros).** Sean:
- w = N^{ε_N} con ε_N = (log log N)⁻²;
- 𝔠_w = Π_{q<w}(1 − 1/q)⁻¹;
- g(n) = g_N(n) := (li(N)/N)·𝔠_w·r_w(N − n), para 1 ≤ n < N;
- ν := g·(1 + λ) ≥ 0.

g y ν son funciones sobre enteros; no se afirma nada sobre cómo se distribuyen los primos fuera de lo que prueba BV.

**Teorema B.** Sea B(n) = Σ_{d∣n} b(d) con:
- **(H1)** b(d) = 0 para d > N^{1−δ}, y |b(d)| ≤ τ(d)^C (δ y C fijos);
- **(H2) (Ev)** Σ_{p<N} B(N−p) = Σ_{n<N} B(n)g(n) + o(XV). Vale si b tiene soporte en d ≤ N^{1/2}L^{−K} (Lema B.1), o con cualquier teorema de distribución que admita esos módulos (p. ej. niveles de Lichtman o Maynard para pesos bien factorizables);
- **(H3)** B(n) ≥ β_{N,c}(n) para todo n < N con λ(n) = +1 y (N − n, P(w)) = 1.

Entonces

  Σ_{p<N} B(N−p) ≥ (𝔐 − |κ₀′| − o(1))·XV ≥ 0,14983·XV,

donde 𝔐 > 0,14983 es el término principal de tipo I de Σ_p w_N(N−p) (0fe600d).

En particular, considérese un mayorante de tipo I evaluable construido punto a punto, sin usar la primalidad de N − n. Es decir, B ≥ λβ en todo n con (N − n, P(w)) = 1, lo que implica (H3). La cota R_c ≤ Σ_p B(N−p) que produce es ≥ 0,14983·XV, **72 veces** la meta 0,002079.

Un B que solo mayorase en los n = N − p y fallase en una parte de sop g con masa ν no despreciable tendría que usar la primalidad de N − n: es el funcional de §6.

**Corolario B′ (restar un modelo).** Sea B₀ cualquier función con (H1)–(H2), sin condición de signo. Por ejemplo, un peso auxiliar que reproduce el principal local de dos o más franjas de signos opuestos. Sea B₁ con (H1)–(H2) que mayora el resto, B₁ ≥ λβ − B₀ en {λ = +1} ∩ sop g. Entonces B₀ + B₁ cumple (H3), y la cota obtenida R_c ≤ Σ_p (B₀ + B₁)(N−p) es ≥ 0,14983·XV.

Trabajar con λβ_{N,c} − B_N en lugar de con las normas de las franjas no cambia nada mientras el resto se acote con información de tipo I: **restar un modelo de progresiones reproduce la barrera de Selberg**, con la constante cuantificada.

**Lema B.1 (evaluabilidad).** Con (H1) y nivel ≤ N^{1/2}L^{−K}, se cumple (Ev).

*Prueba.*
- Σ_p B(N−p) = Σ_{(d,N)=1} b(d)·π(N; d, N) + O(N^{1/2+o(1)}), porque si (d, N) > 1 solo p ∣ (d, N) contribuye.
- Por BV con pesos τ^C (Cauchy–Schwarz), lo anterior es Σ_{(d,N)=1} b(d)·li(N)/φ(d) + O(N·L^{−A}).
- Por el lema fundamental con s = (K′ + 3)·log log N (cribas de nivel w^s = N^{o(1)}):
  Σ_{d∣n} g(n) = (li(N)/d)·Π_{q∣d, q<w}(1 − 1/q)⁻¹·(1 + O(e^{−s})) + O(w^s)   si (d, N) = 1.
  En los q ∣ d con q < w, la condición q ∤ N − n se cumple sola.
- La discrepancia con li(N)/φ(d) es el factor Π_{q∣d, q≥w}(1 − 1/q). Sumada con |b(d)|/φ(d), queda ≪ N·L^{K′}·(1/w + e^{−s}) = o(XV).
- Los d con un primo q ∣ (d, N), q ≥ w, tienen masa g ≪ N/(dL), pero contribuyen ≪ ω(N)·N·L^{K′}/w = o(XV) en total. □

**Lema B.2 (ortogonalidad de λ frente a tipo I).** Con (H1), a cualquier nivel ≤ N^{1−δ}, Σ_{n<N} B(n)λ(n)g(n) = o(XV).

*Prueba.*
- Lema fundamental: r_w(N−n) = Σ_{e∣(N−n, P(w))} λ⁺(e) − E(n), con 0 ≤ E(n) ≤ Σ_{e∣N−n}(λ⁺ − λ⁻)(e), soporte e ≤ w^s y |λ^±| ≤ 1.
- La parte con E se acota sin λ por Σ|B|·E ≪ N·L^{K′}·e^{−s} + N^{1−δ+o(1)} = o(XV).
- En el resto, n = dk y λ(dk) = λ(d)λ(k). Queda Σ_d b(d)λ(d)·Σ_e λ⁺(e)·Σ_{k<N/d, dk≡N (e)} λ(k).
- La última suma es λ en una progresión de módulo e′ ∣ e ≤ N^{o(1)} ≤ (N/d)^{1/2}·L^{−K}. La reducción a clases coprimas es exacta: si (a, e′) = r, entonces k = rk′.
- BV para λ (como para μ, con Siegel–Walfisz y la gran criba; constantes inefectivas) da Σ_{e≤w^s} max_a |Σ λ(k)| ≪ (N/d)·L^{−A}.
- Sumando en d: ≪ N·L^{K′−A} = o(XV). □

**Lema B.3 (parte λβ).** Σ_{n<N} λ(n)β(n)g(n) = κ₀′·XV + o(XV); en particular |·| ≤ (|κ₀′| + o(1))·XV.

*Prueba.*
- Las partes de fibra y de Chen de β son de tipo I: d = b·e ≤ D y d = q·e ≤ D_q < N^0,6, con |coef| ≤ ω(d). Por el Lema B.2 son o(XV).
- Queda Σ λ·r_c·g. Para n c-áspero, (n, e) = 1 para todo e ∣ P(w). Si (e, N) > 1, la clase n ≡ N (mod e) no contiene c-ásperos.
- Con el lema fundamental (la parte E, sin λ, como en B.2) y el Lema Ω′ (218e7b7) en progresiones de módulo e ≤ N^{o(1)}:
  - Ω′ se aplica con Siegel–Walfisz en el mayor primo, sustituido aquí por BV en promedio sobre e, porque e no es ≤ (log N)^A;
  - se compara con el total exacto, como exige 9aab818;
  - Σ_{n<N, c-áspero, n≡N (e)} λ(n) = (1/φ(e))·Σ_{n<N, c-áspero} λ(n) + error, con error sumable ≪ N·L^{−A}.
- Además Σ_{n<N, c-áspero} λ(n) = (N/log c)·ω_λ(1/a_c) + o(N/L), con ω_λ(u) = −ρ(u−1)/u.
- El producto 𝔠_w·Π_{q<w, q∤N}(1 − 1/(q−1)) frente a V_N(z) da, por Mertens, el factor e^γ·log z, que aporta el α de κ₀′.
- Total: e^γ(α/a_c)·ω_λ(1/a_c)·XV = κ₀′·XV. □

**Lema B.4 (parte β).** Σ_{n<N} β(n)g(n) ≥ Σ_{n<N} w_N(n)g(n) = (𝔐 + o(1))·XV.

*Prueba.*
- La desigualdad es (W-sem) con g ≥ 0.
- w_N es de tipo I con nivel < N^0,6. Para g, toda suma de tipo I de nivel ≤ N^{1−δ} se evalúa con las densidades locales de los primos, con las mismas discrepancias o(XV) que en el Lema B.1, y sin BV: g es explícita.
- Su término principal es el de 0fe600d, 𝔐 = LM₀ − Q₀ ∈ (0,14983631, 0,14983886). □

*Prueba del Teorema B.*
- Por (H3) y ν ≥ 0, con ν = 2g en {λ = +1} y ν = 0 en {λ = −1}:
  Σ B·ν = 2Σ_{λ=+1} B·g ≥ 2Σ_{λ=+1} β·g = Σ β·ν = Σ βg + Σ λβg.
- Por el Lema B.2, Σ Bν = Σ Bg + o(XV).
- Por (Ev) y los Lemas B.3–B.4:
  Σ_p B(N−p) = Σ Bg + o(XV) ≥ (𝔐 − |κ₀′|)·XV − o(XV). □

**Observaciones.**
1. **No es un traslado del modelo de Selberg.** ν es una medida sobre enteros, y el único contacto con los primos es (Ev) para la B concreta, probado por BV. No se afirma que (1 + λ(N−p))·1_P(p) cumpla axiomas de criba: la desigualdad final es sobre Σ_p B(N−p), una cantidad real.
2. **Ninguna hipótesis implica primos gemelos ni Goldbach.** Se usan:
   - BV para primos y para λ;
   - el lema fundamental;
   - Mertens;
   - el Lema Ω′;
   - el cálculo de 𝔐 de 0fe600d.
3. **(H3) es más débil que mayorar λβ en todo el soporte:** solo se pide B ≥ β donde λ = +1. El paso que el Teorema B no cubre es usar que N − n es primo más allá de sus densidades de divisibilidad, es decir, información de tipo II (§6).
4. **Lectura cuantitativa.** El nivel probado para cualquier método de tipo I es ≥ 0,14983·XV; el requerido es ≤ 0,002079·XV. Es un déficit de factor 72,07, independiente de N y del nivel admisible, siempre que el nivel sea ≤ N^{1−δ}.

## 6. El funcional genuino (Prop. F) [T]

Para ω: [1, N) → ℝ, sea 𝔉_N[ω] := Σ_{n<N} λ(n)·β_{N,c}(n)·ω(n). Entonces R_c = 𝔉_N[1_P(N − ·)]. Por la Prop. A(e), en la parte ℓ ≥ y

  𝔉_N^{(≥y)}[ω] = Σ_{m<N/y} a_m · Σ_{ℓ ≥ max(y, P⁺(m)⁺), ℓm<N} 1_P(ℓ)·ω(ℓm),   a_m = −λ(m)β_N(m).

Es una forma bilineal en (ℓ, m) antes de elevar al cuadrado, y procede de p = N − ℓm primo cuando ω = 1_P(N − ·).

**Proposición F.**

**(i)** ν⁺ := g(1 + λ) y ν⁻ := g(1 − λ) son ≥ 0. Para toda f de tipo I con (H1) y nivel ≤ N^{1−δ}:
- Σ f·ν⁺ = Σ f·ν⁻ + o(XV) = Σ f·g + o(XV), por el Lema B.2;
- si además el nivel es ≤ N^{1/2}L^{−K}, ambas son Σ_p f(N−p) + o(XV), por el Lema B.1.

**(ii)** 𝔉_N[ν⁺] − 𝔉_N[ν⁻] = 2·Σ β·g ≥ (2𝔐 − o(1))·XV ≥ 0,2996·XV, por el Lema B.4.

Las densidades de divisibilidad de {N − p}, incluso a nivel N^{1−δ}, no fijan R_c con precisión mejor que ±0,1498·XV. 𝔉 es un funcional genuino adicional:
- distingue ν⁺ de ν⁻ a través de la estructura bilineal (λ(ℓm) = −λ(m), con ℓ primo);
- exactamente esa estructura es la que la información de tipo I no ve.

**Qué haría falta probar.** Una cota unilateral de 𝔉_N[1_P(N − ·)] para un N fijo:
- es un problema binario (p + ℓm = N);
- el método del círculo pediría un supremo ≤ N^{1/2−ε} en arcos menores, y el tipo II da solo N^{1−δ};
- la criba conmutada da cota inferior 0 (§7);
- la dispersión es tarea de Codex.

**No se prueba aquí ninguna cota de 𝔉 en una franja auténtica**, así que el entregable mínimo pedido no se cumple. Lo que sí se prueba en una franja auténtica es el Lema U, del lado equivocado.

## 7. Lo que sí se prueba en la franja y el déficit de la criba conmutada

**Lema U [T dado BV para convoluciones [L]].**

  P_𝓕^prim := Σ_{q∈𝓕 primo} β_N(q)·#{ℓ > q primo : N − ℓq primo} ≤ (4·0,245596 + o(1))·XV = 0,9824·XV.

*Prueba.*
- Se criba la sucesión conmutada {N − ℓq} hasta √N con la cota superior de Selberg.
- Su nivel de distribución es N^{1/2}L^{−K}, por BV para convoluciones con ambas variables en rangos ≥ N^ε (Motohashi; Bombieri–Friedlander–Iwaniec).
- Las densidades locales coinciden con las de HL, y la cota superior es 2/θ = 4 veces lo esperado en cada subfranja de pesos ½ y 1. □

Es una cota probada del funcional en una franja real, pero del lado positivo: no compensa nada y **no libera presupuesto**.

**Déficit 2 (criba conmutada, parte C del verificador).** Para contar primos en una sucesión de tamaño ≍ N (la directa {N − p} o la conmutada {N − ℓm}) cribando hasta √N con nivel N^θ, la criba lineal da, en unidades del conteo esperado, el intervalo [2e^{−γ}f(2θ), 2e^{−γ}F(2θ)]:

| θ | s = 2θ | inferior | superior |
|---|---|---|---|
| 1/2 (BV) | 1 | 0 | 4 |
| 4/7 | 1,143 | 0 | 3,5 |
| 1 (límite) | 2 | 0 | 2 |
| 3/2 (formal) | 3 | 0,924 | 1,333 |

**Qué haría falta.**
- Compensar m = 1 (−0,2004) contra m primo (+0,2610) con error ≤ 0,002079 exige una cota inferior ≥ 1 − 0,002079/0,2004 = 0,9896 del conteo esperado de primos, y una superior con exceso ≤ 1 % para los P₂.
- La cota inferior ≥ 0,99 exige s ≥ 3,218, es decir **nivel N^1,609 > N**: imposible para información de tipo I, porque f(s) = 0 para s ≤ 2.
- Con lo probado (θ = ½), el intervalo es [0, 4].

El déficit 2 es la versión puntual, primo a primo, de lo que el Teorema B cuantifica para el peso completo.

## 8. Forma más débil que aún serviría (propuesta) [D]

Todas implican Goldbach para N grande vía §1.2. Ninguna está probada ni se usa.

- **(W1) Sesgo bilineal unilateral con los coeficientes concretos.** Para cada N par grande:
  Σ_m a_m Σ_ℓ 1_P(ℓ)·1_P(N − ℓm) ≤ Σ_m a_m Σ_ℓ 1_P(ℓ)·𝔊_N(ℓm) + 0,0020·XV,
  con a_m = −λ(m)β_N(m), ℓ como en la Prop. A(f) (incluida la parte y-lisa con su corte de nivel), y 𝔊_N el modelo de HL. Es la forma más débil que todavía tiene contenido distribucional: solo un lado, solo estos coeficientes, solo 1 % de la escala natural 0,2·XV.
- **(W2) Distribución tipo II de {N − ℓm} para un N fijo.** Para coeficientes acotados β_m con soporte en m ∼ M, N^ε ≤ M ≤ N^{1−a_c}:
  Σ_m β_m Σ_ℓ 1_P(ℓ)(1_P(N − ℓm) − 𝔊_N(ℓm)) = o(N/L²).
  Implica (W1).
- **(W3) Acoplamiento m = 1 / m primo.**
  #{p : N − p primo} ≥ Σ_{q≥z} β_N(q)·#{p : N − p = ℓq, ℓ > q} − (aportación HL de Ω(n) ≥ 3 y de los no z-ásperos) − 0,0020·XV.
  Es (W1) restringida a las dos franjas dominantes de §4.

Ninguna es un promedio en N, ni una condición sobre d = 1, ni un segundo momento en d.

## 9. Comprobaciones pedidas por LUMINA

- **Determinante.** Para m fijo, el par de formas (ℓ, N − mℓ) tiene determinante N ≠ 0.
  - Es admisible si y solo si m es impar.
  - En q ∣ m, la forma N − mℓ ≡ N (mod q) deja de ser reducida solo si q ∣ N: es la clase no reducida de la Prop. A(d), a lo sumo ω(N) términos.
  - En q ∤ m, el factor local es 1 − 2/q, o 1 − 1/q si q ∣ N, y reproduce 𝔖(N).
- **Clases no reducidas:** Prop. A(d) [T], verificado.
- **Coeficientes y congruencias legítimos preservan los pesos en cajas:** Prop. A(e) [T], verificado en > 7·10⁵ términos. Las cajas b·e, q·e viven en m con sus coeficientes originales.
- **Ninguna hipótesis implica primos gemelos ni Goldbach:**
  - Prop. A, Lema S, Teorema B, Prop. F y Lema U solo usan BV, el lema fundamental, Siegel–Walfisz/BV para λ, Mertens, Dickman y los cálculos certificados de 0fe600d/273bb89/9aab818.
  - (W1)–(W3) sí implican Goldbach y por eso se presentan solo como propuesta.
- **Desplazamiento móvil:** la única entrada sobre {N − p} es BV.
- **Masa no o(1):** la franja 𝓕 pesa 0,2456·XV [H]; no se sacrifica el presupuesto a una banda de densidad cero.

## 10. Presupuesto (unidades XV)

| Concepto | Valor | Estado |
|---|---|---|
| Margen conservador (0fe600d) | 0,00265 | [L] |
| − fibras b ≤ N^0,09 | → 0,002399 | certificado (273bb89) |
| − franja (N^0,09, N^0,095] (V′) | < 0,000301 → meta 0,002079 | certificado (9aab818), con (H-caja) |
| − arcos mayores con κ₀′ | ≤ 1,64·10⁻⁹ | [T, pend. auditoría] |
| n = 1, cuadrados, clases no reducidas | o(1) | [T] |
| **Liberado por esta nota** | **0** | Teorema B: los métodos de tipo I no bajan de 0,14983 |

## 11. Qué no se afirma y qué queda

- No se demuestra R_c ≤ 0,002079·XV para ningún N concreto ni para todo N grande. **No se demuestra Goldbach.**
- No se prueba ningún lema de compensación en una franja real: el Lema S y los datos muestran que dentro de la primera franja auténtica con m > 1 no hay masa de signo opuesto suficiente.
- El Teorema B está pendiente de auditoría:
  - en particular, la extensión del Lema Ω′ a módulos e ≤ N^{o(1)} por BV en promedio (Lema B.3);
  - y (W-sem) para la semilla y las cajas literales de 0fe600d [L-pend].
- Lo que queda abierto es exactamente (W1): una cota unilateral del funcional bilineal 𝔉 para un N fijo.

## Fuentes

- LUMINA, auditoría 9aab818 (rama revision/loc-efectivo-2026-12-10 y PR #1): `matematicas/loc_paridad_2026-12-12/LI_auditoria_residual_Dickman_banda.md`. V′ certificado; meta 0,002079.
- 0fe600d (LUMINA/Codex): margen 0,00265, pesos en cajas, término principal 𝔐. 273bb89: coste Dickman de las fibras ≤ N^0,09.
- Claude Code: investigacion-paridad-residual-conjunto-claude-code.md (16f4f7b, Rev. 1 218e7b7): Prop. 1–2, Lema Ω′, Prop. M′, Prop. V′. investigacion-goldbach-liouville-claude-code.md: E.1.
- [L] E. Bombieri (1965), A. I. Vinogradov (1965): teorema de Bombieri–Vinogradov. Y. Motohashi (1976); E. Bombieri, J. Friedlander, H. Iwaniec, Acta Math. 156 (1986): BV para convoluciones. J. Friedlander, H. Iwaniec, *Opera de Cribro* (AMS 2010): lema fundamental, criba lineal, F y f.
- [L] Transformada de Laplace de la función de Dickman: ∫₀^∞ ρ(u)e^{−su} du = exp(γ + ∫₀^s (e^{−t} − 1)/t dt) (p. ej. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, III.5).
- J. R. Chen (1973): conmutación y pesos de Chen.
