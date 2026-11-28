# Doc 131 — Aceptación del informe (P-NEAR) de Claude Code: (P-NEAR) y (P-FAR) refutadas, (P-MASS) muere por incompatibilidad, y el reemplazo es (NEG-δ); corrección del artefacto de selección de niveles en los docs 123b/128a/129a

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación de
los docs 122a, 123b, 125a, 128a, 129a y 130.
**Origen:** informe de Claude Code
(`verificacion-pnear-frontera-claude-code.md`, con script
`pnear_exploracion_claude_code.py` y salida en el PC),
contrastado por Muse con la maquinaria propia de la serie
(`contraste_pnear_cc.md`). Este doc acepta el informe y
registra sus consecuencias sobre el inventario (H2).
**Etiquetas:** [T] = teorema, [M] = medición en ventana,
[P] = pendiente.

## 0. Veredictos

| Afirmación | Estado | Base |
|---|---|---|
| Teorema de fibras completas (CC) | [T] aceptado | prueba §1 + fórmula exacta 141/141 |
| (P-NEAR) | **REFUTADA [T]** | cota inferior §1, cociente → ∞ |
| (P-FAR) | **REFUTADA [T]** | masa → 0,0414 > 0 contra Q_c → 0, §2 |
| (P-MASS) ∧ (NET-CUT) | incompatibles [T] | SM = Snet + SP, §3 |
| (P-MASS) | muere | la medición favorece al neto, §3 |
| (NEG-δ) | [P], reemplazo de (P-MASS) | identidad §4; medición ≤ 0,024·Q_c |
| «neto ≤ 0,093·Q_c» (123b/128a/129a) | artefacto de selección | marco completo: 0,27–0,39·Q_c, §5 |
| (EXT-NET) con constante ~0,1 | refutada en ventana [M] | §5 |
| (EXT-NET) con constante O(1) | plausible [P] | salida de r = 5, 7 + rebanada ω = 1, §5 |
| Contraste de Muse (2 checos) | REPRODUCEN | §6 |
| Reproducción de 129a/129b por CC | íntegra | §6 |

La pareja mínima de la banda alta queda **(EXT-NET) +
(NEG-δ) ⟹ (BAND-δ-HI′)**. Goldbach sigue abierta.

---

## 1. El teorema de fibras completas y la refutación de (P-NEAR) [T]

**Teorema (Claude Code).** Sea p₀ un conductor primo de la
capa y 𝒬 = {q ∈ 𝒫 : q³ ≥ L}. Por el lema de ventana del doc
125a, todo q ∈ 𝒬 cumple q > p₀ y p₀q < L. Para q₁ ∈ 𝒬,
**toda la fibra** q₁·d″ cae en Near(p₀), donde d″ recorre
los libres de cuadrados con primos menores que q₁, coprimos
con p₀ y con p₀q₁d″ < L. *Prueba:* λ(q₁d″) ≥ q₁³ ≥ L, luego
p₀·λ(d′) ≥ L y d′ ∉ V̂; en la lista fusionada de p₀q₁d″ el
primo mayor es q₁, y q₁³ ≥ L, luego d′ ∉ V; p₀d′ < L por
construcción. ∎

La masa con signo de cada fibra es −(1/(q₁−1))·T(q₁), con
T(q₁) = Σ_{d″} μ(d″)/φ(d″): una suma de Möbius truncada —
la reagrupación por el complemento d″ del doc 129, ejecutada
en cada conductor primo. La parte de ω par de las fibras
(d″ con ω impar) entra entera en P_near:

P_near(p₀) ≥ Σ_{q₁∈𝒬} (1/(q₁−1)) ·
  Σ_{q₂ < min(q₁, L/(p₀q₁))} 1/(q₂−1).

A niveles u_L → 2 el factor interior es una suma de Mertens
hasta z^c con c ≥ 1/3, y se obtiene la cota inferior

**Σ_capa P_near/φ ≥ log(3/2)·log(4/3)·(ln ln z + O(1)),**

frente a Q_c ~ 1,72/ln z: el cociente crece como
0,068·ln z·ln ln z → ∞. **(P-NEAR) es falsa** [T]: no está
abierta, está refutada.

**Fórmula exacta [T + M].** P_near(p₀) = PA + PB, con PA la
parte de fibras y PB la parte de fallo en la posición 3
(q₁³ < L ≤ p₀q₁³), verificada en fracciones exactas en
**141/141** conductores primos de capa (z = 29…151); la
fracción PA/P_near va de 0,50 a 1,00 (mediana 0,64). La
cota inferior por fibras de Σ_capa P_near/φ/Q_c a u_L ≈ 2
crece: 0,185 (z = 151) → 0,364 → 0,740 → 1,087 → 1,498
(z = 10⁶); el máximo de P_near/Q_c en los marcos crece en
cada paso de z: 0,073 (37) → 0,183 (53) → 0,300 (71) →
0,350 (83) → 0,657 (151).

**Precisión de alcance.** La caracterización de P_near en
conductores primos como doble suma sobre pares (doc 128a
§1) es [T] solo mientras L/p₀ < 5005, lo que en la capa
equivale a **z ≤ 292**; para z mayores entran cuádruples.
Y el «sin emparejamiento con M» del 128a es literalmente
cierto (no hay biyección), pero la estructura que cancela
es la fibra multiplicativa: M_near⁽¹⁾, P_near, M_near⁽³⁾,
… son términos de una misma suma de Möbius por fibra. En
ventana T(q₁) ∈ [0,38; 1,00] (mediana 0,58): las fibras
son cortas y la cancelación de Möbius aún no actúa.

## 2. (P-FAR) también es falsa [T]

Los pares q₁ > q₂ > z^{3/4} son lejanos para todo primo de
capa, porque L/p₀ < z^{3/2}. Además tienen μ = +1. Su masa
tiende a **½·log²(4/3) = 0,0414** por conductor. Así,
Σ_capa P_far/φ → constante > 0, mientras Q_c → 0:
**(P-FAR) es falsa** [T] por la misma vía que (P-NEAR),
sin necesidad de fibras.

## 3. La incompatibilidad estructural: muere (P-MASS), no el neto [T]

SM = Snet + SP es una identidad. Por tanto

**(P-MASS) ∧ (NET-CUT) ⟹ (OUT-MASS) absoluta,**

y la (OUT-MASS) absoluta es falsa desde el doc 125a
(refutación asintótica en el régimen u_L ≈ 2). Luego
(P-MASS) y (NET-CUT) **no pueden valer a la vez**: la
descomposición (P-MASS) ⟺ (P-FAR) + (P-NEAR) del doc 128a
partía una cantidad que no es acotable por separado. La
medición favorece sistemáticamente al neto (el defecto
permanece pequeño en todos los marcos, §§5–6), así que la
falsa es (P-MASS). La ruta con signo nunca necesitó P
acotada por separado: necesita el neto, y — vía §4 — la
parte negativa de δ.

## 4. El reemplazo: (NEG-δ) [P]

Identidad [T]: Σ_capa δ⁺/φ = ℬ_ext + Σ_capa δ⁻/φ. Por
tanto

**(EXT-NET) + (NEG-δ) ⟹ (BAND-δ-HI′),**

donde **(NEG-δ) [P]:** Σ_capa δ⁻/φ ≤ C·Q_c.

Medición de Claude Code [M]: Σ_capa δ⁻/φ ≤ **0,024·Q_c**
en todo lo corrido (z = 53…151), sin crecimiento, y
≤ 0,0117 en el marco completo de z ≤ 71. δ < 0 existe en
la capa desde z = 53 (10 conductores en z = 53; 49 en
z = 71): en z = 53 las instancias están en niveles altos
u_L ≈ 4, con E_Rem = −1/24 (p. ej. L = 7890481,
r = 20539, δ = −0,0795); en z = 61…71 el máximo de
Σ δ⁻/φ está en u_L ≈ 2,1 (0,0102 / 0,0117 / 0,0090·Q_c).
Esto corrige el «toda instancia de capa tiene exceso > 0»
de los docs 120a/122a: vale solo en los niveles medidos
allí. La parte negativa existe pero es pequeña en todo lo
medido: (NEG-δ) es el residuo correcto, no (P-NEAR).

## 5. El artefacto de selección de niveles (corrección a mis docs)

El «neto ≤ 0,093·Q_c en su peor nivel» de los docs 123b,
128a y 129a — y la «planitud de C(z)» del 123b — medían
solo los **4 niveles capados** más cercanos a u_L = 2, más
el nivel grande. En el **marco completo** (los 60 niveles),
el neto ℬ_ext/Q_c alcanza:

| z | máx ℬ_ext/Q_c | instancia | u_L | en los 4 capados |
|---|---|---|---|---|
| 53 | 0,2656 | L = 1756 | 1,882 | 0,0867 |
| 61 | 0,2963 | L = 1721 | 1,812 | 0,0455 |
| 67 | 0,3106 | L = 1731 | 1,773 | 0,0492 |
| 71 | 0,3239 | L = 1759 | 1,753 | 0,0526 |
| 83 | 0,3608 | L = 1738 | 1,688 | 0,0401 |
| 101 | 0,3925 | L = 2190 | 1,667 | 0,0386 |
| 151 | 0,3895 | L = 4281 | 1,667 | 0,1346 |

Confirmado por fuerza bruta en fracciones exactas para
z ≤ 61. Lo cargan los **conductores primos pequeños** en
los niveles más bajos (en z = 151, L = 4281: r = 5 aporta
0,192; r = 7, 0,106; r = 11, 0,052; r = 13, 0,040). El
absoluto SM/Q_c del marco completo también crece:
0,196 → 0,705 (z = 37…71) → 1,217 (z = 151), como predice
el 125a; el máximo nunca está en u_L ≈ 2. Incluso en los
niveles capados la cancelación extremos ↔ externos deriva
hacia arriba (neto 0,106–0,135 en z = 137…151).

**Lectura de rescate [P].** Los conductores 5 y 7 salen
de la capa asintóticamente: u_5 → 5/3 > 3/2 cuando
z > 5⁶. Y la rebanada ω = 1 de Σ Π/φ/Q_c está acotada por
log(10/3)/M_∞ ≈ 1,036 [T, doc 118a]. Por eso (EXT-NET)
con una constante **O(1)** es plausible — pero **no con
~0,1**, y en ventana la cota crece. La constante correcta
de (EXT-NET) queda por determinar.

**Dos precisiones más.** (a) El «nivel grande»
L = z⁵//5 de los docs 123b, 125a, 128a y 129a **no está
en ℒ_A**: s = 5 < z y u_L ≈ 4,6 > 4. Su efecto es nulo
(aporta ≤ 0,0005·Q_c), pero no debe presentarse como
nivel del marco. (b) «Toda instancia de capa tiene
exceso > 0» (120a/122a) vale solo en los niveles medidos
(cf. §4: δ < 0 desde z = 53).

## 6. Mi contraste independiente

Contraste puntual de Muse con la maquinaria propia de
la serie (docs 110/120a/123b), sin código de Claude Code
(`contraste_pnear_cc.md`, script `contraste_pnear_cc.py`):

- **La instancia del marco completo reproduce al dígito.**
  z = 53, L = 1756 (u_L = 1,8817), capa COMPLETA sin
  selección: 3 conductores; Σ_capa δ/φ = 0,113023 con
  Q_c = 0,425519 ⇒ **ℬ_ext/Q_c = 0,2656**, con aportes
  r = 5 → 0,1428·Q_c, r = 7 → 0,0818·Q_c,
  r = 11 → 0,0411·Q_c (5 y 7 suman el 84,6 %).
- **La fibra del teorema cae entera en Near.** Con
  p₀ = 5 y q₁ = 13 ∈ 𝒬(5), la fibra {13, 91, 143}
  (generados = chequeados = 3) clasifica entera en
  Near(5), fuera de V⁽⁵⁾ y de V̂⁽⁵⁾, y su parte μ = +1
  suma en fracciones exactas 1/72 + 1/120 = **1/45**,
  idéntica al término PA cerrado (1/12)(1/6 + 1/10):
  **diferencia exactamente 0**.
- **Matices honestos.** La fibra verificada es pequeña
  (3 elementos): el checo valida el *mecanismo* del
  teorema, no su contenido asintótico. Y el checo 1 usa
  la maquinaria flotante de la serie (error ~1e-15 en las
  identidades de control), coincidiendo con la fracción
  exacta de Claude Code en los 4 decimales que él imprime.
- **Reproducción de 129a/129b por Claude Code: íntegra.**
  129a (K0/K1/K2) al dígito en los 15 niveles. 129b con
  generación propia y sin submuestreo: control **29337
  generadas / 26995 chequeadas / 678 con Rem** — coincide
  con la re-ejecución completa del propio 129b (objetivo:
  3259/3210/887; formas de Rem 35/55/77; E_Rem > 0 en
  ninguna; ω = 3 en ninguna fibra). Queda así cerrada la
  reproducibilidad que la auditoría del doc 129 dejaba
  pendiente.

## 7. Inventario (H2) actualizado

- **(FC-2)** [P].
- **(EXT-NET)** [P] — Σ_capa δ/φ = ℬ_ext ≤ C·Q_c con
  constante O(1) por determinar (no ~0,1, §5); su
  estructura interna sigue siendo la forma (NET-CUT″)
  entre-fibras del doc 130.
- **(NEG-δ)** [P] — nuevo, §4. Con (EXT-NET) forma la
  pareja mínima de la banda alta.
- **(BAND-LOW-NONDEG)** [P].
- **(SLAB-V′)** [P], con la familia (POS) y el estrato 5
  cerrado [T].
- **(P-NEAR), (P-FAR), (P-MASS): REFUTADAS [T]** (§§1–3).
- **(EREM-SIGN′)** [P] — fuera de la ruta del neto
  (doc 129); subsiste solo como cuestión del signo de
  E_Rem para L/r > 27625.

*Goldbach fuerte sigue abierta.*
