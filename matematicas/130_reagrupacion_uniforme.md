# Doc 130 — Reagrupación por d″ y cota uniforme parcial de ℬ_ext

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación
de los docs 128a (Identidad C), 129 (descomposición) y 129a
(piezas de ℬ_ext). **Pregunta (auditoría de Lumina Chat al
doc 129):** transformar la suma externa lejana en una suma
sobre complementos pequeños d″ con una identidad exacta que
cancele o acote los extremos, y demostrar que la cancelación
medida produce una ganancia cuantitativa *uniforme*.

**Síntesis de:** 130a (reagrupación) y 130b (escalado y
cota). Sin matemáticas nuevas: este documento registra los
veredictos y el estado de (NET-CUT′) tras ambos.

## 0. Veredictos

| # | Afirmación | Estado |
|---|---|---|
| 1 | Reagrupación exacta FAR(κ) = Σ_{d″} a(d″)F_κ(d″), a(d″) = μ(d″)/φ(d″), F_κ(d″) ≥ 0 suma de conteo explícita | [T] (130a) |
| 2 | La fibra completa reagrupa ℬ_ext^{ne} entero (fibras (C1)–(C5)) | [T] (130a) |
| 3 | NO hay cancelación de Möbius dentro de la fibra: F_κ(d″) ≥ 0 en toda fibra no vacía; el signo vive entero en μ(d″); la Id. C cancela a n fijo, no a d″ fijo | [T] (130a) |
| 4 | EXT-EXT y EXT-FAR NO se cancelan por fibra: comparten 159 727 fibras a κ = 2 con el mismo factor — se suman (+0,4772 pooled) | [T]+[M] (130a) |
| 5 | La fibra d″ = 1 aísla G₁ = Σ_{𝒩(L)} 1/φ(n), el 60–78 % de la pieza extrema, sin socio dual | [T]+[M] (130a) |
| 6 | La rama inicial del teorema de soporte es vacía en ventana; el soporte real es d″ pequeño como entero con λ(d″) grande | [M] (130a) |
| 7 | Escalado exhaustivo hasta z = 97: defecto 0,0096/0,0351; máximo de la línea 0,093·Q_c en 17 niveles; sin contraejemplo | [M] (130b) |
| 8 | EXT-EXT/Q_c = 0,6799 sin decaer (z = 97) | [M] (130b) |
| 8b | Expectativa asintótica: EXT-EXT ≤ (π²/6)(1+o(1))·Q_c y G₁ → (K/2)(1+o(1)) ≈ 0,7413·Q_c en el límite del marco A — SIN demostración en la serie, hipótesis por explicitar, K no definida en esta línea; compatible con las mediciones (corrección del doc 132: la etiqueta «[T] límite» queda retirada; (EXT-EXT) sigue [P], como dice el 130b §4) | [P] |
| 9 | Concentración: el 82 % de EXT-EXT lo cargan 64 valores de n con ω(n) = 2; el 99,7 % vive en ω ≤ 4 ⇒ (EXT-EXT) = (EXT-2) + (EXT-4) + cola despreciable | [M] (130b) |
| 10 | El mayorante de conteo está refutado como ruta: FULL/Q_c > 1 (1,21–1,23 a z = 97) | [M] (130b) |
| 11 | Término resistente: (EXT-NET) — la cancelación de ℬ_ext^{ne} entero (= F(L) + ℬ^resto, doc 132) contra los extremos, más la estimación de Mertens uniforme en r de la fibra signada corregida W̃(r) (doc 132) | abierto (130b) |
| 12 | Cobertura: z ≥ 103 no computable en esta celda (OOM verificado en z = 103); el escalado mayor queda para el cómputo en el PC | declarado (130b) |

**Veredicto global:** la reagrupación pedida EXISTE como
identidad exacta [T], pero la cancelación que produce la
ganancia NO es algebraica dentro de la fibra: es una
cancelación *entre fibras*, de tipo Mertens sobre d″. La
cota uniforme del defecto sigue abierta, reducida a
(EXT-NET). Goldbach no está demostrado.

## 1. La reagrupación por d″ (130a)

Intercambiando el orden de suma en la pieza κ-lejana de
ℬ_ext^{ne} (suma externa sobre el complemento d″ = n/r′,
interna sobre la fibra de d″) se obtiene la identidad
exacta [T]

  FAR(κ) = Σ_{d″} a(d″) · F_κ(d″),
  a(d″) = μ(d″)/φ(d″),

donde F_κ(d″) ≥ 0 es una suma de conteo explícita sobre la
fibra, caracterizada por las condiciones (C1)–(C5) del
130a. Extendida a la fibra completa (sin el corte κ), la
misma reagrupación reproduce ℬ_ext^{ne} entero [T]: la
descomposición por fibras es una partición exacta de la
pieza no extrema, no una aproximación.

**Lo que la reagrupación NO da [T].** Dentro de cada fibra
todos los pesos son positivos: F_κ(d″) ≥ 0 en todas las
fibras no vacías medidas y por construcción. No existe
cancelación de Möbius *dentro* de la fibra — el signo vive
entero en el factor externo μ(d″). La cancelación de la
Id. C opera a n fijo (suma sobre los divisores de un mismo
n); a d″ fijo no hay análogo: la fibra suma, no cancela.

**Los extremos no se cancelan por fibra [T]+[M].**
EXT-EXT y EXT-FAR comparten soporte de fibras: a κ = 2
comparten 159 727 fibras con el mismo factor a(d″), y en
ellas las dos piezas se *suman* (contribución conjunta
+0,4772 pooled), no se restan. La esperanza de que la
pieza lejana compensara a los extremos fibra a fibra
queda refutada: la compensación, si es uniforme, ocurre
entre fibras distintas.

**La fibra d″ = 1 [T]+[M].** Aísla exactamente
G₁ = Σ_{n ∈ 𝒩(L)} 1/φ(n), que carga el 60–78 % de la
pieza extrema según el nivel. Es una suma positiva pura,
sin socio dual en la agrupación por d″: ningún término de
EXT-FAR vive «contra» ella en su fibra. La identidad
completa de la pieza extrema es **ℬ_ext^{ext} = G₁ + R₁**
[T], con **R₁ := Σ_{n ∈ 𝒩(L)} μ(n)/φ(n)** — los términos
r′ = 1, que viven en las fibras d″ = n; R₁ es una suma
con signo sobre todo 𝒩(L) (nombre explícito integrado
por el doc 132).

**Soporte real [M].** La rama «ρ₁ bajo» del teorema de
soporte inicial de la §3 del 130a es VACÍA en ventana
(0,0 % de la masa). La masa lejana vive en la rama
contraria: conductores grandes con ρ₁ por encima del
corte 1, cuyos complementos d″ son pequeños como enteros
(73 % con d″ ≤ z a κ = 2) pero con λ(d″) grande (44 % con
λ(d″) ≥ L) — es λ(d″) grande lo que empuja ρ₁ sobre κ.

**Conclusión de la §1.** La cancelación del neto es
ENTRE fibras: una cancelación tipo Mertens sobre d″,
Σ_{d″} μ(d″) · (pesos F(d″) ≥ 0 explícitos), contra las
familias extremas ya explícitas. Esa es la forma que
toma (NET-CUT′) tras el doc 130 (§3).

## 2. El escalado y la cota parcial (130b)

**Escalado exhaustivo [M].** Con la maquinaria de la
serie (variante streaming validada exacta contra
build_level), los niveles nuevos z = 97 (L = 8386 y
L = 10507; |𝒩(L)| ≈ 3,93 millones por nivel, generados =
chequeados) dan defecto/Q_c = 0,0096 y 0,0351. El máximo
de toda la línea (17 niveles exhaustivos, z ≤ 97) es
0,093·Q_c, y los máximos por z se mantienen en la banda
0,03–0,09 sin crecer. **Sin contraejemplo**: ningún nivel
examinado contradice una cota uniforme del defecto.

**Los extremos no decaen [M].**
EXT-EXT/Q_c = 0,6799 a z = 97, sin decaimiento en
ventana. (Corrección del doc 132: una versión anterior
de esta síntesis afirmaba aquí, con etiqueta [T], la
cota EXT-EXT ≤ (π²/6)(1+o(1))·Q_c y el límite G₁ →
(K/2)(1+o(1)) ≈ 0,7413·Q_c en el límite del marco A.
Esa afirmación no está en el 130b ni tiene demostración
en la serie; K no está definida en esta línea. Queda
reclasificada como expectativa asintótica [P],
compatible con las mediciones pero no demostrada:
(EXT-EXT) sigue [P], como establece el propio 130b §4.)

**Concentración [M] y refinamiento.** El 82 % de
EXT-EXT lo cargan solo 64 valores de n, todos con
ω(n) = 2, y el 99,7 % de la pieza vive en ω(n) ≤ 4. La
pieza extrema se refina así en familias explícitas:

  (EXT-EXT) = (EXT-2) + (EXT-4) + cola despreciable,

con (EXT-2) y (EXT-4) sumas sobre familias de ω fijo,
tratables por las mismas sumas de Mertens de la serie.

**Ruta refutada [M].** El mayorante de conteo (sumar
valores absolutos por conteo de fibras) da FULL/Q_c ≈
1,21–1,23 > 1 a z = 97: como ruta hacia la cota del
defecto está refutado — pierde más que el presupuesto
entero. La cota no puede venir de contar; tiene que
venir del signo.

**El término resistente: (EXT-NET).** Lo que falta es
exactamente la cancelación conjunta: la suma con signo
de ℬ_ext^{ne} contra los extremos — en la forma de la
§1, la suma entre fibras Σ_{d″} μ(d″)F(d″) — junto con
la estimación de Mertens uniforme en r de la fibra
signada corregida W̃(r) (doc 132). Ojo a la
descomposición completa (doc 132): ℬ_ext^{ne} = F(L) +
ℬ^resto, donde F(L) cubre solo los externos no extremos
con u(r′) < 1 y ℬ^resto los de u(r′) ≥ 1 (pieza que se
vuelve positiva, hasta +0,22·Q_c, en las mediciones a
z = 137–151); (NET-CUT″) se enuncia sobre la pieza
entera, no sobre F(L) solo. Ninguna pieza por separado
la sustituye (§§2 y 4 del 130b).

**Cobertura, honesta.** z ≥ 103 no es computable en
esta celda: el constructor de niveles agota la memoria
(OOM verificado con sonda sin almacenamiento en
z = 103, L = 9252; pico en z = 97: 3,2–4,2 GB). El
escalado mayor queda asignado al cómputo en el PC
(Claude Code), no declarado como hecho.

## 3. (NET-CUT′) tras el doc 130 e inventario (H2)

(NET-CUT′) queda reformulado en su forma entre-fibras,
**(NET-CUT″)** [P]: acotar la cancelación

  Σ_{d″} μ(d″) · F(d″),   F(d″) ≥ 0 explícitas,

junto con las familias extremas ya explícitas (EXT-2),
(EXT-4) y G₁ — es decir, probar que la oscilación de
μ(d″) contra las masas de fibra positivas produce la
ganancia uniforme que la medición muestra (defecto ≤
0,093·Q_c en 17 niveles) y que ninguna ruta por piezas
separadas ni por conteo puede dar. La estimación de
Mertens uniforme en r de la fibra signada corregida
W̃(r) (doc 132) es el ingrediente analítico que falta,
nombrado en (EXT-NET).

**Inventario (H2) actualizado:**

| Pieza | Estado |
|---|---|
| (FC-2) | [P] |
| (NET-CUT″) — forma entre-fibras de (NET-CUT′) | [P] |
| (P-NEAR) | [P] (en exploración por Claude Code) |
| (BAND-LOW-NONDEG) | [P] |
| (SLAB-V′) con familia (POS) | [P]; estrato 5 [T] |
| (EREM-SIGN′) | fuera de la ruta del neto (doc 129) |

**Estado de la línea.** De la banda alta quedan dos
piezas vivas: (NET-CUT″), ahora con su forma exacta
entre fibras y su término resistente nombrado
(EXT-NET), y (P-NEAR), en exploración externa. La
identidad pedida por la auditoría existe; la ganancia
uniforme sigue siendo el teorema que falta. Goldbach
sigue abierto.
