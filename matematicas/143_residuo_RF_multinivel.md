> **PRECISIÓN METODOLÓGICA (doc 146,
> 2026-11-29; petición expresa de la
> auditoría de Lumina Chat a este doc).**
> La palabra «exacta» de este doc se aplica
> al marco y a la reagrupación por fibras:
> F(d), a(d), h(d) y las identidades de suma
> se calculan en fracciones exactas y
> cierran con diferencia racional 0. En
> cambio R_F(d) = F(d) − K_∞·h(d)·ℓ(d)
> involucra K_∞ (producto de Euler con cola
> logarítmica) y logaritmos: **los valores
> de R_F y todos sus agregados por nivel
> (el total Σ a(d)R_F(d), el aporte del
> estrato λ(d) < L y el resto) son una
> medición numérica de alta precisión, no
> identidades racionales.** Lo que los docs
> 144/145 demuestran en fracciones exactas
> es F y la reescritura del neto; R_F sigue
> siendo, en toda la serie, un objeto
> medido. El texto original no se altera.

# Doc 143 — R_F en cinco niveles más: la
# concentración del residuo en el estrato
# λ(d) < L es estable; el resto es o(Q_c)
# negativo en todos; Σ a(d)R_F(d) crece con L

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″), marco único d″ (138 §4).
**Pieza:** ejecución de la ruta declarada en el
doc 142 §3 — la misma medición exacta de
R_F(d) = F(d) − K_∞·h(d)·ℓ(d), con K_∞ y las
variantes de ℓ SIN tocar, en los niveles
(53, 2745), (53, 2922), (53, 3122),
(53, 53⁵//5 = 83 639 098) y (61, 3450).
**Naturaleza:** medición exacta (fracciones)
en cinco niveles; ningún enunciado asintótico.
**Etiquetas:** [T] identidad verificada;
[M] medición de este doc.

## 0. Veredicto

**(a) La concentración es estable en su forma
estructural, 5 de 5 niveles [M]:** en cada
nivel, el estrato de fibras con λ(d) < L carga
la totalidad del residuo ponderado (su aporte
iguala o supera el total, porque el resto resta
poco), y el resto (λ(d) ≥ L) aporta entre
−0,019 y −0,0003 ·Q_c — siempre |resto| ≤
0,02·Q_c. La forma fina del doc 142 («exacta-
mente 10 fibras, con d = 5, 7 dominando») vale
en 4 de 5 niveles: en el nivel grande el
estrato crece a 1 613 fibras y la dominancia
pasa de las dos fibras d = 5, 7 al conjunto de
las fibras primo de λ pequeño (ω = 1 aporta
+45,49·Q_c; d = 5 y d = 7 siguen siendo las dos
mayores, +14,59 y +9,22·Q_c).

**(b) El resto tiene signo y tamaño consisten-
tes [M]:** negativo en los cinco niveles (y en
el del doc 142, sexto), con |resto| ≤ 0,03·Q_c
en las cuatro geometrías medidas. Es el único
agregado de R_F con comportamiento de error
genuino: o(Q_c) en todo lo medido.

**(c) Σ_d a(d)R_F(d)/Q_c CRECE con L dentro
del marco z = 53 [M]:** +4,137 (L = 2585) →
+4,487 → +4,619 → +4,759 (capados) → +32,487
(L = 53⁵//5). No se estabiliza ni decae en el
rango medido. El crecimiento lo produce el
término de modelo dentro del estrato λ < L
(ℓ₀ crece como ln L y el estrato se puebla),
no un crecimiento de F: en los tres capados F
es idéntica y todo el incremento (+0,132,
+0,140 por paso) viene de ℓ₀ en las 10 fibras
cortas, con el resto clavado en −0,016077·Q_c.

**Límite declarado:** son 5 niveles pero 4
geometrías efectivas (los tres capados compar-
ten 𝒩(L), capa y F; solo cambia ℓ), de dos
marcos z. Y el nivel grande cambia también la
capa (197 conductores contra 2–3): no es «el
mismo nivel con L mayor» en sentido limpio.
Nada de esto es una ley.

## 1. Tabla por nivel

Convenciones idénticas al doc 142 §1 (K_∞ =
1,9435963051; ℓ₀ primaria; D = z²). La fila
(53, 2585) es la del doc 142, reproducida como
referencia. Chequeo [T] en cada nivel de este
doc: la reagrupación por fibras reproduce
ℬ_ext^{ne} con **diferencia racional 0**;
generados = chequeados en cada nivel, sin
muestreo.

| (z, L) | capa | 𝒩(L) | pares gen=chk | fibras |
|---|---|---|---|---|
| (53, 2585) [142] | 3 | 7 159 | 1 508 650 | 8 187 |
| (53, 2745) | 2 | 6 137 | 1 396 694 | 8 188 |
| (53, 2922) | 2 | 6 137 | 1 396 694 | 8 188 |
| (53, 3122) | 2 | 6 137 | 1 396 694 | 8 188 |
| (53, 83639098) | 197 | 6 220 | 1 429 456 | 8 190 |
| (61, 3450) | 2 | 24 569 | 12 672 662 | 32 764 |

| (z, L) | ℬ^ne/Q_c | ΣaR_F/Q_c [ℓ₀] | [ℓ₁] |
|---|---|---|---|
| (53, 2585) [142] | −0,511867 | +4,137420 | +7,056450 |
| (53, 2745) | −0,289274 | +4,486991 | +7,406021 |
| (53, 2922) | −0,289274 | +4,619110 | +7,538140 |
| (53, 3122) | −0,289274 | +4,759091 | +7,678121 |
| (53, 83639098) | +0,000193 | +32,486951 | +32,489775 |
| (61, 3450) | −0,334905 | +5,118189 | +8,516326 |

Desglose por estrato (todo en Q_c, [ℓ₀]):

| (z, L) | cortas λ<L: nº | cortas: ΣaR_F | resto: ΣaR_F | d=5 | d=7 | err. rel. mediano |
|---|---|---|---|---|---|---|
| (53, 2585) [142] | 10 | +4,167427 | −0,030 | +3,1828 | +1,2564 | 0,8366 |
| (53, 2745) | 10 | +4,503068 | −0,016077 | +3,285635 | +1,488504 | 0,6472 |
| (53, 2922) | 10 | +4,635188 | −0,016077 | +3,353591 | +1,534967 | 0,5394 |
| (53, 3122) | 10 | +4,775169 | −0,016077 | +3,425591 | +1,584195 | 0,5118 |
| (53, 83639098) | 1 613 | +32,487203 | −0,000252 | +14,587599 | +9,223227 | 0,9389 |
| (61, 3450) | 10 | +5,136692 | −0,018503 | +3,657331 | +1,714543 | 0,5210 |

Notas de lectura. (i) El error relativo mediano
es sobre las fibras con modelo ℓ₀ > 0 (10 en
los niveles con estrato fino; 1 613 en el
grande); en el nivel grande el máximo (50,5)
es un artefacto de denominador: ocurre en
d = 3 323 255 con λ(d) ≈ L, donde ℓ₀ → 0 y el
cociente degenera — no es una fibra dominante
(su aR_F no está entre los mayores). (ii) Con
ℓ₁ el total sube en los niveles capados porque
el borde carga el resto con ln z por fibra; la
descomposición corta/resto de la tabla es la
de ℓ₀, la variante primaria del diseño. (iii)
En el nivel grande ℬ_ext^{ne}/Q_c ≈ +0,000193
≈ 0: modelo (−32,486758·Q_c) y residuo
(+32,486951·Q_c) se cancelan hasta el neto
casi nulo; el residuo es ~1,7·10⁵ veces el
neto del nivel.

## 2. Análisis de estabilidad

**(a) Concentración en fibras cortas.** El
patrón del doc 142 NO era un accidente del
nivel (53, 2585): la afirmación «ΣaR_F vive en
el estrato λ(d) < L y el resto es o(Q_c)» se
repite en los cinco niveles nuevos, incluidas
dos geometrías ajenas a la del 142 (la capa de
197 conductores del nivel grande y el marco
z = 61 con 32 764 fibras). Lo que NO se
repite literalmente es el cardinal del estrato
ni la dominancia de dos fibras: con L grande
el estrato λ < L tiene 1 613 fibras y, aunque
d = 5, 7 encabezan la lista, el grueso lo
carga el estrato ω = 1 completo (+45,49·Q_c,
compensado en parte por ω = 2: −15,25·Q_c).
La forma estable de la concentración es por
tanto: **estrato λ(d) < L completo, con peso
dominante en las fibras primo de λ mínimo** —
no «diez fibras» como objeto universal.

**(b) El resto.** Signo negativo en 6 de 6
lecturas (4 geometrías), tamaño 0,0003–0,03
·Q_c, sin tendencia visible con L (en los
capados es idéntico porque F lo es; entre
geometrías varía en un factor ~100 pero nunca
cambia de signo ni de orden). Es compatible
con que Σ_{λ≥L} a(d)R_F(d) sea un error
o(Q_c) genuino de la forma de clase en la
población larga; con 4 geometrías no se puede
decir más. Nota: en el resto R_F(d) = F(d) >
0 fibra a fibra (el modelo ℓ₀ es 0 ahí); el
signo negativo del agregado es, como en el
142, un efecto de la ponderación a(d), no de
las fibras individuales.

**(c) Crecimiento con L.** Dentro del marco
z = 53, ΣaR_F/Q_c crece monótonamente en las
cinco lecturas ordenadas por L. El mecanismo
está identificado en los capados: F congelada,
ℓ₀(d) = ln(L/λ(d)) crece, y el incremento del
agregado es exactamente el del modelo en las
10 cortas. En el salto al nivel grande actúan
dos factores más: el estrato se puebla (10 →
1 613 fibras) y la capa gruesa vacía las
fibras cortas vía (C2) (F(5) cae de 0,126 a
0,000173) mientras el modelo K_∞hℓ₀ crece a
24,8 en d = 5. Es decir: el crecimiento del
residuo ponderado con L es un crecimiento del
DESAJUSTE del modelo en el estrato corto, no
del objeto F. Corolario negativo: en este
marco, R_F no se vuelve despreciable al
crecer L — la esperanza contraria queda
descartada en el rango medido. El error
relativo mediano de la forma de clase tampoco
mejora con L (0,84; 0,65; 0,54; 0,51; 0,94;
0,52 en z = 61): la forma (F1)/(F2) no
describe F fibra a fibra en ningún nivel.

## 3. Consecuencia para el programa

Como la concentración SÍ es estable (en su
forma de estrato), la pieza siguiente es la
ya anunciada en el 142 §3, ahora con los dos
matices de este doc: **el objeto a tratar por
separado no es una lista fija de fibras, es el
estrato {d : λ(d) < L} completo, y dentro de
él el peso está en las fibras primo**.

**La descripción finita.** Para λ(d) < L, F(d)
es por definición (130a §1) una suma finita y
explícita: F(d) = Σ 1/φ(r′) sobre los pares
(n, r′) con n = r′·d ∈ 𝒩(L), r′ > 1, r′ ∉
capa. No hay ventana asintótica que estimar:
hay un conjunto finito de pares que enumerar,
y su estructura depende de d solo a través de
la condición r′d ∈ 𝒩(L) y de la exclusión de
la capa. Para d primo p (λ(p) = p³, los que
dominan), el estrato por nivel es {p : p³ < L}
más los compuestos con λ < L — finito y
listable en cada nivel (10 fibras en los
niveles capados y en z = 61; 1 613 en el
grande, aún enumerable).

**Primer paso (definido, no ejecutado aquí):**
escribir F(p) para p primo con p³ < L como
suma sobre el conjunto {r′ : r′p ∈ 𝒩(L),
r′ ∉ capa, r′ > 1} y descomponer ese conjunto
según la definición de 𝒩(L) (condiciones u y
V̂ de la construcción del nivel): en
particular, separar cuánto de F(p) viene de
r′ con r′p en la capa gruesa contra r′ fuera,
y si F(p) admite una forma por casos finitos
en función de la capa (la dependencia medida
es fuerte: F(5) = 0,1897 / 0,1259 / 0,1373 /
0,000173 según la capa tenga 3, 2, 2, 197
conductores). Si F(p) resulta tener descripción
finita manejable, la contabilidad del neto se
reescribe como Σ_{λ<L} a(d)F(d) EXACTA (objeto
finito por nivel) + Σ_{λ≥L} a(d)·modelo +
Σ_{λ≥L} a(d)R_F(d), donde el último término es
el único error, y está medido en o(Q_c)
negativo y estable en 4 geometrías. Eso
reduciría el signo entre fibras — en el marco
d″ — a la contabilidad exacta del estrato
corto más Err_fluct y la cola sobre la
población larga.

**Si la concentración no hubiera sido
estable**, R_F habría quedado como objeto de
nivel sin ley y el programa habría vuelto a
Err_fluct como único frente; no es el caso:
la inestabilidad habría tenido que aparecer
como resto de orden Q_c o estrato corto sin
dominancia, y no apareció en ningún nivel.

*Goldbach fuerte sigue abierta. (EXT-NET) y
(NEG-δ), sin cambios; el signo entre fibras
sigue ABIERTO — este doc estabiliza DÓNDE vive
el residuo, no su signo asintótico. Nada de
este doc es una ley: son cinco mediciones
exactas y completas (más la del 142), cada una
con su chequeo de reagrupación en diferencia
racional 0. Script: `143_residuo_RF.py`
(extensión parametrizada del `142_residuo_RF.py`);
salidas: `salida_doc143_L2745.txt`,
`salida_doc143_L2922.txt`,
`salida_doc143_L3122.txt`,
`salida_doc143_Lbig.txt`,
`salida_doc143_z61.txt`.*
