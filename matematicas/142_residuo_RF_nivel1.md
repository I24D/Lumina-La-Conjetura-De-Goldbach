> **PRECISIÓN METODOLÓGICA (doc 146,
> 2026-11-29; auditoría de Lumina Chat a los
> docs 143/144).** La palabra «exacta» de
> este doc se aplica al marco y a la
> reagrupación por fibras: F(d), a(d), h(d)
> y las identidades de suma se calculan en
> fracciones exactas y cierran con
> diferencia racional 0. En cambio
> R_F(d) = F(d) − K_∞·h(d)·ℓ(d) involucra
> K_∞ (producto de Euler con cola
> logarítmica) y logaritmos: **los valores
> de R_F y sus agregados — en particular
> Σ_d a(d)R_F(d) = +4,137420·Q_c — son una
> medición numérica de alta precisión, no
> una identidad racional.** Los docs 144/145
> ya separan lo exacto (F, el estrato, la
> reescritura) de lo medido (R_F vía el
> modelo). El texto original no se altera.

# Doc 142 — Primera medición exacta de R_F(d) en un
# nivel: el residuo geométrico de fibra no es ruido
# pequeño, y su signo ponderado en el nivel es un
# artefacto de 10 fibras de λ pequeño

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″), marco único d″ (138 §4).
**Pieza:** R_F del reparto de tres objetos del
doc 141 §4 — ejecución del diseño (P0)–(P2) del
doc 141 §5. **Naturaleza:** medición exacta
(fracciones) en UN nivel; ningún enunciado
asintótico. **Etiquetas:** [T] identidad
verificada; [M] medición de este doc.

## 0. Veredicto

En el nivel (z, L) = (53, 2585) — el del doc 132,
reconstruido íntegro — el residuo geométrico
R_F(d) = F(d) − K_∞·h(d)·ℓ(d), con ℓ y K_∞ en la
normalización declarada en §1, cumple:

**(i) NO es despreciable:** Σ_d a(d)R_F(d) =
+4,137420·Q_c, unas 8 veces el propio neto del
nivel (ℬ_ext^{ne} = −0,511867·Q_c, exacto). La
opción (a) del diseño queda descartada en este
nivel.

**(ii) Su signo ponderado NO es un signo
sistemático distribuido:** el agregado +4,14·Q_c
es el artefacto de la sobreestimación del modelo
de clase en solo **10 fibras con λ(d) < L**
(d = 5 y d = 7 solos aportan +4,44·Q_c); las
otras 8 177 fibras aportan −0,030·Q_c. Con la
variante de borde ℓ₁ (§1) el total pasa a
+7,06·Q_c: el agregado depende de la convención
de borde en las fibras λ ≥ L. Un nivel no es una
ley (§3).

**(iii) Lo robusto entre variantes:** R_F es un
objeto O(1) por fibra (como anticipó el piloto
del 141 §5): en las 10 fibras donde el modelo es
no nulo, |R_F|/(K_∞hℓ) tiene mediana 0,84 y
máximo 1,73 — el residuo es del orden del propio
modelo, no una corrección pequeña; y R_F(d) > 0
en 8 181 de 8 187 fibras, sin correlación con
μ(d) (tabla §2). La forma de clase (F1)/(F2) no
describe F fibra a fibra en este nivel: el modelo
ponderado total es −4,649·Q_c contra un neto real
de −0,512·Q_c (sobreestima ×9,1, cargada en las
fibras de λ pequeño, donde (C2)/(C3) — la
geometría de la capa, con solo 3 conductores en
este nivel — domina sobre la ventana de Mertens).

## 1. (P0) El marco reconstruido y las definiciones

Nivel: z = 53, L = 2585, vía `build_level` del
doc 129a (maquinaria de los docs 110/120a/123b sin
tocar). Parámetros: Q_c = 0,4255188228;
|capa| = 3 conductores (los de `layer_records`:
u_r ≥ 1, V̂ ≠ {1}); |𝒩(L)| = 7 159.

Definiciones operativas (declaradas, sin ajuste):
- **F(d)** exacto por la definición del doc 130a
  §1: suma de 1/φ(r′) sobre los pares (n, r′) con
  n ∈ 𝒩(L), r′ | n, (C1) r′ libre de cuadrados
  (automático), (r′, d) = 1 (automático), r′ > 1;
  (C2) r′ ∉ capa; (C3) n = r′d ∈ 𝒩(L); d = n/r′.
  Acumulado en fracciones exactas vía conteos
  enteros por (d, φ(r′)).
- **a(d)** = μ(d)/φ(d) exacto; **h(d)** =
  ∏_{p|d}(1 + 1/(p(p−1)))^{−1} exacto (fracción).
- **λ(d)**: `lam_of_pf` del doc 113 (presupuesto).
- **ℓ(d)**: la del doc 141 §5 / 136 §1:
  ℓ₀(d) := máx(0, ln(L/λ(d))). Variante de borde
  (136 §1(ii), §3: en λ(d) ≥ L la longitud es la
  del borde del marco): ℓ₁(d) := ℓ₀(d) si
  λ(d) < L, y ln z si λ(d) ≥ L. Se reportan ambas.
- **K_∞**: la normalización de la serie (136 §1),
  K_∞ = ∏_p (1 + 1/(p(p−1))) = 1,9435963051
  (producto sobre los 78 498 primos ≤ 10⁶; cola en
  log ≤ 8·10⁻⁸; = ζ(2)ζ(3)/ζ(6)).
- **D** = z² = 2 809 (corte del doc 141 §4) para
  el desglose d ≤ D / d > D.

**Cobertura (generados = chequeados, sin
muestreo):** n de 𝒩(L) generados = chequeados =
7 159; pares externos no extremos generados =
chequeados = 1 508 650; fibras d ≥ 2 con F(d) > 0:
**8 187**, todas calculadas (d desde 5 hasta
20 496 326 086 283 047).

**Chequeo exacto [T]:** la reagrupación reproduce
el neto del nivel con diferencia racional **0**:

  Σ_d a(d)F(d) = ℬ_ext^{ne}
    = −1857644937680857/8528772936499200
    = −0,511867·Q_c   (cociente en flotante).

## 2. (P1) Los agregados de R_F en el nivel

**Suma ponderada (la lectura (β) del diseño):**

  Σ_d a(d)·K_∞h(d)ℓ₀(d)  = −4,649287·Q_c  (modelo)
  Σ_d a(d)·R_F(d)  [ℓ₀] = +4,137420·Q_c
      d ≤ D: +4,168566·Q_c | d > D: −0,031146·Q_c
  Σ_d a(d)·R_F(d)  [ℓ₁] = +7,056450·Q_c
      d ≤ D: +6,692400·Q_c | d > D: +0,364050·Q_c

**Distribución de signos de a(d)R_F(d) [ℓ₀]:**
positivo en 4 092 fibras (masa +4,916·Q_c);
negativo en 4 095 (masa −0,779·Q_c); cero en 0.
El conteo está equilibrado; la masa no: el exceso
positivo vive en pocas fibras grandes.

**Signo de R_F(d) contra μ(d)** (lectura (γ)):
R_F > 0 en 4 092 fibras con μ = −1 y 4 089 con
μ = +1; R_F < 0 en solo 6 fibras (3 y 3). R_F es
positivo casi siempre — en las 8 177 fibras con
λ(d) ≥ L el modelo ℓ₀ es 0 y R_F = F(d) > 0 por
la positividad del doc 130a §2 — sin correlación
con el signo de Möbius.

**Las 10 fibras con λ(d) < L** (todas con
d ≤ 143 ≤ D; cargan ΣaR_F = +4,167427·Q_c):

| d | λ(d) | F(d) | K_∞hℓ₀ | R_F | aR_F/Q_c |
|---|---|---|---|---|---|
| 5 | 125 | 0,1897 | 5,6071 | −5,4174 | +3,1828 |
| 7 | 343 | 0,6266 | 3,8343 | −3,2077 | +1,2564 |
| 11 | 1331 | 0,6847 | 1,2785 | −0,5938 | +0,1395 |
| 13 | 2197 | 0,7017 | 0,3141 | +0,3876 | −0,0759 |
| 35 | 343 | 0,4646 | 3,6517 | −3,1871 | −0,3121 |
| 55 | 1331 | 0,4978 | 1,2176 | −0,7199 | −0,0423 |
| 65 | 2197 | 0,5080 | 0,2991 | +0,2089 | +0,0102 |
| 77 | 1331 | 0,7893 | 1,2488 | −0,4595 | −0,0180 |
| 91 | 2197 | 0,8014 | 0,3068 | +0,4947 | +0,0161 |
| 143 | 2197 | 0,8500 | 0,3112 | +0,5388 | +0,0106 |

El modelo sobreestima F por factores 6–30 en
d ∈ {5, 7, 35} y la subestima por factores
1,7–2,7 en d ∈ {13, 65, 91, 143}: ni siquiera el
signo de R_F es uniforme dentro del estrato.

**Error relativo por fibra** (solo las 10 con
modelo > 0): máx |R_F|/(K_∞hℓ₀) = 1,7309
(d = 143); mediana 0,8366. En el resto de fibras
el modelo ℓ₀ es idénticamente 0 y el cociente no
está definido: su R_F = F(d) ≤ 0,9045 (máximo en
d = 611), con Σ_{λ≥L} a(d)R_F(d) = −0,030·Q_c.

**Estratos por ω(d)** (ΣaR_F en Q_c, [ℓ₀]):
ω = 1: **+4,271** (13 fibras); ω = 2: −0,047;
ω = 3: −0,098; ω = 4: +0,013; ω ≥ 5: |·| ≤ 0,001
cada uno. El residuo ponderado del nivel es, en
la práctica, un fenómeno de las fibras primo y
de las 10 fibras de λ pequeño — no de la
población masiva de fibras (ω ≥ 5: 7 705 fibras
que en conjunto aportan ~0,000·Q_c).

## 3. (P2) Veredicto acotado al nivel y ruta

**Veredicto: opción (b) en tamaño, sin el signo
sistemático que (b) sugeriría — más cerca de (c)
en el signo.** El residuo ponderado es de tamaño
relevante (4,14·Q_c con ℓ₀; 7,06·Q_c con ℓ₁ —
muy por encima de Q_c y del propio neto), luego
R_F no puede tratarse como error despreciable de
la forma de clase en este nivel. Pero su signo
agregado no es una propiedad distribuida de las
fibras: es la diferencia entre una sobreestimación
del modelo concentrada en 10 fibras de λ pequeño
(+4,17·Q_c) y una población masiva casi neutra
(−0,030·Q_c con ℓ₀; +0,364·Q_c con ℓ₁ en
d > D). En particular, **este nivel no autoriza a
hablar de un «tercer término principal geométrico»
con signo**: autoriza a decir que la forma de
clase (F1)/(F2), con ℓ = ln(L/λ(d)), falla en el
nivel exactamente donde el diseño temía — la
geometría (C2)/(C3) manda sobre la ventana de
Mertens — y que R_F hereda esa falla a tamaño
Θ(Q_c) o mayor. El signo entre fibras sigue
ABIERTO; lo que este nivel cierra es la esperanza
de que R_F fuera ruido menor que dejara el signo
solo en Err_fluct y la cola.

**Salvedad de marco, declarada:** la capa de este
nivel tiene solo 3 conductores; 𝒩(L) cuelga de
ellos y las fibras heredan esa delgadez vía (C3).
El nivel es el de la serie (docs 123b/125a/128a/
132 lo usan con idéntica construcción), así que
la comparación con ℬ_ext^{ne} es exacta — pero la
delgadez de la capa puede ser parte del fenómeno
medido, y solo más niveles lo discriminan.

**Ruta (qué haría falta para hablar de
comportamiento):** repetir (P1) sin cambiar ni
K_∞ ni las variantes de ℓ en los niveles
siguientes del mismo marco de z = 53 —
L = 2 745, L = 2 922, L = 3 122 (capados) y el
nivel grande L = 53⁵//5 = 83 639 098 — y en el
nivel análogo de z = 61 (L = 3 450). Si en ellos
el patrón «10 fibras de λ pequeño cargan el
residuo ponderado; la población λ ≥ L aporta
o(Q_c)» se repite, el objeto a estimar deja de
ser R_F en bloque y pasa a ser F(d) exacta en las
fibras de λ(d) < L (finitas y explícitas por
nivel: λ(d) < L fuerza d pequeño en el sentido
de λ) contra el modelo en la población restante.
Si no se repite, R_F queda como objeto de nivel,
sin ley.

*Goldbach fuerte sigue abierta. (EXT-NET) y
(NEG-δ), sin cambios. Nada de este doc es una ley:
es la medición exacta y completa de un nivel,
con su chequeo de reagrupación en diferencia
racional 0. Script: `142_residuo_RF.py`;
salida: `salida_doc142.txt`.*
