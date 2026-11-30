# Doc 137 — Contraste línea a línea de la ley de fibras
# truncadas de Lumina Chat: S_y(y^α)/T_full(y; qp) → e^γ/α

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
continuación de los docs 133 y 135.
**Naturaleza:** contraste independiente, declarado
pendiente en el doc 135 §2 y §5, de la ley [T-L] de
Lumina Chat. Scripts: `137_v1_identidad.py` (exacto,
fracciones) y `137_v234_numerico.py` (floats).
**Etiquetas:** [T] = derivado/verificado paso a paso;
[M] = medición; [P] = pendiente; [T-L] = resultado de
Lumina Chat por derivación suya.

**Advertencia de fuente.** La derivación completa de
Lumina vive en su rama `lumina/auditoria-130` (commit
9eed3753); la descarga del archivo de auditoría no se
completó en esta sesión (la aprobación de la llamada
no llegó), así que el contraste se hizo contra el
enunciado transcrito en el doc 135 §2 y su resumen de
chat. Si el texto de su rama ya contiene el paso que
la §2 localiza como hueco, el hueco es de la
transcripción, no de su derivación — queda a su
confirmación.

## 0. Veredicto

La **ley como enunciado queda corroborada**; la
**derivación, tal como está transcrita, tiene su paso
cargante mal localizado**. En detalle:

  (V1) La identidad de descomposición de S_y es
       **exacta [T]**: verificada en fracciones en
       10 casos (diferencia exactamente 0) y a escala
       en floats (residuo ≤ 1,7·10⁻¹⁴). La partición
       «un único primo ≥ y» es exacta para X < y².
  (V2) **El hueco:** A_{q,p}(x) NO tiene la ley
       e^{−γ}C_{q,p}/ln x. Se mide A_{q,p}(x)·ln x →
       0 (1,577 → 0,508 → 0,112 → 0,0198 → 0,0041
       entre x = 10² y 10⁶): A_{q,p}(x) = o(1/ln x),
       con decaimiento de tipo PNT. El término
       principal de S_y NO viene de A_{q,p}(X) — su
       aportación normalizada tiende a 0 — sino de la
       suma sobre ℓ, vía la integral
       ∫₀^∞ A_{q,p}(e^v) dv. El 1/α no sale de
       ln X = α ln y aplicado a A(X): sale de la
       densidad de la suma en su extremo superior.
  (V3) **La constante SÍ es la misma [T]:** el
       triángulo cierra a 0,03 % —
       ∫₀^∞ A(e^v) dv = 4,2248; H(0) := ∏_{ℓ∉𝒮}
       (1−1/ℓ)⁻¹·∏_{ℓ∈𝒮}(1−1/(ℓ−1)²) = 4,22504;
       e^γ·K_T con K_T = lim T_full·ln y = 4,2238.
       La identidad de factores de Euler lo explica:
       C_{q,p} = F′(0) = H(0) = e^γ K_T, y el factor
       de coprimalidad con qp entra idéntico en las
       dos constantes, así que el cociente está
       protegido.
  (V4) El cociente numérico en α = 1,5 abraza la
       predicción con error decreciente (−8,4 % en
       y = 1009; +3,8 % en y = 10007, predicción
       1,1874). Los fallos en α = 1,25 (−50 %) y el
       sobreimpulso en α = 1,75 (+13 %) son
       pre-asintóticos con causa nombrada (§4), no
       señal contra la constante.

**Etiqueta resultante:** la ley sigue **[T-L]**, con
el paso exacto a reparar localizado en §2. Todos los
ingredientes de la reparación son teoremas clásicos
(PNT con tasa clásica para Σ μ(n)/n sobre el conjunto
permitido; sumación parcial; la identidad de Euler de
§3): promoverla a [T] es trabajo de escritura y
chequeo, no matemática nueva — pero hasta que ese
paso esté escrito, la disciplina de la serie manda
no promoverla. (Q-MAIN) sigue apoyado en ella como
[T-L]; nada cambia en el inventario por este doc.

## 1. V1 — La identidad de descomposición [T]

**Reconstrucción desde la serie.** Por el doc 133
§1(b) y §3, la suma de la fibra truncada a presupuesto
X es S_y(X) = Σ_{d″ ≤ X} μ(d″)/φ(d″) sobre d″ libres
de cuadrados, primos en 𝒫 = {primos ≥ 5}, primos < y,
coprimos con qp (en la ventana 𝒬_r del doc 135, donde
V y V̂ no excluyen nada, S_y(X) ES la fibra T_r(q₁)
con X = L/(qpy)). Y A_{q,p}(x) suma lo mismo sin la
restricción «primos < y». Para X < y² — automático con
X = y^α, 1 < α < 2 — todo n contado en A_{q,p}(X)
tiene **a lo sumo un** primo ≥ y. Partiendo A_{q,p}(X)
según ese primo: si no hay ninguno, el término es de
S_y(X); si lo hay, es único, n = ℓ·m con μ(n)/φ(n) =
−μ(m)/((ℓ−1)φ(m)), y m ≤ X/ℓ < y obliga a que los
primos de m sean < y y a que m sea coprimo con ℓ
automáticamente (m < ℓ). Además, a argumento X/ℓ < y
las dos sumas coinciden: A_{q,p}(X/ℓ) = S_y(X/ℓ).
Reordenando:

  A_{q,p}(X) = S_y(X) − Σ_{y≤ℓ≤X} A_{q,p}(X/ℓ)/(ℓ−1),

que es la identidad de Lumina. Cada término se cuenta
exactamente una vez: la partición es por el único
primo ≥ y, sin solape y sin olvido.

**Verificación exacta (fracciones).** 10 casos
(q, p, y, α) ∈ {(11,13,7,1.5), (5,7,11,1.5),
(5,11,13,1.25), (5,11,13,1.75), (7,11,13,1.5),
(5,7,11,1.25), (5,7,11,1.75), (13,17,11,1.5),
(5,7,13,1.1), (5,7,13,1.9)}, X = ⌊y^α⌋:
generados = chequeados en cada caso (3–28 términos n,
enumeración completa, sin muestreo); diferencia
S_y − RHS **exactamente 0** en los 10; términos con
≥ 2 primos ≥ y: **0** en los 10 (la unicidad se
verifica, no se asume). Casos no degenerados:
(q,p,y) = (11,13,7): S_y = 3/4; (5,11,13): S_y = 5/6;
(13,17,11): S_y = 5/8. A escala (floats, §4) el
residuo de la identidad es ≤ 1,7·10⁻¹⁴ en las cuatro
corridas grandes. **La identidad pasa a [T].**

## 2. V2 — El paso PNT: dónde vive el término
## principal (el hueco)

La transcripción (135 §2) resume el paso así: la ley
de S_y se deriva «vía el teorema de los números
primos (sumas de Mertens sobre los permitidos)». La
lectura natural — y la que el enunciado necesita si
el término principal viniera de A_{q,p}(X) — sería
A_{q,p}(x) ∼ e^{−γ}C_{q,p}/ln x, de donde
A_{q,p}(X) ∼ C_{q,p}/(α ln y) con ln X = α ln y.
**Esa ley de A_{q,p} es falsa [T, por medición
exacta]:** A_{5,7}(x)·ln x vale 1,577 (x = 100,
fracciones exactas), 0,5076 (10³), 0,1116 (10⁴),
0,0198 (10⁵), 0,00405 (10⁶) — decrece sin estabilizar:
A_{q,p}(x) = o(1/ln x). Es el comportamiento esperado
de su serie de Dirichlet F(s) = H(s)/ζ(s+1) con
H(0) ≠ 0 (§3): el sumatorio hereda la cancelación de
Möbius de Σ μ(n)/n, de fuerza PNT, no una ley de
Mertens 1/ln x. En las corridas de §4 la aportación
normalizada de A_{q,p}(X) a S_y es A(X)·α·ln y =
0,170 / 0,059 / 0,013 / 0,0037 → 0: **A_{q,p}(X) no
carga el término principal.**

**Dónde vive en realidad [T, mecanismo].** Sustituir
A_{q,p}(u) ∼ K/ln u en la suma sobre ℓ daría
~K·ln ln y/(α ln y) — también falso. Lo correcto:
con ℓ = e^w, la suma es ∫ A_{q,p}(e^{α ln y − w}) dw/w,
y poniendo v = α ln y − w,

  Σ_ℓ A_{q,p}(X/ℓ)/(ℓ−1)
    ≈ ∫₀^{(α−1) ln y} A_{q,p}(e^v)/(α ln y − v) dv.

El perfil real de A_{q,p}(e^v) — ≈ 1 para v ≲ 2,
0,34 en v = 4,6, decaimiento tipo PNT después —
concentra la masa de la integral en v = O(1), donde
el peso es 1/(α ln y)(1 + o(1)); la cola aporta
o(1/ln y) si (α−1) ln y → ∞. Resultado:

  Σ_ℓ ≈ (1/(α ln y)) · ∫₀^∞ A_{q,p}(e^v) dv · (1+o(1)),

y el 1/α sale de la **densidad de la suma en su
extremo superior** (w ≈ α ln y, i.e. ℓ cerca de X,
donde A_{q,p}(X/ℓ) ≈ A_{q,p}(O(1)) ≈ 1), no de
ln X aplicado a A(X), y no del peso total de Mertens
Σ_{y≤ℓ≤X} 1/(ℓ−1) ≈ ln α — ese peso se sienta en su
mayoría sobre ℓ pequeños, donde A_{q,p}(X/ℓ) ≈ 0 y
no aporta. Sin términos cruzados olvidados en la
identidad (es exacta, §1); lo que la transcripción
no hace es esta contabilidad de la suma.

**Consecuencia sobre el «sin conjetura de Möbius».**
La reparación usa cancelación de Möbius de fuerza
PNT (la tasa clásica de Σ_{n≤x} μ(n)/n sobre el
conjunto permitido, vía F = H/ζ(s+1)): es un teorema
clásico, no una conjetura — la frase de Lumina se
sostiene en esa lectura — pero no es «solo sumas de
Mertens»: el paso cargante es la integral de arriba
con el valor F′(0) de §3.

## 3. V3 — La constante: es la misma [T]

La sospecha a chequear: si la C_{q,p} de S_y y la de
T_full difirieran por el factor de coprimalidad con
qp, el cociente no sería e^γ/α. No difieren, y hay
identidad que lo fuerza. Sea 𝒮 = 𝒫 ∖ {q, p} el
conjunto de primos permitidos (𝒫 = primos ≥ 5) y
F(s) = Σ μ(n)/φ(n)·n^{−s} sobre 𝒟(𝒮). Entonces
F(s) = H(s)/ζ(s+1) con H analítica junto a s = 0 y

  H(0) = ∏_{ℓ∉𝒮} (1−1/ℓ)⁻¹ · ∏_{ℓ∈𝒮} (1 − 1/(ℓ−1)²),

donde el primer producto corre sobre {2, 3, q, p}
— **ahí entra el factor de coprimalidad**. Por
sumación parcial, ∫₀^∞ A_{q,p}(e^v) dv = F′(0) =
H(0) (el término de borde V·A(e^V) → 0 por el
decaimiento de §2). Y por el doc 133 §2,
T_full(y; qp) = ∏_{ℓ<y, ℓ∈𝒮} (1−1/ℓ)(1−1/(ℓ−1)²),
cuyo factor de Mertens da K_T := lim T_full·ln y =
e^{−γ}·∏_{ℓ∉𝒮}(1−1/ℓ)⁻¹·∏_{ℓ∈𝒮}(1−1/(ℓ−1)²) =
e^{−γ}·H(0). **Luego ∫₀^∞ A dv = H(0) = e^γ·K_T:
la constante de la ley de S_y (§2) y la de T_full
son la misma C_{q,p}, por identidad de Euler, no
por coincidencia** — el factor (1−1/ℓ)⁻¹ de cada
primo excluido (2, 3, q, p) aparece una sola vez y
en el mismo sitio en ambas.

**Verificación numérica del triángulo** (q=5, p=7):
K_T(y) = T_full(y;qp)·ln y = 2,36638 (y = 1009),
2,36947 (10007), 2,37147 (100003) → e^γ·K_T ≈
4,2238. H(0) calculado por el producto (primos
hasta 1,1·10⁶): 4,22504. ∫₀^{ln 10⁶} A(e^v) dv
(trapecio sobre la suma prefija): 4,2248. Tres
caminos, acuerdo a 0,03 %. **V3 pasa: el cociente
e^γ/α no hereda ningún factor espurio de
coprimalidad.**

## 4. V4 — El cociente numérico directo [M]

Cociente S_y(y^α)/T_full(y; qp) contra e^γ/α
(e^γ = 1,78107), floats; d″ enumerados por
recursión completa (generados = chequeados, sin
muestreo); la identidad de §1 se re-verifica en
cada corrida (residuo ≤ 1,7·10⁻¹⁴):

  (y, α)        d″        S_y      cociente  e^γ/α   error
  (1009, 1.25)  679       0,24171  0,7065    1,4249  −50,4 %
  (1009, 1.50)  3091      0,37203  1,0874    1,1874  −8,4 %
  (1009, 1.75)  11837     0,39451  1,1531    1,0178  +13,3 %
  (10007, 1.50) 103666    0,31701  1,2323    1,1874  +3,8 %

**Lectura con la asimetría pedida.** Un acuerdo a z
pequeño no prueba; un desacuerdo grande sería señal.
El punto mejor situado (α = 1,5, y = 10007) cae a
+3,8 % y el par α = 1,5 abraza la predicción con
error decreciente al crecer y — compatible con
convergencia, no una prueba. Los dos fallos tienen
causa pre-asintótica nombrada, no constante errónea:
la ley exige que (α−1)·ln y capture la masa de
A_{q,p}(e^v), concentrada en v ≲ 7. En (1009, 1.25),
(α−1) ln y = 1,73 ≪ 7: la suma está en régimen de
capa frontera (A_{q,p}(X/ℓ) ≈ 1; de hecho
Σ_ℓ = 0,22201 ≈ ln α = 0,22314) y solo recoge el
primer tramo de la integral de §3. En (1009, 1.75),
(α−1) ln y = 5,19 captura más masa pero el peso
1/(α ln y − v) > 1/(α ln y) sobre la parte capturada
produce el sobreimpulso +13 %. Si la constante
estuviera mal, el punto (10007, 1.5) no caería al
4 %: la señal de alarma no salta.

## 5. Consecuencias para (Q-MAIN)

(Q-MAIN) [P, doc 135 §3b] — el término principal
positivo C_Q(ξ)·Π(qp) de la ventana 𝒬_r — descansa
en esta ley vía la contabilidad de fibras truncadas.
El contraste deja la ley **corroborada como
enunciado y con su constante identificada por
identidad [T]**, pero su derivación queda [T-L] con
un paso por reescribir: sustituir la ley falsa de
A_{q,p} por (a) A_{q,p}(x) = o(1/ln x) con tasa
clásica PNT sobre el conjunto permitido, y (b) la
evaluación de la suma sobre ℓ por la integral
∫₀^∞ A_{q,p}(e^v) dv = F′(0) = H(0) de §§2–3. Con
(a)+(b) escritos y chequeados, la ley promueve a
[T] y (Q-MAIN) hereda la promoción; mientras tanto
(Q-MAIN) se cita como [T-L] y (Q-CANCEL) sigue
siendo el cuello de botella. El anillo A_q, ya
degradado en 𝒬_r por el doc 135, no se ve afectado
por este contraste. (EXT-NET) no se declara falsa
ni viva por este doc: lo que se ha hecho es
verificar la herramienta, no el veredicto.

*Goldbach fuerte sigue abierta. La identidad de §1
y la identidad de constantes de §3 son [T]; la ley
del cociente queda [T-L] con el hueco de §2
localizado y su reparación enunciada.*
