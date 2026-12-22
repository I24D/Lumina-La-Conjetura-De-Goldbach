# Doc 231 — La celda de dos semiprimos a parámetros reales: parametrización exacta (a,c,t), comparación firmada y su obstrucción exacta

2026-12-22 · Muse. Orden directa de Dal (2026-12-22 13:44 EST), tras el
cierre de los docs 228–230 y la corrección de escala del doc 229. **No se
repite el LP de los docs 212/230 ni la celda (2,3) del doc 228.** El
problema nuevo es la primera celda real donde el doc 230 (§5) localiza la
masa τ-negativa del contramodelo: la celda semiprima de ambos factores
$> D$. **Privado; no publicado, no subido, no enviado. El doc 206 no se
toca. La gráfica no se mueve (38 %).**
Etiquetas: [T] teorema / verificación exacta · [T-imp] teorema estándar
importado, citado · [P] plausible declarado · [N] chequeo numérico de
identidades exactas.

**Veredicto en una línea.** La celda de dos semiprimos admite
parametrización exacta por $(a,c,t)$ [T] y su suma queda atrapada entre
múltiplos explícitos del conteo de pares primos $\Pi(a,c)$ en dos
progresiones simultáneas [T]; la comparación firmada propuesta **no**
produce ninguna desigualdad unilateral con ahorro en ninguna subbanda
de exponentes: por familia es falsa (contraejemplo [N]: 229 de 6.102
familias examinadas cumplen $A(a,c) = B(a,c) > 0$, razón exactamente 1),
y sumada es equivalente al conteo de Dickson de la propia celda — el
**primer término exacto no acotado** es $R = \sum_{(a,c)} \Pi(a,c)$,
con $(L-\log 3)^2 R \le A_{\mathrm{tot}} \le (L-\log\tfrac32)^2 R$ [T]
y escala heurística $R \asymp c_R\, N(\log\ell)^2/(\ell^2 L^2)$ [P].

---

## 0. Parámetros y una advertencia de signo [T]

Los del proyecto (doc 228 §0): $L = \log N$, $\ell = \log\log N$,
$z = e^{L/\ell^2}$, $Y = \exp(L\log\ell/\ell)$,
$D = \lfloor \sqrt N/Y^2 \rfloor$, $J = (N/3, 2N/3)$, $q := N-n$,
$$T(n) = \rho(n)\sum_{d \mid n,\ d > D}\mu(d)\log(n/d), \qquad I + T = \rho\Lambda,$$
$N = 2^k$: $\mathfrak S(N) = 2C_2$, reserva $N\mathfrak S/6 =
\frac{C_2}{3}N = 0.2200539386\ldots \cdot N$, y $\gcd(n,q)=1$ automático
con $n$ impar.

**Advertencia de signo, registrada antes que nada [T].** En la celda de
este doc, $T(n) = -\log n$ y $T(q) = -\log q$: el producto es
$+\log n \cdot \log q \ge 0$ punto a punto. La celda **no** es un canal
negativo del sumando real $\Delta_{\mathrm{sym}}$; su papel adverso en
el doc 230 es *unilateral*: en el modelo factorizado, la distribución
$x$ carga masa sobre los tipos semiprimos $v_S = 2$ (ambos factores
$> D$, $\hat\tau \approx -1$) y esa masa τ-negativa, multiplicada por la
masa positiva de $y$ en (3a)/(4a)/(4b+), produce el producto negativo
de su §6 ($\hat\tau_C \cdot x = -0.51270$ contra $\hat\tau_C \cdot y =
+0.10640$). En el sumando real, el peligro de esta celda no es su
producto interno — es su **masa unilateral**
$M_1 = \sum_{n \in J,\, n \text{ SS}} \log n$, que multiplica perfiles
positivos del otro lado en los términos cruzados (esos cruces son las
celdas (2,3)/(2,4), fuera del alcance de este doc por orden de Dal).
Lo que Dal ordena aquí es controlar la celda en sí, con su
parametrización propia. Eso es lo que se hace; el §7 dice exactamente
qué parte queda demostrada y qué parte no.

## 1. La celda, exactamente [T]

### 1.1 Definición

La **celda de dos semiprimos** $\mathcal{SS}$ es el conjunto de pares
$(n, q)$, $q = N - n$, tales que
$$n = ab, \qquad q = cd,$$
con $a \le b$, $c \le d$ primos, y las restricciones verdaderas:

- $a, b, c, d > D$ (ambos factores $> D$ en ambos lados);
- en particular $a,b,c,d > z$ (rugosidad $\rho = 1$ automática, pues
  $D > z$);
- $n \in J$, i.e. $N/3 < ab < 2N/3$ (y entonces $q \in J$
  automáticamente);
- $n, q$ libres de cuadrados: $a \ne b$, $c \ne d$ (el soporte del
  doc 199; las diagonales $a=b$, $c=d$ se registran aparte en §3.3);
- $\gcd(n, q) = 1$: automático [T] — todo primo común divide a
  $N = 2^k$ y los cuatro primos son impares. Más aún: **los cuatro
  primos son automáticamente distintos dos a dos** [T]: si un primo
  $p$ aparece en ambos lados ($a=d$, $b=c$, $a=c$, $b=d$), entonces
  $p \mid n$ y $p \mid q$, luego $p \mid N$, imposible.

Sobre $\mathcal{SS}$, por la fórmula de semiprimos del doc 199
(= doc 228 §1.1):
$$T(n) = -\log n, \qquad T(q) = -\log q, \qquad
T(n)T(q) = \log n \cdot \log q,$$
con los pesos originales, sin aproximación. La suma de la celda es
$$A_{\mathrm{tot}} \;=\; \sum_{(n,q) \in \mathcal{SS}} \log n \cdot \log q \;\ge\; 0.$$

### 1.2 Subceldas mixtas que comparten la parametrización

La misma álgebra $(a,c,t)$ del §2 parametriza las subceldas donde un
lado es semiprimo con un factor $\le D$ (fórmula doc 228 §1.1:
$r \le D < s \Rightarrow T = -\log r$). Se registran, con su peso
exacto; **no** son la celda atacada, pero cualquier comparación que
use la retícula debe contarlas:

| subcelda | lado 1 | lado 2 | $T(n)$ | $T(q)$ | producto |
|---|---|---|---|---|---|
| $\mathcal{SS}$ | $a,b>D$ | $c,d>D$ | $-\log n$ | $-\log q$ | $\log n \log q$ |
| mixta-I | $a,b>D$ | $c\le D<d$ | $-\log n$ | $-\log c$ | $\log n \log c$ |
| mixta-II | $a\le D<b$ | $c,d>D$ | $-\log a$ | $-\log q$ | $\log a \log q$ |
| mixta-III | $a\le D<b$ | $c\le D<d$ | $-\log a$ | $-\log c$ | $\log a \log c$ |

(Las subceldas con algún $s \le D$ tienen $T = 0$ y están vacías en $J$
para $N$ grande: $n > N/3 > D^2$.) Todas tienen producto $\ge 0$; el
resto del doc trata solo $\mathcal{SS}$.

## 2. Parametrización por $(a,c)$ [T]

Fijos los factores menores $a$ (de $n$) y $c$ (de $q$), primos $> D$.

**Coprimidad automática [T].** $a \ne c$ (si $a = c$, entonces
$a \mid n$ y $a \mid q$, luego $a \mid N = 2^k$, imposible); siendo
primos distintos, $\gcd(a,c) = 1$.

**Solución particular [T].** Como $c \nmid N$ ($c$ impar, $N = 2^k$),
la congruencia $ab \equiv N \pmod c$ tiene solución única mód $c$:
$$b_0 \;=\; \big(a^{-1} N \bmod c\big) \in \{1, \dots, c-1\}, \qquad
d_0 \;=\; \frac{N - a b_0}{c} \in \mathbb Z,\ d_0 \ge 1,$$
con $a b_0 + c d_0 = N$ exactamente (y $d_0 \ge 1$ porque
$ab_0 \le a(c-1) < ac \le 2N/3 < N$). Toda solución entera de
$ab + cd = N$ con estos $(a,c)$ es
$$\boxed{\;b = b_0 + ct, \qquad d = d_0 - at, \qquad t \in \mathbb Z.\;}$$

**Extremos enteros exactos [T].** Con $B_{\max} = \big\lfloor
\lfloor (2N-1)/3 \rfloor / a \big\rfloor$ (el mayor $b$ con $3ab < 2N$)
y $B_{\mathrm{lo}} = \lfloor N/(3a) \rfloor + 1$ (el menor $b$ con
$3ab > N$):
$$t_{\min} = \max\Big\{\Big\lceil \tfrac{a - b_0}{c} \Big\rceil,\
\Big\lceil \tfrac{B_{\mathrm{lo}} - b_0}{c} \Big\rceil,\
\Big\lceil \tfrac{D + 1 - b_0}{c} \Big\rceil \Big\}, \qquad
t_{\max} = \min\Big\{\Big\lfloor \tfrac{B_{\max} - b_0}{c} \Big\rfloor,\
\Big\lfloor \tfrac{d_0 - c}{a} \Big\rfloor,\
\Big\lfloor \tfrac{d_0 - D - 1}{a} \Big\rfloor \Big\},$$
correspondientes, en orden, a $b \ge a$, $ab > N/3$, $b > D$ (redundante
tras $b \ge a > D$, registrada por completitud) y a $ab < 2N/3$,
$d \ge c$, $d > D$. Las condiciones $q \in J$ no añaden nada: son
equivalentes a $n \in J$. La **familia** $\mathcal F(a,c)$ es el
conjunto de $t \in [t_{\min}, t_{\max}]$ con $b_0 + ct$ y $d_0 - at$
ambos primos. Su longitud cumple
$$T(a,c) := t_{\max} - t_{\min} + 1 \;\le\; \frac{N}{3ac} + 1
\qquad [T],$$
y $T(a,c) = \frac{N}{3ac}(1 + o(1))$ cuando $N/(ac) \to \infty$ y la
ventana $J$ es la restricción activa [P, lectura directa de los
extremos]. En exponentes: con $\alpha = \log a / L$, $\gamma = \log c/L$
se tiene $\alpha, \gamma \in \big(\tfrac12 - \tfrac{2\log\ell}{\ell},\
\tfrac12\big)$ en toda la celda, $\log b/L, \log d/L = 1 - \alpha +
O(1/L)$, $1 - \gamma + O(1/L)$, y
$\log T(a,c) \le (1 - \alpha - \gamma)L + O(1) \le
\frac{4\log\ell}{\ell} L + O(1)$: **toda familia de la celda es corta**,
$T(a,c) \le Y^{4 + o(1)}$, mientras los valores $b, d$ son de tamaño
$N^{1/2 \pm o(1)}$. Este desajuste es la obstrucción del §6.

**Pesos originales [T].** Sobre $\mathcal F(a,c)$ el peso de cada
punto es, sin aproximación,
$$w(t) = \log\big(a(b_0+ct)\big) \cdot \log\big(c(d_0-at)\big).$$

## 3. La suma por familia ES un conteo de pares primos [T]

### 3.1 Trampa explícita de pesos

Como $n, q \in J$: $\log n, \log q \in [L - \log 3,\ L - \log\tfrac32]$.
Definiendo el conteo conjunto de la familia,
$$\Pi(a,c) \;=\; \#\{t \in [t_{\min}, t_{\max}] :\ b_0 + ct \text{ primo},\
d_0 - at \text{ primo}\}, \qquad
A(a,c) \;=\; \sum_{t} \mathbf 1_P(b_t)\mathbf 1_P(d_t)\, w(t),$$
se tiene, con constantes explícitas y sin ningún modelo:
$$(L - \log 3)^2 \, \Pi(a,c) \;\le\; A(a,c) \;\le\;
(L - \log \tfrac32)^2 \, \Pi(a,c) \qquad [T].$$
Es decir: $A(a,c)$ no es una suma analítica con cancelación interna;
es $\Pi(a,c)$ con un peso atrapado entre dos constantes explícitas
(que difieren en un factor $1 + O(1/L)$). Toda cota unilateral para
$A(a,c)$ con ahorro es, con el mismo ahorro, una cota para $\Pi(a,c)$,
y viceversa.

### 3.2 La expansión de $w(t)$ no separa nada [T]

$$w(t) = \underbrace{\log a \log c}_{\text{local}} \;+\;
\log a \cdot \log d_t \;+\; \log c \cdot \log b_t \;+\;
\underbrace{\log b_t \log d_t}_{\text{conjunto}},$$
pero las cuatro piezas de $A(a,c)$ llevan **el mismo indicador
conjunto** $\mathbf 1_P(b_t)\mathbf 1_P(d_t)$:
$$A(a,c) = \log a\log c \cdot \Pi(a,c) + \log a \cdot \Pi_d(a,c)
+ \log c \cdot \Pi_b(a,c) + \Pi_{bd}(a,c),$$
donde $\Pi_b, \Pi_d, \Pi_{bd}$ son las sumas ponderadas análogas sobre
el mismo conjunto de $t$ admisibles. **El término «local»
$\log a \log c$ no se separa: multiplica al conteo conjunto.**
Ninguna pieza es de tipo I por sí sola. Esto responde a la pregunta de
la orden: en la comparación, *no se cancela ningún término
local/diagonal que deje una correlación menor* — la correlación
conjunta es la totalidad de la suma.

### 3.3 Términos diagonales [T]

Los $t$ con $b_t = a$ (i.e. $n = a^2$, fuera del soporte libre de
cuadrados) o $d_t = c$ son a lo sumo **uno por condición y familia**
($t = (a-b_0)/c$ o $t = (d_0-c)/a$ si son enteros), aportan $\le L^2$
cada uno, y son exactamente computables. La diagonal $b_t = d_t$ es
vacía [T] (ese primo dividiría a $N$). Los diagonales **no** son la
obstrucción: son $O(1)$ por familia y están controlados; la
obstrucción es el bulto de $\Pi(a,c)$.

## 4. La comparación firmada propuesta, y qué queda de ella [T]

La comparación natural sobre la misma retícula: contra la suma de un
solo lado
$$B(a,c) \;=\; \sum_{t \in [t_{\min}, t_{\max}]} \mathbf 1_P(b_t)\, w(t)
\qquad (\text{solo } b \text{ primo; } d \text{ libre en su rango}),$$
que es la «celda análoga» obtenida al relajar la primalidad de $d$.
Entonces:
$$B(a,c) - A(a,c) \;=\; \sum_t \mathbf 1_P(b_t)\,
\big(1 - \mathbf 1_P(d_t)\big)\, w(t) \;\ge\; 0
\quad\text{término a término} \qquad [T].$$
**No hay cancelación alguna**: la diferencia es ella misma una suma
positiva con una condición conjunta ($b$ primo $\wedge$ $d$ compuesto).
La comparación $A(a,c) \le \kappa \cdot B(a,c)$ con un factor de
ahorro $\kappa < 1$ uniforme afirmaría que una fracción $\ge 1-\kappa$
de la masa con $b$ primo tiene $d$ compuesto — es decir, afirmaría
exactamente el contenido de $\Pi(a,c)$. Y ni siquiera el lado «fácil»
$B(a,c)$ es accesible por familia: es el conteo de primos en **una**
progresión aritmética de módulo $c \approx N^{1/2 - o(1)}$ con valores
$b \approx N^{1/2 \pm o(1)}$ — módulo en la barrera $\sqrt{\text{valor}}$,
fuera de Siegel–Walfisz (que exige módulo $\le (\log \text{valor})^A$)
y fuera de Bombieri–Vinogradov (que promedia sobre módulos; aquí el
módulo es único y máximo). Solo tras sumar en $(a,c)$ vuelve $B$ a ser
el conteo de semiprimos del §7, que sí es de tipo I.

**La celda «de un lado primo» no vive en esta retícula [T].** La
celda positiva sugerida como comparación — un lado primo, con su peso
$\Lambda$ exacto ($T = 0$ en un primo; el peso del lado es el de
$I + T = \rho\Lambda$) — exigiría $cd$ primo con $c > D > 1$ fijo:
**vacía sobre la retícula $(a,c,t)$**. La celda de lado primo genuina,
$ab + q = N$ con $q$ primo, se parametriza por fibras sobre $a$
solo ($q \equiv N \pmod a$, $b = (N-q)/a$ entero): sus fibras no
coinciden con las de $\mathcal F(a,c)$; el paso de un sistema de
fibras al otro es una biyección solo después de sumar sobre $c$, es
decir, es otra vez la correlación conjunta. No existe comparación
fibra a fibra con la celda de lado primo.

## 5. Contraejemplo a la comparación por familia [N]

Si la comparación $A(a,c) \le \kappa\, B(a,c)$ valiera con algún
$\kappa < 1$ uniforme por familia (la forma que necesitaría una
desigualdad unilateral «con ahorro» demostrada familia a familia),
bastaría una familia con $A(a,c) = B(a,c) > 0$ para refutarla: ahí la
razón es exactamente $1$. Tales familias existen en abundancia ya en
régimen finito. Chequeo [N] (`g231/check231.py`, con
$D_t = \lfloor \sqrt N/4 \rfloor$ como sustituto de régimen finito —
declarado: la fórmula asintótica de $D$ es degenerada a esta escala,
$D < 1$; el contraejemplo es sobre la retícula $(a,c,t)$ y la
condición de celda $a,b,c,d > D_t$, y no depende de la fórmula de $D$):

- Familias $(a,c)$ examinadas con $N = 2^k$, $k \in \{13, 15, 17, 19\}$:
  **6.102 generadas = 6.102 chequeadas**; con $A(a,c) = B(a,c) > 0$:
  **229**. En todas ellas el único $t$ con $b_t$ primo tiene también
  $d_t$ primo.
- Ejemplos explícitos ($N = 8192$, $D_t = 22$):
  $(a, c) = (23, 29)$, $b_0 = 17$, $d_0 = 269$, $t \in [4, 7]$, un solo
  $t$ admisible, $A = B = 69.136117$;
  $(a, c) = (23, 71)$, $b_0 = 66$, $d_0 = 94$, $t \in [1, 1]$,
  $A = B = 68.675824$;
  $(a, c) = (31, 43)$, $b_0 = 34$, $d_0 = 166$, $t \in [2, 3]$,
  $A = B = 68.662438$.

Conclusión [T, a partir del contraejemplo]: ningún ahorro por familia
es posible; el ahorro, si existe, solo puede nacer de promediar sobre
$(a,c)$ — y ese promedio es el conteo conjunto sumado del §7–§8, no
una comparación.

## 6. El intento de criba por familia y su punto exacto de fallo [T]/[T-imp]

La única herramienta unilateral estándar para $\Pi(a,c)$ es la criba
superior para las dos formas lineales $f_1(t) = ct + b_0$,
$f_2(t) = -at + d_0$. Sus datos locales son excepcionalmente limpios:

**Cómputo local [T].** Sea $\nu_p = \#\{t \bmod p : p \mid f_1(t)
f_2(t)\}$. Las dos raíces coinciden mód $p$ si y solo si
$ab_0 + cd_0 \equiv 0 \pmod p$; pero $ab_0 + cd_0 = N = 2^k$
exactamente, luego para $p$ impar las raíces **nunca** coinciden.
Resulta:
$$\nu_p = 2 \ (p \text{ impar}, p \nmid ac), \qquad
\nu_a = \nu_c = 1, \qquad \nu_2 = 1$$
(para $\nu_a$: $f_2 \equiv d_0 \not\equiv 0 \pmod a$ porque
$cd_0 \equiv N \not\equiv 0 \pmod a$; para $\nu_2$: $b_0 \equiv d_0
\pmod 2$ porque $ab_0 + cd_0$ es par con $a, c$ impares). La serie
singular de la familia es por tanto
$$\mathfrak S_2(a,c) \;=\; \prod_p \frac{1 - \nu_p/p}{(1 - 1/p)^2}
\;=\; 2C_2 \Big(1 + \frac{1}{a-2}\Big)\Big(1 + \frac{1}{c-2}\Big)
\;=\; 2C_2\big(1 + O(1/D)\big) \qquad [T],$$
uniforme y acotada en toda la celda — la serie singular **no** es la
obstrucción.

**El fallo es el nivel [T sobre T-imp].** La criba superior de
Selberg para dos formas lineales [T-imp: Halberstam–Richert] da
$\Pi(a,c) \ll \mathfrak S_2(a,c)\, T(a,c) / (\log Q)^2$ con nivel $Q$
sujeto a que el resto sea sumable, lo que fuerza $Q^2 \lesssim T(a,c)$.
Para que el término principal tenga el tamaño Hardy–Littlewood
$\asymp \mathfrak S_2\, T(a,c) \cdot (2/L)^2$ haría falta
$\log Q = \frac L2 (1 + o(1))$ (los valores $b_t, d_t$ tienen tamaño
$N^{1/2 \pm o(1)}$ y densidad de primos $\approx 2/L$). Pero
$\log Q \le \frac12 \log T(a,c)$, y en **toda** subbanda explícita de
exponentes
$$\Sigma_s:\quad \alpha, \gamma \in
\Big(\tfrac12 - \tfrac{2\log\ell}{\ell},\
\tfrac12 - \tfrac{(2-s)\log\ell}{\ell}\Big], \qquad s \in (0, 2)
\ \text{fijo},$$
(es decir $a, c \in (D, D Y^s]$, y $\log b/L, \log d/L \in
(\frac12, \frac12 + \frac{2\log\ell}{\ell})$), se tiene
$\log T(a,c) \le (4 - 2s)\,\frac{\log\ell}{\ell}\, L + O(1)$, luego
$\log Q \le (2 - s)\,\frac{\log\ell}{\ell}\, L (1 + o(1))$ y la cota
de criba excede el término principal de Hardy–Littlewood por el
factor
$$\left(\frac{L/2}{\log Q}\right)^2 \;\ge\;
\left(\frac{\ell}{(4 - 2s)\log\ell}\right)^2 (1 + o(1))
\;\longrightarrow\; \infty \qquad \text{para todo } s < 2 \text{ fijo},$$
mientras que en el extremo $s \to 2$ la familia tiene
$T(a,c) = O(1)$ y no hay nada que cribar. **No existe subbanda de la
celda donde la criba por familia dé el orden correcto, y el factor de
pérdida está calculado exactamente.** Sumar la cota de criba sobre
$(a, c)$ no rescata nada: $\sum_{a,c} \mathfrak S_2(a,c) T(a,c)$ es,
salvo el factor $(\log Q)^{-2}$ variable, el propio conteo conjunto
sumado del §7.

## 7. Lo que sí está demostrado, y el primer término no acotado [T]/[P]

**Masa unilateral [T].** El conteo de semiprimos de la celda en $J$ es
de tipo I puro (suma doble sobre intervalos, cotas de Chebyshev
$\pi(x) \ll x/\log x$ y Mertens $\sum_{D < p \le x} 1/p =
\log\log x - \log\log D + o(1) \approx \frac{4\log\ell}{\ell}$):
$$\#\{n \in J : n = ab,\ a, b > D\} \;\ll\; \frac{16}{3}\,
\frac{N\log\ell}{\ell L}\,(1 + o(1)), \qquad
M_1 = \sum_{n \in J \cap \mathcal{SS}\text{-lado}} \log n \;\ll\;
\frac{16}{3}\, \frac{N \log\ell}{\ell}\,(1 + o(1)) \qquad [T],$$
(constantes de Chebyshev/Mertens no optimizadas). En particular la
masa unilateral real de la celda es $o(N)$ y queda por debajo de la
reserva $0.22005\,N$ por un factor $\asymp \ell/\log\ell \to \infty$:
**la masa que el contramodelo del doc 230 carga sobre estos tipos
($\hat\tau \approx -1$ por unidad de masa, parte de un total
$\hat\tau_C \cdot x = -0.51270$) no tiene contrapartida real a esa
escala** — en el mundo real la celda es pequeña; lo que no se puede
demostrar hoy es su suma conjunta, no su masa unilateral. (Y $M_1$ no
acota los términos cruzados: acotarlos exigiría la ley conjunta con
el otro lado, que es el muro de los docs 228–230.)

**Cota trivial de la suma conjunta [T].** De $A_{\mathrm{tot}} \le
L \cdot M_1$:
$$A_{\mathrm{tot}} \;\ll\; \frac{16}{3}\, N L\, \frac{\log\ell}{\ell}\,
(1 + o(1)) \qquad [T],$$
que pierde un factor $\asymp L\ell/\log\ell \to \infty$ frente a la
escala propia de la celda.

**Primer término exacto no acotado.** Sumando la trampa del §3.1
sobre todas las familias:
$$\boxed{\;(L - \log 3)^2 \, R \;\le\; A_{\mathrm{tot}} \;\le\;
(L - \log\tfrac32)^2 \, R, \qquad
R \;=\; \sum_{(a,c)} \Pi(a,c)\;} \qquad [T],$$
la suma sobre los $(a,c)$ de la celda. $R$ es el número de
representaciones de $N$ como $ab + cd$ con los cuatro primos $> D$
— un conteo de pares primos en progresiones simultáneas
$(ct + b_0,\ -at + d_0)$, familia a familia. Su escala, por las
densidades estándar declaradas (densidad de semiprimos $\mathcal{SS}$
en $J$: $\frac{3\log\ell}{\ell L}(1+o(1))$ por lado, de §7):
$$R \;\asymp\; c_R\; \frac{N(\log\ell)^2}{\ell^2 L^2},
\qquad A_{\mathrm{tot}} \;\asymp\; c_R\, \frac{N(\log\ell)^2}{\ell^2},
\qquad c_R = O(1) \text{ absoluta (no fijada aquí)} \qquad [P].$$
Obsérvese que $A_{\mathrm{tot}} = o(N)$ a esta escala [P]: la celda
es heurísticamente despreciable frente a la reserva. Lo no acotado no
es su tamaño esperado — es su **demostración**: cualquier cota
$R \le C \cdot N(\log\ell)^2/(\ell^2L^2)$ con $C$ explícita, o incluso
$A_{\mathrm{tot}} \le \delta N$ con $\delta < \frac{16}{3}
L\log\ell/\ell$ mejorando el factor perdido, es exactamente el input
que falta.

## 8. Equivalencia residual [T]

Juntando §3.1, §5 y §6, la afirmación precisa es:

> **(E231)** Para cualquier subbanda $\Sigma_s$ como en §6, una
> desigualdad unilateral para la suma de la celda sobre $\Sigma_s$
> con ahorro sobre la cota trivial del §7 — en particular cualquier
> cota del orden heurístico de §7 con constante explícita — es
> equivalente, vía la trampa de pesos [T] y con pérdida a lo sumo
> $1 + O(1/L)$, a la misma cota para el conteo de pares primos
> $$R_s \;=\; \#\big\{(a,c,t) \in \Sigma_s :\ b_0 + ct \text{ y }\
> d_0 - at \text{ ambos primos}\big\},$$
> es decir, a un conteo tipo Dickson de dos formas lineales en
> progresión simultánea, uniforme en los coeficientes
> $(a, c) \approx N^{1/2 - o(1)}$, con longitudes de familia
> $T(a,c) \le Y^{4 - 2s + o(1)}$ muy por debajo del nivel
> $N^{1/4}$ que cualquier criba o BV necesitaría para ver la
> densidad $(2/L)^2$. No se sustituye ningún indicador de primo por
> un modelo independiente en esta equivalencia: es una identidad de
> conteos, no una heurística.

La comparación propuesta por la vía $(a,c,t)$ queda así refutada en
su forma por familia (§5) y reducida, en su forma sumada, a (E231).

## 9. Chequeos [N] — cobertura declarada

Script: `g231/check231.py` (rc = 0; salida en `g231/check231.log`).
Identidades exactas verificadas por enumeración directa; generados =
chequeados en cada línea, sin submuestreo silencioso:

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| fórmula de $T$ en semiprimos (coeficientes enteros de $\log p$, suma de divisores vs forma cerrada; regímenes $D<r$: 2.098, $r\le D<s$: 1.977, $D\ge s$: 1.925) | 6.000 | 6.000 | 0 |
| parametrización $(a,c)$: conjunto $\{b_0+ct, d_0-at\}$ con $[t_{\min}, t_{\max}]$ exactos vs fuerza bruta sobre $b$ primo ($N = 2^k$, $k=11..16$, y $N$ par genérico con $c \nmid N$; $D_t = 0$ y $D_t = \lfloor\sqrt N/4\rfloor$); 310 puntos $(b,d)$ en los conjuntos brutos | 526 familias | 526 | 0 |
| identidad $ab_0 + cd_0 = N$ y conteos locales $\nu_p$ ($\nu_p = 2$ impar $p \nmid acN$; $\nu_a = \nu_c = 1$; $\nu_2 = 1$) | 134 familias | 134 | 0 |
| contraejemplo §5: familias con $A = B > 0$ entre las examinadas ($N = 2^{13}, 2^{15}, 2^{17}, 2^{19}$, $D_t = \lfloor\sqrt N/4\rfloor$) | 6.102 familias | 6.102 | 229 con $A=B>0$ |
| trampa de pesos del §3.1 en los puntos de celda hallados | 242 | 242 | 0 |

Nota de honestidad del chequeo de $\nu_p$: en $N$ par genérico las
raíces coinciden mód $p$ exactamente cuando $p \mid N$ (porque
$ab_0 + cd_0 = N$), y el chequeo lo confirma — para $N = 2^k$ eso deja
solo $p = 2$, que es el caso del doc. Los chequeos usan $D_t$ de
régimen finito donde la fórmula asintótica de $D$ es degenerada; son
verificaciones de identidades algebraicas, no evidencia asintótica.

## 10. Veredicto por etiquetas y qué queda abierto

- **[T]** La celda $\mathcal{SS}$ con sus restricciones verdaderas y
  pesos exactos $T(n)T(q) = \log n \log q$ (§1); las subceldas mixtas
  que comparten la retícula (§1.2); la distinción automática de los
  cuatro primos y la coprimidad $\gcd(a,c)=1$ (§§1–2); la
  parametrización $b = b_0 + ct$, $d = d_0 - at$ con extremos enteros
  exactos (§2); la trampa $A(a,c) \asymp \Pi(a,c)$ con constantes
  explícitas $(L-\log 3)^2$, $(L-\log\frac32)^2$ (§3.1); que ninguna
  pieza de la expansión de $w(t)$ se separa del indicador conjunto
  (§3.2); que $B - A \ge 0$ término a término, sin cancelación (§4);
  que la celda de lado primo es vacía sobre esta retícula (§4); los
  conteos locales $\nu_p$ y la serie singular
  $\mathfrak S_2(a,c) = 2C_2(1 + \frac1{a-2})(1 + \frac1{c-2})$ (§6);
  la masa unilateral $M_1 \ll \frac{16}{3} N\log\ell/\ell$ y la cota
  trivial $A_{\mathrm{tot}} \ll \frac{16}{3} NL\log\ell/\ell$ (§7); la
  equivalencia (E231) (§8).
- **[T-imp]** La forma de la cota superior de criba para dos formas
  lineales (Selberg / Halberstam–Richert) usada en §6; la conclusión
  de nivel se sigue de ella por aritmética de exponentes [T].
- **[P]** La escala $R \asymp c_R N(\log\ell)^2/(\ell^2L^2)$ y
  $A_{\mathrm{tot}} \asymp c_R N(\log\ell)^2/\ell^2 = o(N)$ (§7);
  $T(a,c) = \frac{N}{3ac}(1+o(1))$ cuando la ventana $J$ es la
  restricción activa (§2).
- **[N]** Los cinco chequeos del §9 (rc = 0), incluido el
  contraejemplo del §5: 229 familias con razón $A/B$ exactamente 1.
- **No logrado, declarado:** ninguna desigualdad unilateral con
  ahorro para la suma de la celda, en ninguna subbanda $\Sigma_s$ —
  el factor de pérdida de la criba por familia,
  $\big(\frac{\ell}{(4-2s)\log\ell}\big)^2 \to \infty$, está calculado
  y el contraejemplo por familia es explícito.
- **Primer término exacto no acotado:** $R = \sum_{(a,c)} \Pi(a,c)$,
  atrapado contra $A_{\mathrm{tot}}$ en §7, de escala
  $N(\log\ell)^2/(\ell^2L^2)$ [P]. Es el mismo muro de fondo que
  (I228)/(I229) — una correlación $\Lambda$ genuinamente conjunta —
  visto ahora dentro de la celda que el doc 230 señaló: ni siquiera
  la celda «positiva» de dos semiprimos se puede *preciar* sin un
  input bilineal, aunque su masa unilateral [T] y su positividad
  punto a punto [T] sí están demostradas.
- **Qué queda abierto:** (i) (E231) en cualquier subbanda — un conteo
  de Dickson uniforme en coeficientes $\approx N^{1/2-o(1)}$ con
  familias de longitud $N^{o(1)}$; (ii) los términos cruzados de esta
  celda contra los perfiles positivos (3a)/(3c)/(4a)/(4b+), que son
  donde la celda podría dañar $\Delta_{\mathrm{sym}}$ de verdad y que
  este doc no toca por la orden recibida; (iii) la constante $c_R$
  de §7. Goldbach sigue abierta; la gráfica no se mueve (38 %).

*Documento local y privado. No publicado, no subido a GitHub ni a
Supabase, no enviado a ningún chat (orden de Dal, 2026-12-21 y
2026-12-22). El doc 206 y sus shards no fueron tocados.*

---

## Erratas (auditoría de Dal, 2026-12-22)

Dal confirmó los §§1–4 y las raíces locales del §6, salvo los dos
puntos siguientes. Se registran sin reescribir el cuerpo; los chequeos
mecánicos están en `g232/check232.py` (rc = 0).

**E1 — El intervalo exacto del soporte libre de cuadrados usa
desigualdades estrictas.** En §1.1 la celda exige $a \ne b$, $c \ne d$,
pero los extremos de §2 están escritos con $b \ge a$ y $d \ge c$ (los
términos $\lceil (a - b_0)/c \rceil$ y $\lfloor (d_0 - c)/a \rfloor$):
el intervalo $[t_{\min}, t_{\max}]$ de §2 es el de la retícula
**con** diagonales, no el del soporte libre de cuadrados. La
afirmación corregida es: el intervalo exacto del soporte libre de
cuadrados se obtiene con $b > a$, $d > c$ estrictos — i.e.
$\lceil (a + 1 - b_0)/c \rceil$ y $\lfloor (d_0 - c - 1)/a \rfloor$
en esos dos términos — o, equivalentemente, eliminando
explícitamente los puntos diagonales del intervalo de §2. Los puntos
eliminados son a lo sumo uno por condición y familia (el $t$ con
$b_t = a$, resp. $d_t = c$, si es entero y cae en el intervalo), en
consonancia con §3.3; ninguna conclusión del doc cambia (la trampa
§3.1, la comparación §4 y (E231) son insensibles a $O(1)$ puntos por
familia, y §3.3 ya los controlaba por separado). Chequeo [N]
(`g232/check232.py`, chequeo C): intervalo estricto = intervalo de §2
menos exactamente los puntos diagonales, y a lo sumo un $t$ por
diagonal y familia, verificado contra fuerza bruta en
**5.038 familias generadas = 5.038 chequeadas, 0 fallos** ($N = 2^k$,
$k = 11..16$, $D_t \in \{0, \lfloor\sqrt N/4\rfloor\}$); 192 familias
presentaron exactamente un punto diagonal.

**E2 — En §6, el tope de longitud en la subbanda $\Sigma_s$ es
$Y^4$, no $Y^{4-2s}$.** Para $a, c \in (D, DY^s]$ se tiene
$ac > D^2 = N/Y^4$, luego de $T(a,c) \le \frac{N}{3ac} + 1$ [T, §2]
solo se sigue $T(a,c) \le Y^4/3 + 1 \le Y^4 + O(1)$: la afirmación de
§6 «$\log T(a,c) \le (4-2s)\frac{\log\ell}{\ell}L + O(1)$» es
incorrecta para esa subbanda. El tope $Y^{4-2s}$ corresponde a la
banda complementaria $a, c \ge DY^s$ (donde $ac \ge D^2Y^{2s}$). La
corrección se propaga a la mención de $T(a,c) \le Y^{4-2s+o(1)}$ en
(E231) §8, que debe leerse $Y^{4+o(1)}$ sobre $\Sigma_s$. **La
conclusión cualitativa no cambia:** con el tope correcto, el nivel de
criba por familia cumple $\log Q \le \frac12 \log T(a,c) \le
2\,\frac{\log\ell}{\ell}L(1+o(1))$ en toda $\Sigma_s$, y el factor de
pérdida frente a Hardy–Littlewood es
$\big(\frac{\ell}{4\log\ell}\big)^2(1+o(1)) \to \infty$: sigue sin
existir subbanda donde la criba por familia dé el orden correcto.
Chequeo [N] (`g232/check232.py`, chequeo D; régimen finito
$D_t = \lfloor\sqrt N/4\rfloor$, $Y_t = (N/D_t^2)^{1/4} \approx 2$,
$s = 1$): **392 familias generadas = 392 chequeadas, 0 fallos** —
$T(a,c) \le N/(3ac)+1$ y $T(a,c) \le Y_t^4 + 1$ en toda la subbanda
(máximo observado $T = 5$), con **4 familias con $T > Y_t^{4-2s} =
Y_t^2$**, lo que refuta mecánicamente el tope $Y^{4-2s}$ en
$\Sigma_s$; y en la banda $a, c \ge D_tY_t$: 1.292 familias, **0
violaciones** del tope $Y_t^{4-2s} + 1$, como corresponde.

**Precisión (i) — alcance de los testigos finitos del §5.** Los
testigos con $D_t$ refutan la comparación por familia $A(a,c) \le
\kappa B(a,c)$ en las familias finitas exhibidas; por sí solos **no**
excluyen una desigualdad asintótica en el régimen verdadero. La
conclusión de §5 debe leerse así: ningún ahorro por familia existe en
las 229 familias exhibidas, y la forma sumada de la comparación se
reduce a (E231) — que es una identidad de conteos y no depende de los
testigos.

**Precisión (ii) — SS×SS es positivo.** El producto de la celda es
$\ge 0$ punto a punto (§0): para un *minorante* de $\Delta_{\mathrm{sym}}$
la celda $\mathcal{SS}$ no necesita cota superior alguna. La
obstrucción (E231) concierne a *preciar* su suma conjunta — necesario
para controlar términos cruzados y errores, no para minorizar
$\Delta_{\mathrm{sym}}$ vía esta celda.
