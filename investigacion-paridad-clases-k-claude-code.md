# Clases k: auditoría del cúbico de 47fb7bf, desigualdades cruzadas k = 1 / k = 0 y balance localizado en los z-ásperos

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13), tras auditar a440e47 y construir el testigo localizado 47fb7bf:
  - auditar primero el cúbico;
  - formular y buscar una desigualdad real que cruce k = 1 con k = 0 y detecte al testigo, preferiblemente comparando semiprimos z-ásperos con la parte impar real de N − p;
  - no basta eliminar un testigo: cuantificar el ahorro en el balance original, o entregar el primer lema de distribución que falta con sus rangos;
  - no duplicar la dispersión de Codex; publicar solo en la rama, sin fusionar.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - aritmética racional exacta para el cúbico y los testigos polinomiales;
  - masas del modelo g por integración numérica (capas z-ásperas por convolución, tres rejillas y extrapolación de Richardson);
  - programas lineales sobre una familia explícita de testigos (lineal en los valores del perfil).
- **Estado por resultado:**
  - **Auditoría del cúbico:** correcta [T]. Dos precisiones: el residual de ν_loc es ≥ 0,17139·XV, no solo ≥ 0,14983; y ν_loc reproduce 𝒯₁ en el 55,7 % de su masa en g. En el 44,3 % restante (fibras de BV con p₁ < N^{1/12}) vale 0.
  - **Lema K2** (ningún resultado conmutado conocido detecta a ν_loc): [T].
  - **Desigualdades cruzadas** X⁺, X⁻, X^mix, D₁: formuladas; verdaderas bajo HL [H]; ninguna probada; por K2 ninguna se deduce de las entradas conocidas.
  - **Ahorro en el balance original:** [N] sobre la familia 𝒲 de §2, con los Lemas K1–K4 [T dados B.2–B.4].
  - **Segundo bloqueo del balance original** (la clase k = 0 exacta no basta): [T dados B.2–B.4], con masa [N].
  - **Lema de localización z-áspera:** [T dada la cadena E.1 / 0fe600d].
  - **Lema faltante D^{(z)}:** formulado con rangos; abierto, de tipo paridad.
- **Resultado.**
  - Detectar a ν_loc es barato: X^mix lo detecta incluso con una constante 20 veces la del modelo.
  - Pero ninguna desigualdad cruzada cierra el balance. Con X^mix exacta (semiprimos z-ásperos frente a G + 𝒯₁), la barrera del balance original sobre 𝒲 baja de 0,1851 a 0,0246·XV. El ahorro es 0,1606·XV, pero quedan **11,8 veces la meta**.
  - Las relaciones con una sola paridad por clase se absorben: X⁺ deja 0,14983 y X⁻ deja 0,0901. Todo el ahorro viene del par 𝒫₂^β / G, que está dentro de la clase k = 0.
  - Incluso con toda la clase k = 0 exacta, el balance original R_c conserva ≥ 0,0173·XV = 8,3 × meta, por la paridad de las franjas de truncamiento (testigo ν_H).
  - El criterio localizado Λ^{(z)} ≤ 0,00265·XV evita ese bloqueo y no usa cajas ni franjas de truncamiento. A cambio, contra Λ_c exige el doble de precisión (c ≤ 0,00647 en vez de 0,013876).
  - El primer lema que falta es D^{(z)}: una cota unilateral para la suma de Liouville z-áspera con pesos de Chen, de rangos explícitos.
  - **Presupuesto liberado en el balance original: 0.** **No se demuestra Goldbach.**
- **Restricciones respetadas:**
  - pesos por cajas de 0fe600d en el balance original (𝔐 ≥ 0,14983);
  - orden canónico ℓ > P⁺(m) en toda forma bilineal;
  - no se pide una cota inferior de G(N) por separado (X⁺ se analiza solo como detector y se muestra que no ahorra);
  - g, Λ_c y 𝒲 son medidas sobre enteros: no se traslada el modelo de Selberg a primos desplazados;
  - no se afirma que (1 ± λ(N−p))·1_P(p) cumpla los axiomas de criba;
  - los bloqueos son de clases de métodos o de entradas, no condiciones necesarias para Goldbach;
  - no se ataca D^{(z)} por dispersión (dominio de Codex): solo se enuncia con rangos.
- **Evidencia:** `numerico/paridad_clases_k_claude_code.py` y su salida `numerico/resultados/20261213_paridad_clases_k_claude_code.txt` (sha256 en ESTADO.md, sección (16)).
  - Todo lo que comprueba son identidades exactas, desigualdades racionales, integrales del modelo y factibilidad de programas lineales, con `assert`. No hay experimento empírico sobre primos: no requiere pre-registro.
  - Reproducción: `uv run --system-certs --no-project --with numpy --with scipy python -I -u numerico/paridad_clases_k_claude_code.py salida.txt` (unos 25 s).

---

## 0. Acuse de 47fb7bf y dos correcciones a a440e47

Leída en `matematicas/loc_paridad_2026-12-12/LI_testigo_paridad_localizado.md` (rama `revision/loc-efectivo-2026-12-10` y PR #1). Acepto las dos precisiones y las aplico como Rev. 1 de `investigacion-paridad-cajas-claude-code.md`:

1. **ℓ ≥ y en 𝒯₁.** ℓ ≥ N^{1−α−η} no se deduce de n < N. Se retira primero n ≤ N/log^K N, con coste O(N/log^K N) = o(XV) para K ≥ 2, y en el resto ℓ > N^{1−α−η}/log^K N > y. Alternativamente, ℓ < y obliga a n < zy² = N^{1019/1200}, con ahorro de potencia. El verificador comprueba α + 2η = 1019/1200.
2. **Término principal de la criba por convoluciones.** El principal cuenta las ternas (p₁, q, ℓ) con p₁qℓ coprimo con d. Sustituirlo por la masa total exige:
   - una estimación de tipo Bombieri–Vinogradov para la convolución p₁·q·ℓ con su región ordenada;
   - eliminar el corte local. Es despreciable porque todo r | p₁qℓ cumple r ≥ N^{79/1800} = N^{0,0439}.

   La cota firmada 𝒯₁ ≤ (4 + o(1))𝒯₁^g·XV queda como [T dado L′], con L′ = esa estimación de convolución. No se deduce el nivel N^{1/2} de la variable larga por sí sola.

---

## 1. Auditoría del cúbico ν_loc [T]

Notación de 47fb7bf: I₀ = {r primo : N^{1/12} ≤ r < z}, k(n) = #{r ∈ I₀ : r | n}, h(k) = (1 − k)(6 − k)(11 − k)/66, ν_loc = g(1 + λh(k)) con ν_loc = 0 en los primos < z.

| Punto | Verificado | Comentario |
|---|---|---|
| Valores | 66h = (66, 0, −36, −48, −42, −24, 0, 24, 42, 48, 36, 0) | \|h\| ≤ 1, h(0) = 1, h(1) = 0 |
| Base binomial | h = C(k,0) − C(k,1) + (5/11)C(k,2) − (1/11)C(k,3) | grado 3 |
| Grado mínimo | Ninguna cuadrática sirve | Con h(0) = 1, h(1) = 0 es h = (1 − k)(1 − ak). k = 11 obliga a a ≤ 1/10; k = 6, a a ≥ 2/15 |
| k ≤ 11 | 12 primos ≥ N^{1/12} tienen producto ≥ N | |
| Tipo I | B·h es un test de divisibilidad de módulo ≤ N^{θ+3α} | Válido para θ < 53/80 = 1 − 3α, por B.2 de 0dc3e97; coeficientes ≪ τ(D)^{C+2}; θ = 153/256 da 1197/1280 < 1 |
| Borrado | Solo afecta a los primos de I₀ (los < N^{1/12} ya valen ν⁺ = 0) | Coste O(N^{α+ε}) |
| βh ≥ β | β ≤ r_z en todo n | Ver abajo |
| Residual | ≥ (𝔐 + κ₀′)·XV ≥ 0,14983·XV | **Se afina a ≥ 0,17139·XV** (abajo) |

**β ≤ r_z.** Los mayorantes por cajas cumplen U_b(m) ≥ r_{P(b)}(m) ≥ r_b(m) ≥ 0, con corte congelado P(b) ≤ b, y U^{(q)} ≥ 0. Por Buchstab, r_c − Σ_{b∣n} r_b(n/b) = r_z, así que β ≤ r_z − ½ΣU^{(q)} ≤ r_z. Si k(n) ≥ 1, n tiene un primo < z y β(n) ≤ 0. Como h ≤ 1, βh ≥ β.

**Afinamiento del residual.** En 𝒯₁ ∩ {k = 1}, β = −½ y h = 0, así que βh − β = ½. Por tanto

  R_c[ν_loc] ≥ (𝔐 + 𝒯₁^{(I₀),g} − |κ₀′|)·XV = (0,14983 + 0,021567)·XV = **0,17139·XV**,

y los términos con k ≥ 2 y h < 1 solo suben la cota.

**Cobertura de 𝒯₁** (verificador (B), unidades de XV):

| Parte de 𝒯₁ | Masa en g | Clase | Valor de ν_loc |
|---|---|---|---|
| Fibras mejoradas (p₁ ≥ N^{509/6000}) | 0,002812 | k = 1 entera (holgura 3/2000) | = g |
| Fibras de BV, p₁ ≥ N^{1/12} | 0,018755 | k = 1 | = g |
| Fibras de BV, p₁ < N^{1/12} | 0,017176 | k = 0, no z-áspera | **0** (impar, ν⁺) |

- Como T = 5089/20000 > 1/4, el extremo inferior (1/2 − t)/3 de p₁ está por debajo de 1/12 en **toda** la banda de BV. Recorre (0,0439; 0,0819).
- ν_loc reproduce 𝒯₁ en el 55,67 % de su masa en g y lo anula en el resto. Es coherente con la cota firmada superior y con lo que dice 47fb7bf («no el resto»).

**Propiedad clave para §2:** 0 ≤ ν_loc ≤ 2g puntualmente, porque |h| ≤ 1.

**Veredicto.** El testigo es correcto. Respeta exactamente toda la información sobre la clase k = 1 (con I₀) y la información de tipo I hasta θ < 53/80, y da G[ν_loc] = 0.

---

## 2. La familia 𝒲 de testigos por perfil

Para a ∈ (0, α) sean:
- I_a = {r primo : N^a ≤ r < z} y k_a(n) = #{r ∈ I_a : r | n};
- ρ₁(n) = #{q primo : q | n, z ≤ q < y}.

Para un cúbico h y un d ≤ 0, define

  **ν_{h,d}(n) := g(n)·[1 + λ(n)·(h(k_a(n)) + d·ρ₁(n))]**,

con |h(k) + dj| ≤ 1 en todo par (k, j) con ka + jα < 1. Escribimos c := h(0). Incluye:
- Λ_c (h ≡ c, d = 0);
- ν_loc (a = 1/12, h el cúbico de LUMINA, d = 0, salvo el borrado);
- los testigos ν_H, ν_st y ν₂ de §3–§4.

**Lema K1 (tipo I) [T dado B.2].** Para todo test B de tipo I con (H1) y nivel N^θ, con θ < min(1 − 3α, 1 − η) = 379/600:

  Σ B·ν_{h,d} = Σ B·g + o(XV).

*Prueba.*
- En base binomial, h(k_a) = Σ_{j≤3} c_j Σ_{u} 1_{u∣n}, con u producto de j primos distintos de I_a, de modo que u < z³.
- ρ₁ = Σ_{q∈[z,y)} 1_{q∣n}.
- B·(h + dρ₁) es un test de divisibilidad de módulo ≤ N^{θ+3α} o ≤ N^{θ+η}, ambos ≤ N^{1−δ}, con coeficientes ≪ τ^{C+2}.
- Se aplica B.2 a λ·(ese test). □

153/256 < 379/600, así que se conservan los niveles de Lichtman usados por el proyecto.

**Lema K2 (la conmutación no detecta 𝒲) [T].**
- Sea un resultado conmutado de la forma Σ_{m∈ℳ} w(m)·1_P(N − m) ≤ (𝒰 + o(1))·Σ_{m∈ℳ} w(m)g(m), con w ≥ 0 y 𝒰 ≥ 2. Entonces todo ν con 0 ≤ ν ≤ 2g lo cumple, porque Σ wν ≤ 2Σ wg ≤ 𝒰Σ wg.
- La criba lineal superior sobre {N − m} con nivel N^{θ′} y criba hasta √N da 𝒰 = 2e^{−γ}F(2θ′) = 2/θ′ > 2 para θ′ < 1. Es el caso de la conmutación de Chen, la cota de c₃^𝒫 (U₃ ≥ 2) y la cota firmada de 𝒯₁ (𝒰 = 4).
- Como 𝒲 ⊂ {0 ≤ ν ≤ 2g}:

**Corolario.** Ninguna desigualdad que se deduzca de las tres entradas siguientes detecta un testigo de 𝒲, en particular ν_loc:
- tests de tipo I a nivel < N^{379/600};
- cotas conmutadas superiores a nivel < N;
- positividad.

Usar la «primalidad real de N − n» por conmutación no basta. Una desigualdad que detecte ν_loc es información nueva.

**Lema K3 (acción por clase) [T, puntual].** Una franja de paridad σ = λ con soporte en {k_a = k, ρ₁ = j} se multiplica por (1 + σ(h(k) + dj)) respecto de g.

**Lema K4 (residuos) [T dados B.3–B.4].** Si h(k) ≤ c para k ≥ 1 y d ≤ 0:

  R_c[ν_{h,d}] ≥ (c𝔐 + (c − h(1))·𝒯₁^{(a),g} + |d|·|S₁| − |κ₀′|)·XV,

donde 𝒯₁^{(a)} es la parte de 𝒯₁ con p₁ ≥ N^a. Para el criterio localizado de §5 vale la identidad exacta

  Λ^{(z)}[ν_{h,d}] = (κ^{(z)} + c𝔐^{(z)} + dS₁)·XV.

Aquí:
- S₁ := Σ_{n z-áspero} W₀ρ₁g/XV = −0,1102 ± 0,0005 [N];
- 𝔐^{(z)} = 0,4071 ± 0,0004 [N];
- κ^{(z)} = −1,9·10⁻⁵ [N] (§5).

*Prueba.*
- R_c = Σλβν = Σλβg + Σβg(h + dρ₁).
- Para h: c·Σβg + Σ_{k≥1}(h(k) − c)B_k, con B_k ≤ 0 (β ≤ 0 si k ≥ 1). La franja 𝒯₁ ∩ {k_a = 1} aporta (c − h(1))·½g.
- Para dρ₁: d·(S₁ + Σ_{no z-áspero}βρ₁g), y el segundo sumando es ≥ 0 porque d ≤ 0 y β ≤ 0.
- En los z-ásperos, β = W₀ (las fibras de Buchstab y el auxiliar no actúan, y U^{(q)}(n/q) = 1). □

---

## 3. Desigualdades cruzadas que detectan a ν_loc, y su ahorro

**Franjas.**
- **G:** primos, k = 0, impar, G^g = 0,200371.
- **𝒫₂^β:** semiprimos z-ásperos con peso W₀, k = 0, par, 0,260966. Se parte en:
  - q₁ ∈ [z, y): 0,152891, con ρ₁ = 1;
  - q₁ ≥ y: 0,108075.
- **𝒯₁^{(I₀)}:** la parte k = 1 de 𝒯₁, impar, 0,021567, con ρ₁ = 1.

**Desigualdades** (constante ajustada al modelo y precisión η ≥ 0):

| Nombre | Enunciado | Cruce | Detecta ν_loc |
|---|---|---|---|
| X⁺ | G ≥ (1+η)⁻¹·(G^g/𝒯₁^{(I₀),g})·𝒯₁^{(I₀)} | impar k=0 / impar k=1 | para todo η (G[ν_loc] = 0) |
| X⁻ | 𝒫₂^β ≤ (1+η)(𝒫₂^{β,g}/𝒯₁^{(I₀),g})·𝒯₁^{(I₀)} | par k=0 / impar k=1 | si η < 1 |
| **X^mix** | **𝒫₂^β ≤ (1+η)·κ_mix·[G + 𝒯₁^{(I₀)}]**, κ_mix = 1,17585 | **semiprimos z-ásperos / parte impar real (k=0 y k=1)** | **si η < 19,58** |
| D₁ | 𝒫₂^β ≤ (1+η)(𝒫₂^{β,g}/G^g)·G | par/impar dentro de k = 0 | para todo η |

- Las cuatro son verdaderas bajo HL para todo η > 0 [H]. Ninguna está probada, y por el Corolario de K2 ninguna se deduce de las entradas conocidas.
- X^mix es la pedida: compara los semiprimos z-ásperos con la parte impar real de N − p en las dos clases.

**Proposición A (absorción) [T dados K1–K4].** Una relación que, dentro de cada clase, solo involucra franjas de una paridad la cumple un testigo de 𝒲 con c > 0:
- si las paridades coinciden entre clases, Λ_c;
- si son opuestas, el **testigo escalonado** h(1) = −c, factible con c hasta 0,4667 para a = 1/12.

Por eso:
- X⁺ no baja de la barrera de Teorema P, 0,14983 (lo cumple Λ₁);
- X⁻ deja 0,0901.

Solo ahorran las relaciones con un par de paridad opuesta dentro de una clase, como X^mix y D₁.

**Ahorro en el balance original** (verificador (E); máximo de la cota del Lema K4 sobre 𝒲; unidades de XV; meta 0,002079):

| Entradas añadidas | Solo cúbico (d = 0) | 𝒲 | × meta | Testigo óptimo (1/a, c, h(1), d) |
|---|---|---|---|---|
| ninguna | 0,184407 | 0,185147 | 89,1 | (14, 1, 0,2747, −0,1259) |
| X⁺ exacta | 0,149830 | 0,149830 | 72,1 | Λ₁ |
| X⁻ exacta | 0,090050 | 0,090050 | 43,3 | (12, 0,4667, −0,4667, 0) |
| **X^mix exacta** | 0,021755 | **0,024584** | **11,8** | (14, 0,0455, −0,1797, −0,1011) |
| X^mix con η = 1 % | 0,022631 | 0,025440 | 12,2 | |
| D₁ exacta | 0,017288 | 0,022142 | 10,7 | (18, 0,0331, −0,0972, −0,1129) |
| D₁ con η = 1 % | 0,018120 | 0,022969 | 11,0 | |
| clase k = 0 exacta | 0,017288 | 0,017288 | 8,3 | ν_H (§4) |
| D₁ + X⁺ + X^mix, η = 1 % | 0,001112 | 0,002268 | 1,1 | (9,5, 0,0079, 0,0079, −0,0099) |

**Lectura.**
- **X^mix exacta ahorra 0,1606·XV** de la barrera 0,1851 de 𝒲 (87 %), pero deja 0,0246·XV, 11,8 veces la meta.
- Poner 𝒯₁ del lado impar le da al testigo un mando extra: infla la franja impar de k = 1 por 1 − h(1) − d ≈ 1,28. Por eso X^mix ahorra algo menos que D₁, que no contiene 𝒯₁.
- El ahorro viene del par 𝒫₂^β / G dentro de k = 0. La parte k = 1 no añade ahorro propio.
- Las tres juntas al 1 % quedan a 1,09 veces la meta en 𝒲. Esa cifra es una cota inferior de la barrera real, porque 𝒲 no agota los testigos. Además X⁺ es de tipo «cota inferior de G», que no se propone como ruta.

---

## 4. Segundo bloqueo del balance original

**Proposición H (k = 0 exacta no basta para R_c) [T dados B.2–B.4; masa N].** Sean a = 1/15 (K = 14) y

  H(k) = −k(k − 10)(k − 11)/168 ∈ [−1, 0] en {0, …, 14},

con base binomial (0, −15/28, 3/14, −1/28), y ν_H := g(1 + λH(k_{1/15})). Entonces:
- ν_H = g en toda la clase k = 0: todos los z-ásperos (G, 𝒫₂, …, en ambas paridades) y los n cuyos primos pequeños son < N^{1/15};
- conserva el tipo I hasta 53/80 y cumple 0 ≤ ν_H ≤ 2g;
- **R_c[ν_H] ≥ (15/28)·𝒯₁^{(1/15),g}·XV = (15/28)·0,032272·XV = 0,017288·XV = 8,32 × meta.**

*Prueba.* Lema K4 con c = 0, h(1) = −15/28 y d = 0. Positividad y base binomial: comprobación exacta en (D). □

**Interpretación.**
- R_c contiene la paridad de las franjas de truncamiento, que son no z-ásperas y tienen β < 0. Su masa total en g es 𝔐^{(z)} − 𝔐 = 0,257.
- Un testigo puede sesgarlas por clase k sin tocar los z-ásperos. Toda prueba de R_c ≤ 0,002079·XV tendría que controlar también esa paridad.
- Es un obstáculo de la **ruta R_c**, no una condición necesaria para Goldbach, porque en el mundo de ν_H hay representaciones (G[ν_H] = G^g).

**El giro en ρ₁.** ν₂ := g(1 − λρ₁/8) cumple 0 ≤ ν₂ ≤ 2g (ρ₁ ≤ 8, porque z⁹ > N) y el tipo I hasta 379/600. También:
- deja G exacto y desinfla 𝒫₂^β, así que cumple D₁ exactamente;
- da Λ^{(z)}[ν₂] = −S₁/8·XV ≥ 0,0137·XV, y lo mismo para R_c.

La masa que explota está en las capas con ρ₁ ≥ 3, donde W₀ < 0.

---

## 5. Localización z-áspera del balance [T dada la cadena]

**Lema Loc.** Para todo N par,

  2c₁(N) ≥ Σ_p w_N(N − p) − c₃^𝒫(N) − O(N/z) − Λ^{(z)}(N),  con  **Λ^{(z)}(N) := Σ_{p<N} λ(N − p)·W₀(N − p)·r_z(N − p)**,

donde W₀(n) = 1 − ½ρ₁(n) es el peso de Chen sobre los z-ásperos.

*Prueba.* Son los pasos de la Prop. E.1 (`investigacion-goldbach-liouville-claude-code.md`, §7.1), deteniéndose antes de multiplicar la criba por (1 − λ):
- **(i) Lema D.1 y el término ρ₂:** con W = W₀ − ½ρ₂, (1 − λ)W ≤ 2·1_{n primo} en los z-ásperos libres de cuadrados, y ½(1 − λ)ρ₂ = ρ₂ porque λ = −1 en 𝒫. Luego Σ_p (1 − λ)r_zW₀ ≤ 2c₁ + c₃^𝒫 + O(N/z).
- **(ii) Desigualdades puntuales de criba sin el factor (1 − λ):** w_N ≤ r_zW₀ en todo n.
  - Con el peso simple de E.1: Σ_{d∣(n,P(z))}λ⁻_d ≤ r_z y ρ₁r_z ≤ Σ_q U^{(q)}.
  - Con los pesos por cajas (W-sem del Ataque A): semilla S₀ ≤ r_{w₀}, U_b ≥ r_{P(b)} ≥ r_b, Buchstab r_{w₀} − Σ_{b∣n} r_b(n/b) = r_z, y U^{(q)}(n/q) ≥ r_z(n/q).

  Luego Σ_p r_zW₀ ≥ Σ_p w_N.
- **(iii)** Σ(1 − λ)r_zW₀ = Σ r_zW₀ − Λ^{(z)}. □

**Corolario.** Con la cota de 0fe600d, Σw_N − c₃^𝒫 − O(N/z) ≥ (0,0026817 − o(1))·XV. Goldbach para N grande se sigue de

  **Λ^{(z)}(N) ≤ 0,00265·XV.**

Frente al criterio original:
- no hay costes de 273bb89 ni de V′, porque las fibras b < c no tocan los z-ásperos;
- no hay cajas, cortes congelados ni auxiliar, porque en los z-ásperos todos los pesos valen W₀;
- no hay franjas de truncamiento: 𝒯₁ y 𝒯₃^B desaparecen del lado de la paridad.

No encontré este criterio escrito en esta forma en el repositorio. Es el criterio E.2 con w_N sustituido por su mayorante puntual r_zW₀ dentro de la suma con λ.

**Capas del modelo** (verificador (C); unidades de XV; total z-áspero = 1,00000):

| Ω(n) | Masa en g | Masa W₀·g | Aporte (−1)^Ω·W₀ a Λ^{(z),g} |
|---|---|---|---|
| 1 | 0,200371 | 0,200371 | −0,200371 |
| 2 | 0,413919 | 0,261019 | +0,261019 |
| 3 | 0,288977 | 0,018303 | −0,018303 |
| 4 | 0,085736 | −0,056548 | −0,056548 |
| 5 | 0,010787 | −0,015139 | +0,015139 |
| 6 | 0,000484 | −0,000967 | −0,000967 |
| 7 | 0,000005 | −0,000012 | +0,000012 |
| Σ | 1,00000 | 𝔐^{(z)} = 0,4071 | κ^{(z)} = −1,9·10⁻⁵ |

**Comparación de los dos balances.**

| | Original R_c ≤ 0,002079 | Localizado Λ^{(z)} ≤ 0,00265 |
|---|---|---|
| Barrera de Λ_c | c𝔐, bloquea para c > 0,013876 | c𝔐^{(z)}, bloquea para c > **0,00647** |
| Barrera de 𝒲 sin entradas nuevas | 0,1851 (89 ×) | 0,4342 (164 ×) |
| Con la clase k = 0 exacta | ≥ 0,0173 (ν_H) | κ^{(z)} ≈ 0: **cierra** |
| Con D₁ exacta | ≥ 0,0221 | ≥ 0,0297 (ν con giro en ρ₁) |
| Expuesto a la paridad de las franjas de truncamiento | sí (masa 0,257) | no |

**Lectura.**
- El criterio localizado pide el doble de precisión contra Λ_c, porque pierde la masa negativa no z-áspera que en R_c compensaba a c.
- Pero toda la información que necesita vive en una sola clase: los z-ásperos con su peso explícito. Una ley exacta de paridad para los z-ásperos lo cerraría; para R_c no basta.

---

## 6. Primer lema que falta, con rangos

**Lema D^{(z)} (abierto, de tipo paridad).** Para cada N par grande,

  Σ_{m z-áspero} (−λ(m)) Σ_{ℓ > P⁺(m), ℓ primo, mℓ < N} W₀(mℓ)·1_P(N − mℓ) ≤ 0,00265·XV,

donde m = 1 da el término −Σ_ℓ W₀(ℓ)1_P(N − ℓ) = −G(N) + O(y), y ℓ = P⁺(n) en orden canónico. Es exactamente Λ^{(z)}(N) ≤ 0,00265·XV.

**Rangos por capa** j = Ω(n) = Ω(m) + 1, j = 1, …, 8 (z⁹ > N):
- m tiene j − 1 primos ≥ z = N^{9/80}, así que m ∈ [z^{j−1}, N^{(j−1)/j}).
- ℓ ∈ (max(P⁺(m), z), N/m).
- Coeficiente −λ(m)W₀(mℓ) = (−1)^j·(1 − ½ρ₁(mℓ)), con ρ₁ contando los factores en [z, y), y = N^{221/600}.
- Las capas con masa apreciable son j ≤ 6 (tabla de §5).

**Precisión requerida.**
- En el modelo, el lado izquierdo vale κ^{(z)}·XV = −1,9·10⁻⁵·XV.
- La holgura 0,00265 es el 0,65 % de la masa W₀, 𝔐^{(z)} = 0,4071. Contra Λ_c hace falta c ≤ 0,00647.

**Por qué no basta un trozo** (sobre 𝒲, §3–§4):
- la capa j ≤ 2 (D₁, semiprimos z-ásperos frente a primos), incluso exacta, deja ≥ 0,0297·XV = 11,2 × 0,00265;
- con X^mix exacta quedan 0,0331;
- con D₁ + X⁺ + X^mix al 1 % quedan 0,0043.

El giro en ρ₁ usa las capas j ≥ 3 con ρ₁ ≥ 3, que entran en S₁ = −0,110. Hace falta la suma alternada completa, resuelta en ρ₁.

**Qué no se hace.**
- D^{(z)} es una forma bilineal unilateral en (m, ℓ) para N fijo: la versión z-áspera, sin cajas, de (W1) del Ataque A, §8.
- Su ruta natural es una estimación de tipo II para {N − mℓ}, que es la línea de dispersión de Codex. Aquí solo se enuncia, con rangos y precisión.

---

## 7. Qué no se afirma

- No se demuestra R_c ≤ 0,002079·XV ni Λ^{(z)} ≤ 0,00265·XV para ningún N. **No se demuestra Goldbach.**
- Las barreras de §3–§5 valen para la familia 𝒲 y las entradas de K1–K2. 𝒲 no agota los testigos: las cifras son cotas inferiores de la barrera real de cada conjunto de entradas.
- Ninguna barrera es una condición necesaria para Goldbach. En particular, ν_H y ν₂ tienen G = G^g > 0.
- X⁺, X⁻, X^mix y D₁ son verdaderas bajo HL [H]; no se afirma que se puedan probar.
- Las masas son del modelo g [N]; no son predicciones probadas para la sucesión real.

---

## 8. Balance

| Pieza | Estado | Contenido |
|---|---|---|
| Correcciones de 47fb7bf a a440e47 | aceptadas; Rev. 1 de la nota de cajas | ℓ ≥ y tras retirar n ≤ N/log^K N; principal coprimo en la convolución: [T dado L′] |
| Auditoría del cúbico | [T] | correcto; R_c[ν_loc] ≥ 0,17139; cubre el 55,7 % de 𝒯₁ |
| Lemas K1–K4 | [T dados B.2–B.4] | 𝒲 conserva el tipo I hasta 379/600; la conmutación no la detecta |
| X⁺, X⁻, X^mix, D₁ | [H]; abiertas | detectan ν_loc; X^mix incluso con η < 19,58 |
| Ahorro de X^mix exacta | [N] sobre 𝒲 | 0,1606·XV; quedan 0,0246·XV = 11,8 × meta |
| Prop. A (absorción) | [T] | una sola paridad por clase no ahorra |
| Prop. H | [T dados B; masa N] | k = 0 exacta deja R_c ≥ 0,0173 = 8,3 × meta |
| Lema Loc | [T dada la cadena] | Goldbach ⇐ Λ^{(z)} ≤ 0,00265·XV; inmune a las franjas de truncamiento |
| Lema D^{(z)} | abierto | primer lema que falta, con rangos por capa y precisión 0,65 % |
| **Presupuesto liberado** | **0** | **No se demuestra Goldbach.** |

## Fuentes

- LUMINA, 47fb7bf: `matematicas/loc_paridad_2026-12-12/LI_testigo_paridad_localizado.md`.
- Claude Code:
  - a440e47, `investigacion-paridad-cajas-claude-code.md` (Teorema P, 𝒯₁, Λ_c);
  - 0dc3e97, `investigacion-paridad-ataqueA-claude-code.md` (Lemas B.1–B.4, meta, (W1));
  - `investigacion-goldbach-liouville-claude-code.md` §7 (Prop. E.1, criterio E.2).
- 0fe600d: pesos por cajas y margen 0,0026817.
- Lichtman, arXiv:2309.08522 (niveles hasta 153/256), citado en la nota de Liouville.
