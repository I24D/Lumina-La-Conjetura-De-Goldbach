# Doc 221 — Descomposición del dip por los términos de la identidad: lo fabrica el término ventana $-U_{D/p}$, no el término $\log p\cdot M_D$

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, continuación de los docs 219–220,
bajo la orden permanente de Dal de crear el objeto nuevo.
**Estado:** documento local. No publicado, no subido, no enviado.

**Pregunta.** El doc 219 encontró que el evento $p\mid N$ ($p>z$) deprime el
defecto $D(N)=B_{\mathrm{mix}}-A_{\mathrm{mix}}$ con peso
$\approx\kappa\log p/(p-1)$. El doc 220 refutó que el dip sea la sombra de una
suma de nivel $N/p$ y derivó la identidad exacta del kernel

$$U_D(pn')=\log p\cdot M_D(n')+U_D(n')-U_{D/p}(n'),\qquad p>z,\ p\nmid n',$$

con lo que el dip debe nacer *dentro* del nivel $N$, de los términos locales de
esa identidad. Este documento descompone las sub-sumas del canal mixto sobre
pares con $p\mid n$ en los tres términos de la identidad, define su aporte al
dip con precisión (vía una identidad combinatoria de fusión, §2) y lo mide
sobre todo el diseño del doc 220. **Resultado: el dip lo fabrica un solo
término — el (iii), $-U_{D/p}(n')$, el kernel al umbral reducido $D/p$ (la
ventana de divisores $(D/p,D]$) — en ambos regímenes y en ambas masas. El
término (i), el que lleva el factor $\log p$ explícito, aporta $\approx0$: el
$\log p$ de la ley del dip no viene de él.**

Régimen: el finito de los docs 218–220 ($z$ constante,
$D=\lfloor\sqrt N/2\rfloor$, $J=(N/3,2N/3)$, $T=\rho_z U_D$).

---

## 1. Descomposición y estratos

Para $n=pn'$, $p>z$, $p\nmid n'$, los tres términos de un lado son

$$x_1=\rho_z(n')\,\log p\cdot M_D(n'),\qquad
x_2=\rho_z(n')\,U_D(n'),\qquad
x_3=-\rho_z(n')\,U_{D/p}(n'),$$

con $T(n)=x_1+x_2+x_3$. Notas estructurales:

- **$\rho$ desciende intacta:** $\rho_z(pn')=\rho_z(n')$ pues $p>z$; si $n'$
  no es $z$-rugoso, los tres términos se anulan a la vez. Toda la
  descomposición vive sobre $n'$ rugosos.
- **La identidad es en realidad de dos términos:** como
  $x_2+x_3=U_D(n')-U_{D/p}(n')=:W(n')$, la suma de ventana
  $W(n')=-\sum_{d\mid n',\,D/p<d\le D}\mu(d)\log(n'/d)$, se tiene
  $U_D(pn')=\log p\cdot M_D(n')+W(n')$ [T, la misma identidad reagrupada].
  La descomposición en tres términos es el refinamiento de $W$ en
  $U_D$ y $-U_{D/p}$.
- **Estrato genérico / residual:** la identidad exige $p\nmid n'$. En un par
  alineado ($p\mid N$, $p\mid n$, luego $p\mid N-n$) el estrato genérico es
  $p\nmid n'$ y $p\nmid (N-n)/p$; el residual ($p^2\mid n$ o $p^2\mid N-n$,
  fracción $\sim1/p$) se mide aparte y no se descompone.
- **Clasificación:** el conjunto de pares mixtos no depende de los valores de
  $T$ (solo de $m_D$ y de ser libre de cuadrados), así que modificar el kernel
  por subconjuntos de términos no mueve el conjunto de pares. La
  clasificación no desciende: $m_D(pn')=p\cdot m_D(n')$ si $p\le D$ (si
  $p>D$, $p$ no entra en $m_D$). Se mide aparte (§5.4) cuánta masa alineada
  vive en pares con algún lado «volteado» por este factor.

**Atribución por término (Shapley, exacta).** Para $S\subseteq\{1,2,3\}$ sea
$v_B(S)$ la masa $B$ de los pares mixtos genéricos alineados usando en *ambos*
lados el kernel parcial $\sum_{i\in S}x_i$ (análogo $v_A$). El aporte del
término $i$ es el valor de Shapley $\phi_i$ del juego $v$ (con
$v(\varnothing)=0$): $\sum_i\phi_i^B=B_{\mathrm{gen}}^{(p)}$,
$\sum_i\phi_i^A=A_{\mathrm{gen}}^{(p)}$ exactamente. Para el conjunto no
alineado ($p\nmid N$) la descomposición es solo del lado $n$ (la identidad no
involucra a $N$), con el compañero a $T$ pleno; aportes $\tilde\phi_i$.
También se registra el LOTO ($v(\mathrm{todo})-v(\mathrm{todo}\setminus i)$)
como contraste; no cambia ninguna conclusión.

## 2. La identidad de fusión: cómo un término «aporta al dip» [T]

El dip es una diferencia de medias entre conjuntos ($p\mid N$ vs $p\nmid N$),
no una masa; hace falta un puente exacto. Lo da la simetría $n\leftrightarrow
N-n$ de $J$:

**Lema de fusión [T, combinatorio].** Fijado $p>z$, para todo $N$ la masa
mixta sobre pares con $p\mid n$ es igual a la masa sobre pares con
$p\mid(N-n)$ (la biyección $n\mapsto N-n$ preserva $J$, el producto
$T(n)T(N-n)$ y la condición de mixto). Por tanto, escribiendo $B^{00}$ (resp.
$A^{00}$) para la masa sobre pares con $p\nmid n$ y $p\nmid(N-n)$:

$$p\nmid N:\quad B_{\mathrm{mix}}=2\tilde B^{(p)}+B^{00};
\qquad p\mid N:\quad B_{\mathrm{mix}}=B^{(p)}+B^{00},$$

y análogamente para $A$. En consecuencia, con medias $\overline{\,\cdot\,}$ en
unidades $/(N\mathfrak S(N))$ sobre el rango del diseño,

$$\mathrm{dip}_B(p)=\big[\,2\overline{\tilde B^{(p)}}-\overline{B^{(p)}}\,\big]
+\Delta^{00}_B,\qquad
\Delta^{00}_B=\overline{B^{00}}_{p\nmid N}-\overline{B^{00}}_{p\mid N},$$

y el **aporte del término $i$ al dip** queda definido sin ambigüedad:

$$\mathrm{contrib}_i^B=2\tilde\phi_i^B-\phi_i^B,\qquad
\mathrm{contrib}_i^A=2\tilde\phi_i^A-\phi_i^A,\qquad
\mathrm{contrib}_i^d=\mathrm{contrib}_i^B-\mathrm{contrib}_i^A,$$

con el estrato residual aportando $2\overline{\tilde B_{\mathrm{res}}}-
\overline{B_{\mathrm{res}}^{(p)}}$ (íd. $A$) y
$\mathrm{dip}_d=\sum_i\mathrm{contrib}_i^d+\mathrm{contrib}_{\mathrm{res}}^d+
\Delta^{00}_d$ exactamente. La lectura: cuando $p\nmid N$ hay *dos* sub-sumas
unilaterales (una por cada lado divisible por $p$); cuando $p\mid N$ se
*fusionan* en una sola sub-suma alineada. El dip es el déficit de esa fusión,
término a término.

## 3. Validación (puerta obligatoria, superada)

| Cifra | Publicado | Reproducido |
|---|---:|---:|
| Identidad $U_D$, tests aleatorios **propios** (semilla 221) | 282 tests, 0 fallos (doc 220) | **300 tests, 0 fallos, peor error $3.6\cdot10^{-15}$** |
| Dip de $13\mid N$ en $D(N)/N$, $z=5$, $[2000,2\cdot10^5]$ | $0.1258\to0.0982$ ($-22\%$) | $0.1258\to0.0983$ ($-21.9\%$) |
| Dip $d(N)$ $p=13$ (doc 219 §4) | $0.0181$ ($z=5$), $0.0117$ ($z=11$) | $0.0181$, $0.0117$ |
| $A^{(p)},B^{(p)}$ del diseño vs `220_datos.csv` | — | 21,241 filas, dif. rel. máx. $8.4\cdot10^{-16}$ |

Además, durante el cómputo principal la identidad se verificó *punto a
punto* sobre **todos** los pares del estrato genérico del diseño (alineados,
ambos lados; no alineados, lado $n$): peor error $5.3\cdot10^{-15}$,
**0 violaciones**. Consistencia interna: $A_{\mathrm{gen}}+A_{\mathrm{res}}=
A^{(p)}$ y $\sum_i\phi_i=v(\{1,2,3\})$ a $\le2.7\cdot10^{-12}$ en las 21,241
filas. Y la masa $B^{00}$ calculada como resto es $\ge0$ en todo
($\min=-5\cdot10^{-7}$, cero numérico): la contabilidad de la fusión es la
correcta.

## 4. Cobertura

Diseño del doc 220, completo y sin submuestreo: $N$ par en $[2000,5\cdot10^4]$,
$p\in\{7,11,13,17,19,23,29,31,37\}$, $p\mid N$, $p>z$:
**13,426 pares $(N,p)$ generados = chequeados** ($z=5$) y **7,815** ($z=11$)
— los mismos conteos del doc 220. Conjunto no alineado ($p\nmid N$, mismo
rango): **202,583** combinaciones $(N,p)$ ($z=5$) y **160,192** ($z=11$),
generadas = chequeadas. Los dip del rango del diseño se recomputaron desde
la serie completa del doc 219 restringida a $[2000,5\cdot10^4]$. Datos:
`g221/221_datos.csv`, `g221/221_unalineado.csv`.

## 5. Resultados

### 5.1 La fusión reproduce el dip; $B^{00}$ es neutra

En las 16 celdas $(z,p)$: $\Delta^{00}_d\in[-0.0005,+0.0005]$ en valor
absoluto ($\le0.0002$ en 13 de 16 celdas; solo llega al 12% del dip en la
celda de dip más pequeño, $p=31$, $z=5$, donde el dip mismo es 0.0042): la
masa con $p$ en ningún lado no sabe si $p\mid N$. El dip entero es el déficit de fusión
$2\tilde B-B^{(p)}$ (y $2\tilde A-A^{(p)}$). Ejemplo ($z=5$, $p=13$):
$\mathrm{dip}_B=+0.0072=2(0.0103)-0.0134+0.0000$;
$\mathrm{dip}_A=-0.0065=2(0.0032)-0.0128+0.0000$.

### 5.2 El término (iii) $-U_{D/p}$ fabrica el dip; el (i) no

Aportes a $\mathrm{dip}_d$ por término (medias en unidades $d$; entre
paréntesis, % del dip medido):

**$z=5$:**

| $p$ | dip$_d$ | (i) $\log p\,M_D$ | (ii) $U_D$ | (iii) $-U_{D/p}$ | residual | $\Delta^{00}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | +0.0244 | +0.0007 (3%) | −0.0043 (−18%) | **+0.0262 (107%)** | +0.0017 | +0.0000 |
| 11 | +0.0150 | +0.0004 | −0.0013 | **+0.0155 (103%)** | +0.0005 | −0.0001 |
| 13 | +0.0137 | +0.0000 | −0.0011 | **+0.0139 (101%)** | +0.0010 | −0.0001 |
| 17 | +0.0116 | −0.0004 | −0.0009 | **+0.0118 (102%)** | +0.0012 | −0.0001 |
| 19 | +0.0098 | −0.0004 | −0.0006 | **+0.0101 (103%)** | +0.0009 | −0.0002 |
| 23 | +0.0083 | −0.0003 | −0.0003 | **+0.0077 (94%)** | +0.0006 | +0.0005 |
| 29 | +0.0051 | −0.0004 | −0.0001 | **+0.0052 (102%)** | +0.0004 | −0.0001 |
| 31 | +0.0042 | −0.0003 | −0.0001 | **+0.0047 (112%)** | +0.0004 | −0.0005 |
| 37 | +0.0033 | −0.0004 | −0.0000 | **+0.0034 (102%)** | +0.0003 | +0.0000 |

**$z=11$:** (iii) aporta +0.0060, +0.0037, +0.0030, +0.0021, +0.0012,
+0.0010, +0.0007 para $p=13,\dots,37$ frente a dips +0.0051, +0.0032,
+0.0024, +0.0016, +0.0007, +0.0004, +0.0002 (115–131% para $p\le23$; para
$p\ge29$ el dip es $\approx0$ y el porcentaje pierde sentido: el exceso del
(iii) lo cancela el arrastre del (i), −0.0005…−0.0009, de tamaño absoluto
casi constante en $p$ — no tiene la forma del dip). (ii) $\approx0$ en todo
$z=11$; residual $\le+0.0005$.

Por masas ($z=5$): el aporte del (iii) a $\mathrm{dip}_B$ es positivo en
todo $p$ (+0.0182 en $p=7$ → +0.0016 en $p=37$) y el mayor de los tres
siempre; su aporte a $\mathrm{dip}_A$ es negativo en todo $p$ (−0.0080 →
−0.0018): empuja las dos masas en la dirección de la compensación a la vez.
El (i) aporta a $\mathrm{dip}_B$ entre −0.0011 y −0.0017 (signo contrario:
la masa-$\mu$ *aumenta* $B$ al alinearse) y a $\mathrm{dip}_A$ entre
−0.0008 y −0.0013, casi cancelándose en $\mathrm{dip}_d$. El (ii) solo
aparece en $z=5$, $p$ pequeño, vía $A$ (+0.0038 en $p=7$, decreciendo a 0):
es un efecto de borde del régimen, no el mecanismo.

**El término que más masa alineada carga no es el que fabrica el dip.** En
la sub-suma alineada misma ($p=13$, $z=5$), $B_{\mathrm{gen}}^{(p)}$ se
reparte $\phi^B=(0.0075,\,-0.0001,\,0.0045)$: el (i) carga el 62%. Pero en
la combinación de fusión $2\tilde\phi_i-\phi_i$ su aporte se anula: la masa
$M_D$ es «la misma» alineada que unilateral, multiplicada por dos copias
contra una. Cargar masa $\ne$ fabricar el dip; la fusión es el filtro que
lo decide, y solo el (iii) no pasa ese filtro.

### 5.3 De dónde sale la forma $\log p/(p-1)$

- **El $1/(p-1)$ es densidad de la sub-suma, no de un término:** la propia
  masa unilateral ya lleva la forma: $2\overline{\tilde B^{(p)}}\big/
  \frac{\log p}{p-1}$ vale $0.103, 0.096, 0.096, 0.099, 0.097, 0.095, 0.090,
  0.088, 0.084$ para $p=7,\dots,37$ ($z=5$) — $\approx$ constante $\simeq
  0.09$. Es la densidad $\sim1/(p-1)$ de lados divisibles por $p$ entre los
  rugosos, por el tamaño típico del canal.
- **El $\log p$ es intensidad por par del canal ventana:** el aporte del
  (iii) al lado $A$ sigue la ley con $\kappa$ casi constante en todo el
  rango de $p$: $\kappa_3^A:=\mathrm{contrib}_3^A\cdot\frac{p-1}{\log p}
  \in[-0.031,-0.018]$ ($z=5$, los nueve primos; $\approx-0.025\pm20\%$). En
  el lado $B$, $\kappa_3^B$ decrece en el rango ($+0.056\to+0.016$), igual
  que decrece $\kappa_d$ del dip total en este rango finito (deriva de
  régimen del doc 219 §2: en el rango completo $[2000,2\cdot10^5]$,
  $\kappa_d\approx0.085$–$0.090$ constante; la atribución sigue a la señal
  en cada rango). En total,
  $\kappa_3^d/\kappa_d\in[0.94,1.12]$ ($z=5$): **la forma en $p$ del dip es
  la forma en $p$ del aporte del término (iii).**
- **Por qué el (iii) y no el (i):** el $\log p$ «obvio» — el factor
  explícito de $\log p\cdot M_D(n')$ — se cancela en la fusión porque
  $M_D(n')$ es una masa de divisores *del mismo nivel* $n'$ en ambos
  conjuntos. El $\log p$ que sobrevive es el del ancho logarítmico de la
  ventana $(D/p,D]$: $W$ suma sobre divisores en un intervalo de longitud
  $\log p$ en escala logarítmica, y $-U_{D/p}$ es su pieza activa. La ley
  del dip es, en este sentido, la firma de la ventana.

### 5.4 El mecanismo dentro del par: correlación $(3,3)$ positiva

Sumas con signo por pares de términos sobre los pares alineados genéricos
mixtos (medias $/(N\mathfrak S)$, agregado del diseño):

$$S^{(z=5)}=\begin{pmatrix}
-0.0020 & +0.0002 & -0.0029\\
+0.0002 & +0.0002 & -0.0011\\
-0.0029 & -0.0011 & \mathbf{+0.0084}
\end{pmatrix},
\qquad
S^{(z=11)}_{33}=+0.0013\ \text{(dominante también)}.$$

La entrada $(3,3)$ es la mayor y es **positiva**: $U_{D/p}(n')$ y
$U_{D/p}(N'-n')$ correlacionan en el mismo signo sobre pares
complementarios. Balance del término (iii) por conjunto ($p=13$, $z=5$):
unilateral $\tilde\phi_3^B=0.0065$ vs $\tilde\phi_3^A=0.0018$ (pesado en
$B$); alineado $\phi_3^A=0.0090$ vs $\phi_3^B=0.0045$ (pesado en $A$). La
alineación convierte masa del canal ventana de cruzada ($B$) en de mismo
signo ($A$): ese trasvase, multiplicado por la fusión $2\tilde\phi-\phi$,
es el dip. Los términos (1,1) y (1,3) son negativos y menores: la masa-$\mu$
alineada resta en neto, pero ya quedó compensada en §5.2.

*Estructura secundaria (no es el mecanismo del dip):* la masa alineada
genérica que vive en pares con al menos un lado volteado de clasificación
($m_D(n')\le D<p\,m_D(n')$) es el 19.7% de $B_{\mathrm{gen}}$ y el 36.4% de
$A_{\mathrm{gen}}$ en $z=5$ (2.2% y 5.1% en $z=11$); el estrato residual
$p^2$ carga el 14.5% de $B^{(p)}$ y el 18.0% de $A^{(p)}$ en $z=5$ (7.8% y
12.8% en $z=11$) pero su aporte al dip es $\le+0.0017$ (pequeño y positivo).
Dónde vive la masa y qué fabrica el dip son cosas distintas; el dip lo
decide la fusión por términos, no el volteo.

## 6. Forma cerrada derivable

**[T] Identidad de dos términos** (reagrupación exacta de la del doc 220):
para $p>z$, $p\nmid n'$,
$$U_D(pn')=\log p\cdot M_D(n')+W(n'),\qquad
W(n')=-\!\!\sum_{\substack{d\mid n'\\ D/p\,<\,d\,\le\,D}}\mu(d)\log(n'/d).$$

**[T] Identidad de fusión** (§2): el dip se descompone exactamente en
aportes por término vía $2\tilde\phi_i-\phi_i$, con resto $B^{00}$ neutro.

**[E] Ley del dip, forma atribuida** (rango del diseño, ambos regímenes):
$$\mathrm{dip}_d(p)=\mathrm{contrib}_{W}(p)\,\big(1+o(1)\big),
\qquad \mathrm{contrib}_{W}(p)\approx\kappa_W\,\frac{\log p}{p-1},
\quad \kappa_W\approx\kappa_d\ \text{(medido, §5.3)},$$
donde $\mathrm{contrib}_W$ es el aporte del bloque ventana en el reparto de
dos términos $\{\log p\,M_D,\,W\}$ (90–100% del dip para $p\le23$ en $z=5$;
el término $\log p\,M_D$ aporta $\approx0$), y en el refinamiento de tres
términos el portador es específicamente $-U_{D/p}$, con $U_D$ inerte. La
constante $\kappa_W$ es de régimen (crece con la escala, como la $\kappa$
del doc 219); la atribución — *qué* término, con *qué* forma en $p$ — es
estable entre regímenes y rangos medidos.

## 7. Veredicto honesto

1. **Un solo término fabrica el dip: el (iii), $-U_{D/p}(n')$.** En $z=5$
   aporta entre el 94% y el 112% del dip total en cada $p\in[7,37]$, por
   las dos masas a la vez; en $z=11$ es el único fabricante positivo (su
   exceso sobre el 100% a $p$ grande lo cancela el arrastre del término
   (i), que no tiene la forma del dip). El término (i)
   $\log p\cdot M_D(n')$ — el candidato «obvio» por su $\log p$ explícito —
   aporta $\approx0$: su masa es invariante bajo la fusión. El (ii) $U_D$
   es inerte salvo un efecto de borde en $z=5$, $p$ pequeño. El estrato
   residual $p^2$ y la masa $B^{00}$ no fabrican nada.
2. **La forma $\log p/(p-1)$ queda localizada combinatoriamente:** el
   $1/(p-1)$ es la densidad de la sub-suma unilateral (que ya nace con esa
   forma, $\kappa\approx0.09$ en $z=5$); el $\log p$ es la intensidad por
   par del canal ventana, cuyo ancho logarítmico es $\log p$. La ley del
   dip es la firma de la ventana $(D/p,D]$, no de la masa $M_D$.
3. **Mecanismo:** la alineación en $p$ correlaciona positivamente los dos
   kernels de umbral $D/p$ de los lados complementarios ($S_{33}>0$,
   dominante), trasvasando masa del canal ventana de $B$ a $A$; la fusión
   de las dos sub-sumas unilaterales en una alineada convierte ese trasvase
   en el déficit medido. Es un mecanismo *dentro* del nivel $N$ y *dentro*
   de un solo término de la identidad — exactamente donde el doc 220 dijo
   que tenía que estar, pero en el término contrario al que la forma
   $\log p$ sugería.
4. Alcance: régimen finito de los docs 218–220 ($z$ fijo,
   $D=\lfloor\sqrt N/2\rfloor$, $N\le5\cdot10^4$ para la descomposición;
   dip de validación hasta $2\cdot10^5$). La atribución es una identidad
   contable exacta sobre el régimen medido más leyes [E] para sus piezas;
   no es una asintótica del operador ($z\to\infty$, $D=\sqrt N/Y^2$,
   $T_F$ suavizado), que sigue sin medirse. El dip era una propiedad
   estadística del defecto, no la desigualdad misma: Goldbach sigue
   abierta y la gráfica no se mueve (38%). Nada de esto se publica ni se
   envía.

## 8. Cobertura y reproducibilidad

- Validación previa (puerta obligatoria): identidad en 300 tests propios
  (0 fallos, $3.6\cdot10^{-15}$); dip de $13\mid N$ reproducido ($-21.9\%$);
  totales del diseño contra el doc 220 a $8.4\cdot10^{-16}$ (§3). Sin esta
  puerta no se habría medido nada.
- Identidad verificada punto a punto sobre todo el estrato genérico del
  diseño durante el cómputo: peor error $5.3\cdot10^{-15}$, 0 violaciones.
- Cobertura: alineados 13,426 ($z=5$) + 7,815 ($z=11$) pares $(N,p)$
  generados = chequeados; no alineados 202,583 + 160,192 combinaciones
  generadas = chequeadas; sin submuestreo en ninguna pieza.
- Scripts: `g221/validate.py`, `g221/main.py`, `g221/analyze.py`,
  `g221/analyze2.py`, `g221/analyze3.py`; datos: `g221/221_datos.csv`
  (21,241 filas), `g221/221_unalineado.csv` (362,775 filas). Núcleo:
  `g220/core.py` (el de los docs 219–220, sin modificar).
