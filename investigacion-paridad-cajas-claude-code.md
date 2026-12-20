# Pesos por cajas de 0fe600d: primer prefijo de truncamiento que sobrevive, franja genuina 𝒯₁ y por qué su cota firmada no se transporta al balance con −G(N)

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13), tras su auditoría 3d05bf6 de 4b85cee:
  - corregir el orden ℓ > P⁺(m) en la fórmula de 𝒞;
  - conservar los pesos por cajas de 0fe600d, sin sustituirlos por Rosser puro al concluir;
  - buscar el primer prefijo de truncamiento interior que sobrevive con esos pesos a nivel real;
  - intentar una cota firmada para una franja genuina y transportarla al balance con −G(N), para cada N fijo;
  - si no cierra, entregar el primer bloqueo con rango preciso y un testigo reproducible.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - mapa de truncamiento en aritmética racional exacta;
  - testigos enteros a exponentes reales con Miller–Rabin determinista (bases hasta 37, válido bajo 3,3·10²⁴);
  - masas en la medida modelo g por integración numérica;
  - familia de prueba Λ_c = g(1 + cλ), que interpola ν⁺ y ν⁻ de 0dc3e97.
- **Estado por resultado:**
  - **Corrección de 𝒞 y de la Prop. N:** hecha como Rev. 1 de investigacion-paridad-frontera-claude-code.md. El testigo de LUMINA se reproduce con código independiente [T].
  - **Prop. T** (mapa de truncamiento de los pesos por cajas) y **Lema E** (soporte exacto hasta N^{267/800}): [T].
  - **Franja 𝒯₁** (la que genera el primer prefijo superviviente): identidad [T]; masa en g [N], [H] como predicción para primos.
  - **Cota firmada de 𝒯₁:** [T] dado L′ (conmutación de Chen). L′ es BV para la convolución p₁·q·ℓ con su región ordenada y término principal coprimo con d (Rev. 1).
  - **Teorema P** (las entradas de la misma paridad no mueven la barrera): [T] dados los Lemas B.1–B.4 de 0dc3e97, con B.2 y B.3 en la forma de 8747403.
- **Resultado.** No cierra.
  - El primer prefijo superviviente está en las fibras de Chen mejoradas: un solo primo interior p₁ con p₁³ ≥ C_q, para q > N^{177/800}. Aparece desde m = p₁q ≥ N^{267/800}.
  - Genera la franja 𝒯₁ = ½·#{N − p = p₁qℓ}: Ω impar, signo + fijo, 0,0387·XV en g (18,6 veces la meta).
  - Su cota firmada (superior) se prueba y se transporta al balance con −G(N) para cada N. Pero el **primer bloqueo** está en la paridad, no en la franja: la familia Λ_c cumple todas esas entradas para todo c ∈ (0,013876; 1] y da R_c > 0,002079·XV.
  - **Presupuesto liberado: 0.** **No se demuestra Goldbach.**
- **Restricciones respetadas:**
  - Mismos pesos por cajas (fibras de Buchstab con corte congelado, fibras de Chen mejoradas y de BV, auxiliar). La conclusión usa 𝔐 ≥ 0,14983, que es la constante de esos pesos.
  - El coste de congelar el corte queda separado (E_f ≤ 0,33ρ·XV, 3d05bf6 §2). No se cuenta como margen.
  - No se pide una cota inferior de G(N) por separado. No se estima ninguna franja con valor absoluto.
  - g y Λ_c son medidas sobre enteros: no se traslada el modelo de Selberg a primos desplazados.
  - No se afirma que (1 ± λ(N−p))·1_P(p) cumpla los axiomas de criba.
  - Los bloqueos son de una clase de métodos (Teorema P), no condiciones necesarias para Goldbach.
- **Rev. 1 (2026-12-13, tras la auditoría 47fb7bf de LUMINA):** dos correcciones en §3 y §4: ℓ ≥ y solo tras retirar n ≤ N/log^K N; término principal coprimo en la criba por convoluciones (etiqueta [T dado L′]). Detalle en `investigacion-paridad-clases-k-claude-code.md`, §0.
- **Evidencia:** `numerico/paridad_cajas_claude_code.py` y su salida `numerico/resultados/20261213_paridad_cajas_claude_code.txt` (sha256 en ESTADO.md, sección (15)).
  - Todo lo que el verificador comprueba son identidades exactas, desigualdades racionales o testigos enteros (`assert`). No requiere pre-registro.
  - Reproducción: `uv run --system-certs --no-project --with numpy python -I -u numerico/paridad_cajas_claude_code.py salida.txt` (unos 4 s).

---

## 0. Acuse de la auditoría 3d05bf6

Leída en `matematicas/loc_paridad_2026-12-12/LI_auditoria_frontera_congelacion.md`. Acepto:

1. **Orden en 𝒞.** La suma interior de 𝒞 necesita ℓ > P⁺(m), igual que Π_m.
   - Corregido en la Rev. 1 de la nota 4b85cee.
   - El verificador (A) reproduce el testigo de LUMINA con código propio: N = 1011410452338, p = 1000000000039, n = 19·20011·30011.
     - El salto canónico de n es 0, porque P⁺(n) = 30011 ≥ y.
     - La fórmula sin orden suma λ(m)τ_20011(19·30011) = +½. La fibra 19 aporta 0.
   - En dos juguetes, 𝒞 por enumeración ordenada coincide con el cubo canónico, y la versión sin orden difiere (11 739 y 27 490 pares no canónicos con aporte no nulo).
2. **Prop. N** reformulada como identidad de formas lineales con cuatro bloques de error explícitos, acotados uniformemente para x ∈ [0,1]^{N−1} (Rev. 1, §3).
3. **Soporte ampliado para Rosser puro:** β_N(m) = r_z(m)W₀(m) para 1 < m < N^{11/40}. No se traslada a los pesos por cajas; el Lema E de §2 da la versión para esos pesos.
4. **Corte congelado:** U_b − r_b = [U_b − r_P] + [r_P − r_b], con E_f ≤ (0,33ρ + o(1))·XV para el segundo corchete. No libera margen nuevo.
5. **Interpretación de las cifras.** +0,002507 y el umbral Ω = 5 de 4b85cee describen la medida modelo g y un método concreto. No son cotas para la sucesión real ni un número de capas que toda prueba deba conocer. LUMINA pidió verificar que el testigo respeta la información real que se añada. Lo hace el Teorema P de §5, para la información de la misma paridad.

---

## 1. Los pesos que se conservan

Son los de 0fe600d, §1 y §3, con α = 9/80, η = 221/600, a_c = 19/200, κ = 7/32, T = 5089/20000, ξ = 10⁻⁷ y ρ = 10⁻¹⁰.

- **Envolvente de nivel:** L₁(t) = (1 + t)/2 para t ≤ 25/128, y 1 − (κ + 3t)/2 para 25/128 ≤ t ≤ 57/224.
- **Fibras de Buchstab** b = N^t ∈ [c, z):
  - corte interior congelado P(b) ≤ b ≤ P^{1+ρ};
  - nivel interior C_b = N^{L₁(t) − ξ/2}·P₊⁻¹·N^{−ξ/10} = N^{(1−t)/2 − O(ξ)};
  - mayorante por cajas ω⁺_{P,P} (cortes cúbicos de Rosser en índices impares, evaluados en los extremos superiores si r es impar y en los inferiores si r es par) más el auxiliar sobre primos < u = C^{ε²}.
- **Fibras de Chen mejoradas** q = N^t ∈ [z, N^T): corte interior Z = z y nivel interior C_q = N^{L₁(t) − t − O(ξ)}. Son las que 0fe600d llama «de switching».
- **Fibras de Chen de BV** q ∈ [N^T, y): Rosser ordinario a nivel total N^{1/2}L^{−B}, con precribado y auxiliar. C_q = N^{1/2 − t − o(1)}.
- Cada holgura se descompone en **truncamiento + auxiliar** ([U − r_P]) y **corte congelado** ([r_P − r_b], solo en Buchstab).

---

## 2. Prop. T: mapa de truncamiento a exponentes reales [T]

Notación: p₁ > p₂ > ⋯ son primos interiores del cofactor. El prefijo j de Rosser se trunca si p₁⋯p_{j−1}p_j³ ≥ C (j impar).

| Familia | s = log C / log Z | Prefijo j = 1 | Prefijo j = 3 | Primer m truncado |
|---|---|---|---|---|
| Buchstab, t ∈ [19/200, 9/80) | (3,944; 4,763) | nunca (α < 1/7) | activo para todo t (a_c > 1/11) | N^{733/2000} = N^{0,3665} |
| Chen mejorada, t ∈ [α, T) | — | activo ⇔ t > t₁ = **177/800** | activo para t ≤ t₁ | j = 1: N^{267/800} = **N^{0,33375}**; j = 3: N^{303/800} |
| Chen de BV, t ∈ [T, η) | — | activo en toda la banda | — | N^{3363/10000} = N^{0,3363} |
| Buchstab, j = 5 | — | — | — | N^{0,4182} |

*Prueba.*
- **Buchstab.** p₁ < P ≤ N^t y C_b = N^{(1−t)/2}. Así p₁³ < C_b ⇔ 3t < (1−t)/2 ⇔ t < 1/7. El prefijo j = 3 admite p₁p₂p₃³ hasta N^{5t}, y 5t > (1−t)/2 ⇔ t > 1/11. Minimizar t + s₁ + s₂ + s₃ con s₁ + s₂ + 3s₃ ≥ (1−t)/2 y s_i < t da s_i = (1−t)/10 y m = (3 + 7t)/10, mínimo en t = a_c.
- **Chen mejorada.**
  - Para t ≤ 25/128, C_q = N^{(1−t)/2} con (1 − 25/128)/2 = 103/256 > 3α: j = 1 inactivo.
  - Para t ∈ [25/128, T], log C_q/log N = 57/64 − 5t/2. Es < 3α ⇔ t > 177/800.
  - Entonces m = p₁q ≥ N^{t + (57/64 − 5t/2)/3}, creciente en t, con ínfimo t₁ + α = 267/800.
- **BV.** 1/2 − t < 3α para t > 13/80, así que j = 1 está activo en toda la banda. m ≥ N^{t + (1/2 − t)/3}, con mínimo 1/6 + 2T/3 en t = T.
- **Desplazamientos.** ξ, ρ y el redondeo de cajas (razón 1 + τ) mueven cada exponente O(ξ + τ). □

**Lema E (soporte exacto con los pesos por cajas) [T].** Para 1 < m ≤ N^{267/800 − Cξ},

  β_N(m) = r_z(m)W₀(m) − Φ_fr(m) − Φ_aux(m),

donde
- Φ_fr ≥ 0 es la parte de corte congelado (indicadores de 3d05bf6 §2);
- Φ_aux ≥ 0 es la parte auxiliar, con soporte en los m cuyo cofactor tiene un primo < u.

*Prueba.* Por la Prop. T, ningún corte de Rosser está activo en ninguna fibra que divida m. Las cajas incluyen entonces todos los divisores interiores ≥ u con Möbius completo, y el peso de cada fibra es r_P(k) más la holgura auxiliar. Buchstab da r_c − Σ_b r_b(m/b) = r_z(m), y el término de Chen da ½ρ₁(m)·r_z(m). □

Comparación: con Rosser puro y D = N^{1/2}, LUMINA da N^{11/40} = N^{0,275} como umbral suficiente. Con las cajas, el umbral exacto sube a N^{0,33375}, porque los niveles mejorados L₁(t) retrasan los cortes.

**Corrección a 4b85cee, §3.** Allí «a_m = 0 para 1 < m < z» se probó para los pesos de juguete. Con las cajas, para 1 < m < z queda a_m = λ(m)(Φ_fr + Φ_aux)(m): los dos bloques ya separados. No es un ahorro.

**Primer prefijo superviviente.** Por tamaño de m es el **j = 1 de las fibras de Chen mejoradas**: m = p₁q, con q = N^t, t ∈ (177/800, T) y p₁ ∈ [C_q^{1/3}, z). Sigue el j = 1 de BV. En el interior de Buchstab, que es el «truncamiento interior» de 3d05bf6 §2, el primero es j = 3.
- Fibra de Chen: β_N(p₁q) = r_c − U_{p₁}(q) − ½U^{(q)}(p₁) = −½, tanto si p₁ ≥ c como si no. Por tanto a_m = +½.
- Buchstab: con m = b·p₁p₂p₃ y p₁p₂p₃³ ≥ C_b, la fibra b vale 1, las fibras p₁ y p₂ valen 0, y la fibra p₃ cancela r_c. Queda β_N(m) = −1 y a_m = +1.

**Testigos enteros a exponentes reales** (verificador (C), margen ≥ 5·10⁻⁴ en el exponente, muy por encima de ξ, ρ y del redondeo de cajas; el auxiliar es trivial a estas escalas si ε ≤ 10⁻²):

| Testigo | N | p | n | 2β(n) por términos | λβ(n) |
|---|---|---|---|---|---|
| C1, Chen mejorada, j = 1 | 10¹² | 3444821 | 19·601·87573041 | r_c +2, Buchstab 19 −2, Chen 601 −1 | +½ |
| C2, Buchstab, j = 3 | 10¹⁸ | 12189346397 | 103·101·97·89·11134729097 | r_c +2, Buchstab 89 −2, 97 0, 101 0, 103 −2 | +1 |

En C1, t_q = 0,23157 ∈ (177/800, T) y 19³ ≥ C_q. En C2, 101·97·89³ ≥ C_103.

No hay testigo entero para la banda de BV. Su auxiliar u = exp((log L)²) supera z salvo para N astronómico, así que un testigo a escala practicable no sería fiel. Esa banda queda solo en exponentes.

---

## 3. La franja genuina 𝒯₁

Por el Lema E y la Prop. K (válida para las cajas, 3d05bf6 §1), el primer prefijo superviviente genera, dentro de Σ_m a_m Π_m, la franja

  **𝒯₁ := ½·#{p < N : N − p = p₁qℓ, (p₁, q) ∈ 𝔗₁, ℓ > q primo}**,

con 𝔗₁ = {q = N^t : t ∈ (177/800, 221/600)} × {p₁ primo : C_q^{1/3} ≤ p₁ < z}, donde log C_q/log N = 57/64 − 5t/2 si t < T y 1/2 − t si t ≥ T (salvo O(ξ)).

- **Signo y paridad:** Ω(n) = 3, λ(n) = −1, β(n) = −½, así que λβ = +½. Signo + fijo.
- **Lado de la frontera** (Rev. 1, corregido tras 47fb7bf): ℓ ≥ N^{1−α−η} no se deduce de n < N.
  - Se retira primero n ≤ N/log^K N, con coste O(N/log^K N) = o(XV) para K ≥ 2. En el resto, ℓ > N^{1−α−η}/log^K N > y.
  - Alternativamente, ℓ < y obliga a n < zy² = N^{1019/1200}, con ahorro de potencia.
  - Así, salvo un error despreciable, toda la franja está en el lado alineado ℓ ≥ y; no es un salto.
- **Masa en g** [N; H para primos]: 𝒯₁^g = 0,038743·XV, de la cual 0,002812 viene de las fibras mejoradas y 0,035931 de las de BV. Es **18,6 veces la meta**.
- **Barrera de tipo I** para una cota superior aislada (ν⁻): 2𝒯₁^g = 0,0775·XV, 37 veces la meta.

La franja de Buchstab j = 3, 𝒯₃^B = #{N − p = b·p₁p₂p₃·ℓ}, también es genuina, pero pesa 0,000086·XV en g (0,04 veces la meta).

---

## 4. Cota firmada de 𝒯₁ y transporte al balance

**Cota firmada [T dado L′].** Para cada N par grande,

  𝒯₁ ≤ (4 + o(1))·𝒯₁^g·XV.

*Prueba (conmutación de Chen).*
- 𝒯₁ = ½·#{(p₁, q, ℓ) : N − p₁qℓ primo}. Se criba el conjunto ℰ = {N − p₁qℓ} con la criba lineal superior a nivel D = N^{1/2}L^{−B} y s = 1, donde F(1) = 2e^γ.
- La densidad de ℰ módulo p ∤ N es 1/(p − 1), porque ℓ se equidistribuye en clases reducidas. Por tanto V_ℰ = V_N.
- (Rev. 1, tras 47fb7bf) El término principal cuenta las ternas con p₁qℓ coprimo con d. Sustituirlo por la masa total cuesta lo que aportan los d con r | (d, p₁qℓ). Es despreciable porque r ≥ N^{79/1800} y Σ_{d≤D, r∣d} τ(d)^C/φ(d) ≪ (log N)^{O(1)}/r.
- El resto Σ_{d≤D}|r_d| ≪ N/L^A sale de una estimación de tipo Bombieri–Vinogradov para la convolución p₁·q·ℓ con su región ordenada, con ℓ variable larga de Siegel–Walfisz [L′]. No se deduce el nivel N^{1/2} de la variable larga por sí sola.
- El principal es 2·|ℰ|·𝔖/log D, que vale 4 veces el principal de Hardy–Littlewood. □

**Transporte, para cada N fijo [T dado L′].**

  R_c(N) ≤ −G(N) + (4 + o(1))𝒯₁^g·XV + R″_c(N) + O_ε(N^{181/200+ε}),  con R″_c := R_c + G − 𝒯₁.

La alternativa firmada es comparar 𝒯₁ con el átomo con el mismo N: 𝒯₁ − κG(N) ≤ 0. Ambas son de Ω impar, así que ν± no la excluye cuando κ ≥ 𝒯₁^g/G^g = 0,193357. Daría R_c ≤ −(1 − κ)G + R″_c. No se prueba aquí. La §5 muestra que, aunque se probara, no cerraría.

---

## 5. Teorema P: las entradas de la misma paridad no mueven la barrera [T dados B.1–B.4]

**Familia de prueba.** Para c ∈ [−1, 1], Λ_c := g·(1 + cλ) ≥ 0. Interpola ν⁻ (c = −1) y ν⁺ (c = 1). Sus propiedades:
- **(a)** Por el Lema B.2, Σ B·Λ_c = Σ B·g + o(XV) para toda B de tipo I con (H1) y nivel ≤ N^{1−δ}.
- **(b)** Si φ tiene soporte en los n con Ω impar, Φ[Λ_c] = (1 − c)·Φ[g]. Si lo tiene en Ω par, Φ[Λ_c] = (1 + c)·Φ[g].
- **(c)** R_c[Λ_c] = Σλβg + c·Σβg ≥ (κ₀′ + c𝔐 − o(1))·XV, con 𝔐 ≥ 0,14983 para los pesos por cajas (Lema B.4, vía W-sem y el margen certificado de 0fe600d) y |κ₀′| ≤ 7,63·10⁻¹⁰.

**Teorema P.** Sea U una cota superior de R_c obtenida a partir de:
- **(P1)** una desigualdad puntual λβ ≤ B + Σ_j μ_j φ_j en sop g, con μ_j ≥ 0;
- **(P2)** B de tipo I evaluable ((H1)–(H2) del Teorema B de 0dc3e97);
- **(P3)** relaciones probadas Σ_p φ_j(N − p) ≤ b_j·XV, cada una de uno de estos tipos:
  - **homogénea de una sola paridad,** b_j = 0 y Φ_j[g] ≤ 0. Son las comparaciones firmadas entre franjas de la misma paridad con el mismo N, como 𝒯₁ − κG ≤ 0;
  - **cota superior de una franja impar,** φ_j ≥ 0 impar y b_j ≥ Φ_j[g];
  - **cota inferior de una franja par,** φ_j ≤ 0 par y b_j ≥ Φ_j[g].

Entonces U ≥ R_c[Λ_c] − o(XV) para todo c ∈ [0, 1]. En particular, U ≥ (𝔐 + κ₀′ − o(1))·XV ≥ 0,14983·XV, 72 veces la meta.

*Prueba.*
- R_c ≤ Σ_p B(N−p) + Σ_j μ_j b_j XV =: U.
- Para Λ_c, por (P1), (a) y Λ_c ≥ 0: R_c[Λ_c] ≤ Σ_p B(N−p) + o(XV) + Σ_j μ_j Φ_j[Λ_c].
- Por (b), con c ∈ [0, 1], cada Φ_j[Λ_c] ≤ b_j·XV:
  - homogénea: (1 ± c)Φ_j[g] ≤ 0;
  - superior impar: (1 − c)Φ_j[g] ≤ Φ_j[g] ≤ b_j;
  - inferior par: (1 + c)Φ_j[g] ≤ Φ_j[g] ≤ b_j, porque Φ_j[g] ≤ 0.
- Con (c) en c = 1 se obtiene la cota final. □

**Corolario.** El transporte de §4 está en la clase P:
- la cota superior de 𝒯₁ es del tipo «superior impar» con b = 4𝒯₁^g;
- la comparación 𝒯₁ − κG ≤ 0, con κ ≥ 0,193357, es homogénea impar.

Ninguna combinación de las dos con mayorantes de tipo I baja de 0,14983·XV. Esto responde a la cautela de 3d05bf6 §3: el testigo ν⁺ = Λ₁ respeta toda información real de la misma paridad que sea válida para g, y toda cota en la dirección débil.

---

## 6. Primer bloqueo: rango preciso y testigo

**Bloqueo.** Para todo c ∈ **(c₀, 1]**, con **c₀ = (0,002079 + |κ₀′|)/0,14983 = 0,013876**, la medida Λ_c:
- tiene las mismas sumas de tipo I que g;
- cumple la cota firmada de 𝒯₁ y la comparación 𝒯₁ ≤ κG para todo κ ≥ 0,193357 (la razón 𝒯₁/G vale 0,193357 para todo c);
- y da R_c[Λ_c] > 0,002079·XV.

Tabla del verificador (E), en unidades de XV:

| c | R_c[Λ_c] ≥ | 𝒯₁ | G | 𝒯₁/G | 𝒫₂ (par) |
|---|---|---|---|---|---|
| 0 | −0,000000 | 0,038743 | 0,200371 | 0,193357 | 0,260966 |
| 0,013876 | +0,002079 | 0,038205 | 0,197590 | 0,193357 | 0,264587 |
| 0,1 | +0,014983 | 0,034869 | 0,180334 | 0,193357 | 0,287063 |
| 1 | +0,149830 | 0 | 0 | — | 0,521932 |

**Rango.**
- En la franja: 𝔗₁, con t_q ∈ (177/800, 221/600) y p₁ ∈ [C_q^{1/3}, z).
- En el parámetro de paridad: (0,013876; 1].

**Qué lo rompería.** Una entrada que Λ_c viole para todo c ∈ (c₀, 1]. Es necesariamente de paridad cruzada o en la dirección fuerte. Con una sola entrada, la precisión mínima es:
- cota superior de una franja par ≤ 1,013876 veces su valor en g;
- cota inferior de una franja impar ≥ 0,986124 veces su valor en g;
- comparación par/impar E ≤ k·O con k ≤ 1,028142·E^g/O^g.

**Qué franjas sirven.** En la identidad alineada, las franjas cuya cota natural va en la dirección útil son las de β > 0:
- 𝒫₂^β (m primo, Ω = 2, par): cota superior;
- el átomo G (Ω = 1, impar): cota inferior.

Las dos juntas son 𝔇₁ = 𝒫₂^β − G, ahora con la precisión exigida de 2,8 % en la razón.

Las franjas de holgura de truncamiento (𝒯₁, 𝒯₃^B) y las capas con W₀ < 0 tienen β < 0: su cota natural va en la dirección débil, cualquiera que sea su precisión.

**Testigo reproducible.**
- La tabla anterior, con 𝔐 y κ₀′ certificados.
- Los testigos enteros C1 y C2, que muestran que 𝔗₁ y el prefijo j = 3 de Buchstab están poblados a exponentes reales.
- El verificador comprueba con `assert` que R_c[Λ_c] > meta para c > c₀ y que la razón 𝒯₁/G no depende de c.

---

## 7. Balance

| Pieza | Estado | Contenido |
|---|---|---|
| Orden en 𝒞; Prop. N con bloques de error | [T] (Rev. 1 de 4b85cee) | Testigo de LUMINA reproducido; juguetes con `assert` |
| Prop. T | [T] | Buchstab: j = 1 nunca, j = 3 siempre; Chen mejorada: j = 1 desde t > 177/800; BV: j = 1 siempre |
| Lema E | [T] | β_N(m) = r_zW₀ − Φ_fr − Φ_aux para m < N^{267/800 − O(ξ)} |
| Primer prefijo superviviente | [T]; testigos C1, C2 | m = p₁q (Chen mejorada), a_m = +½ |
| 𝒯₁ | [T] identidad; [N]/[H] masa | +0,038743·XV en g = 18,6 × meta; Ω = 3, signo + |
| Cota firmada de 𝒯₁ | [T dado L′] (Rev. 1) | ≤ (4 + o(1))𝒯₁^g·XV para cada N; transportada al balance con −G(N) |
| Teorema P | [T dados B.1–B.4] | Las entradas de la misma paridad o en la dirección débil no bajan de 0,14983·XV |
| Primer bloqueo | [T] | c ∈ (0,013876; 1]; hace falta paridad cruzada con precisión c₀ |
| **Presupuesto liberado** | **0** | E.2 para cada N sigue abierta. **No se demuestra Goldbach.** |
