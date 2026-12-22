# Doc 232 — Descarte de la subbanda de la celda (b) con $r \le N^{1/2-\varepsilon}$: criba superior de dimensión 2 por familia y la ganancia armónica en $e$

2026-12-22 · Muse. Orden directa de Dal (2026-12-22 15:51 EST), tras
su auditoría del doc 231. Blanco fijado por Dal: **una subbanda de la
celda (b) del doc 228**, con $\varepsilon = 1/20$ fijo. **Prohibido
usar BV para el perfil; prohibido atribuir condición necesaria a
(I228).** No se repite el LP de los docs 212/230 ni la celda de dos
semiprimos del doc 231. **Privado; no publicado, no subido, no
enviado. El doc 206 no se toca. La gráfica no se mueve (38 %).**
Etiquetas: [T] teorema / verificación exacta · [T-imp] teorema
estándar importado, citado con sus hipótesis · [P] plausible
declarado · [N] chequeo numérico de identidades exactas.

**Veredicto en una línea.** **PROBADO** [T sobre T-imp]: la subbanda
$\mathcal B_\varepsilon$ de la celda (b) con $r \le N^{1/2-\varepsilon}$
tiene débito ponderado
$\bigl|S_{(b)}^{\mathcal B_\varepsilon}(N)\bigr| \le
C(\varepsilon)\, N \frac{(\log\ell)^3}{\ell}\,(1+o(1)) +
O\!\big(N^{1-\frac{4\varepsilon}{5}+o(1)}L^2\big) = o(N)$,
con la constante explícita $C(\varepsilon) = 20 \cdot 2C_2 \cdot
(10/\varepsilon)^2 \cdot C_s$ ($C_s$ la constante absoluta de la criba
superior de dimensión 2 importada; para $\varepsilon = 1/20$:
$C(1/20) \approx 1.06 \times 10^6 \cdot C_s$), luego la reserva
$\frac{C_2}{3}N$ la absorbe con un factor de holgura
$\asymp \ell/(\log\ell)^3 \to \infty$ — **sin BV y sin (I228)**. El
borde $r > N^{1/2-\varepsilon}$ sigue **abierto**: de este descarte
**no** se deduce la celda (b) completa ni $\Delta_{\mathrm{sym}}$.

---

## 0. Parámetros y la subbanda exacta

Los del proyecto (doc 228 §0): $L = \log N$, $\ell = \log\log N$,
$z = e^{L/\ell^2}$, $Y = \exp(L\log\ell/\ell)$,
$D = \lfloor \sqrt N/Y^2 \rfloor$, $J = (N/3, 2N/3)$, $N = 2^k$,
$\mathfrak S(N) = 2C_2$, reserva $N\mathfrak S/6 = \frac{C_2}{3}N
\approx 0.2200539386\,N$. Kernel $T$ del doc 197; celda (b) del doc
228 §1.3: $n = rs$ con $T(n) = -\log r$ ($z < r \le D < s$),
$q = p_1p_2p_3$ en la subcelda (3c) con $T(q) = +\log p_3$ (exactamente
un primo $> D$; los otros dos, $p_1 < p_2 \le D$, con $m = p_1p_2 > D$),
producto $-\log r \cdot \log p_3$, y $rs + p_1p_2p_3 = N$.

**La subbanda** (fijada por Dal; renombro $p_1 = c$, $p_2 = e$,
$p_3 = f$):
$$\mathcal B_\varepsilon = \Big\{ (r,s,c,e,f) :\ rs + cef = N,\
\text{los cinco primos},\ z < r \le N^{1/2-\varepsilon},\
s > D,\ z < c < e \le D < f,\ D < ce \le \tfrac{2N}{3D} \Big\},$$
con $\varepsilon = 1/20$ fijo (el argumento vale para todo
$\varepsilon \in (0, 1/4)$ fijo). Su débito es
$S_{(b)}^{\mathcal B_\varepsilon}(N) =
-\sum_{\mathcal B_\varepsilon} \log r \, \log f$, y acoto su módulo.

**La subbanda está dentro de la celda (b) [T].** Falta ver
$r \le D < s$ (lo demás es la definición de (b)/(3c)):
$r \le N^{1/2-\varepsilon} < D$ para $N$ grande, pues
$D = N^{1/2}/Y^2$ y $Y^2 < N^\varepsilon \iff 2\log\ell < \varepsilon\ell$
✓; y en la celda $rs > N/3$, luego $s > \frac{N}{3r} \ge
\frac13 N^{1/2+\varepsilon} > D$ para $N$ grande ✓. Además
$\gcd(n, q) = 1$ es automático ($N = 2^k$, todo primo impar), los
cinco primos son distintos dos a dos [T, mismo argumento del doc 228
§0], y la representación $q = cef$ con $c < e \le D < f$ es única:
cada punto de la subbanda pertenece a **exactamente una familia**
$(r, c, e)$.

**No vacuidad [P].** La población esperada de $\mathcal B_\varepsilon$
es $\asymp c_{\mathcal B}\, N(\log\ell)^2/\ell \to \infty$ (densidades
estándar declaradas: es el cálculo del doc 229 §1 restringido a
$r \le N^{1/2-\varepsilon}$, que conserva la fracción
$\to 1 - 2\varepsilon = 9/10$ de la masa en $\log r$ de la celda
entera, pues esa masa es uniforme en $\log r \in (L/\ell^2, L/2)$).
El descarte de §5 no es por vacuidad: es una cota superior demostrada
sobre una suma con población heurística $\to \infty$.

## 1. Parametrización por familia [T]

Fijos $r, c, e$ (primos distintos; las familias con $r \in \{c, e\}$
no contienen ningún punto — de $rs + cef = N$ se seguiría $r \mid N$ —
y se excluyen de la suma sin pérdida). Como $\gcd(r, ce) = 1$ y
$ce \nmid N$ ($ce$ impar $> 1$, $N = 2^k$), la congruencia
$rs \equiv N \pmod{ce}$ tiene solución única mód $ce$:
$$s_0 = \big(N r^{-1} \bmod ce\big) \in \{1, \dots, ce-1\}, \qquad
f_0 = \frac{N - r s_0}{ce} \in \mathbb Z,\quad f_0 \ge 1$$
($f_0 \ge 1$ porque $rs_0 \le r \cdot ce \le N^{1-\varepsilon+o(1)} <
N$, ver abajo). Toda solución entera positiva de $rs + cef = N$ con
estos $(r, c, e)$ es
$$\boxed{\;s(t) = s_0 + ce\,t, \qquad f(t) = f_0 - r\,t, \qquad
t \in \mathbb Z\;} \qquad [T]$$
(dos formas lineales ligadas por un parámetro). El **intervalo
ampliado** es el de todas las soluciones positivas:
$t \in [0,\ \lfloor (f_0 - 1)/r \rfloor]$, de longitud
$$T(r,c,e) \;\le\; \frac{N}{rce} + 1 \;\le\; \frac{2N}{rce}
\qquad [T],$$
y los puntos de la subbanda de la familia son un **subconjunto** de
los $t$ de ese intervalo con $s(t), f(t)$ primos (las condiciones
$rs \in J$, $f > D$ solo recortan). Además
$$rce \;\le\; N^{1/2-\varepsilon} \cdot \frac{2N}{3D}
\;=\; \tfrac23\, N^{1-\varepsilon} Y^2 \;=\; N^{1-\varepsilon+o(1)}
\qquad [T],$$
luego $T(r,c,e) \ge \frac32 N^{\varepsilon}/Y^2 =
N^{\varepsilon - o(1)} \to \infty$ uniformemente en la subbanda: hay
sitio para un nivel de criba fijo $N^\delta$. Esto es exactamente lo
que el borde $r > N^{1/2-\varepsilon}$ no tiene (§6).

Chequeo [N] de esta sección: §7, chequeo A (480 = 480, 0 fallos).

## 2. Raíces locales: uniformes para $N = 2^k$ [T]

Para las formas $g_1(t) = s_0 + ce\,t$, $g_2(t) = f_0 - r\,t$ sea
$\nu_p = \#\{t \bmod p : p \mid g_1(t) g_2(t)\}$. Las dos raíces
coinciden mód $p$ solo si existe $t$ con $p \mid s(t)$ y $p \mid f(t)$,
lo que daría $p \mid rs(t) + cef(t) = N = 2^k$: para $p$ impar es
imposible. El resto es lectura directa (idéntico en espíritu al
cómputo del doc 231 §6, confirmado por Dal):

- $p$ impar, $p \nmid rce$: cada forma tiene pendiente invertible
  mód $p$; dos raíces distintas: $\nu_p = 2$.
- $p = r$: $g_2 \equiv f_0 \not\equiv 0 \pmod r$ (pues
  $cef_0 \equiv N \not\equiv 0 \pmod r$); $g_1$ tiene una raíz:
  $\nu_r = 1$. Análogamente $\nu_c = \nu_e = 1$ (la raíz viene de
  $g_2$; $g_1 \equiv s_0 \not\equiv 0$ mód $c$ y mód $e$ porque
  $rs_0 \equiv N \not\equiv 0$).
- $p = 2$: $r, ce$ impares y $rs_0 + cef_0 = N$ par fuerzan
  $s_0 \equiv f_0 \pmod 2$; ambas pendientes son impares, las dos
  raíces coinciden: $\nu_2 = 1$.

En particular $\nu_p \le 2$ y $\nu_p < p$ para todo $p$, y la serie
singular de la familia es
$$\mathfrak S_2(r,c,e) \;=\; \prod_p
\frac{1 - \nu_p/p}{(1 - 1/p)^2} \;=\; 2C_2 \prod_{p \in \{r,c,e\}}
\Big(1 + \frac{1}{p-2}\Big) \;\le\;
2C_2\Big(1 + \frac{1}{z-2}\Big)^3 \;=\; 2C_2\big(1 + o(1)\big)
\qquad [T],$$
**uniforme en toda la subbanda** (el factor de $p=2$ ya coincide con
el de $2C_2$; en $p \in \{r,c,e\}$ se sustituye el factor gemelo
$(1-\frac2p)(1-\frac1p)^{-2}$ por $(1-\frac1p)^{-1}$, cociente
$\frac{p-1}{p-2}$). Las raíces locales **no** son la obstrucción —
igual que en el doc 231, pero aquí el nivel sí alcanza (§3).

Chequeo [N]: §7, chequeo B (225 = 225, 0 fallos).

## 3. Criba superior de dimensión 2 con corte $R = N^{\varepsilon/10}$ [T-imp]/[T]

**Input importado [T-imp]** (criba superior de Selberg de dimensión
$\kappa = 2$; Halberstam–Richert, *Sieve Methods*, cap. 7; cf.
Friedlander–Iwaniec, *Opera de Cribro*, §6): para dos formas lineales
con densidades locales $\nu_p \le 2$, $\nu_p < p$, y serie singular
$\mathfrak S_2$, existe una constante absoluta $C_s$ tal que para
todo intervalo $I$ de longitud $T$ y todo $R$ con $R^2 \le T^{1/2}$,
$$\#\{t \in I : g_1(t),\, g_2(t) \text{ ambos primos}\}
\;\le\; C_s\, \mathfrak S_2\, \frac{T}{(\log R)^2}
\;+\; O\!\big(R^{2+o(1)}\big),$$
donde el resto es $\sum_{d \le R^2} 2^{\omega(d)} \ll R^{2+o(1)}$
(error $\le 1$ por clase residual y raíz, independiente de los
coeficientes). **Esto no es BV**: es una cota superior de criba pura
sobre un intervalo, sin promedios sobre módulos ni discrepancias en
progresiones; ninguna hipótesis de (I228) se usa.

**Verificación de hipótesis en la subbanda [T].** Con
$R = N^{\varepsilon/10}$: $(\log R)^2 = (\varepsilon/10)^2 L^2$, y
$R^2 = N^{\varepsilon/5} \le T(r,c,e)^{1/4}$ para $N$ grande, porque
$T(r,c,e) \ge N^{\varepsilon-o(1)}$ (§1) y $\varepsilon/5 <
\varepsilon/4$ ✓. Las $\nu_p$ son las de §2 ✓. Luego, por familia,
$$\#\{t : s(t), f(t) \text{ primos}\} \;\le\;
C_s \cdot 2C_2 \cdot \frac{100}{\varepsilon^2} \cdot
\frac{N}{rce\,L^2}\,\big(1 + o(1)\big)
\;+\; O\!\big(R^{2+o(1)}\big) \qquad [T\ \text{sobre T-imp}],$$
usando $T(r,c,e) \le \frac{N}{rce} + 1 = \frac{N}{rce}(1 + o(1))$
(pues $\frac{N}{rce} \ge N^{\varepsilon-o(1)} \to \infty$) y
$\mathfrak S_2 \le 2C_2(1+o(1))$.

**Suma del resto [T].** Ponderando por $\log r \cdot \log f \le L^2$
y sumando sobre las familias: el número de familias es
$\#\{r\} \cdot \#\{(c,e)\} \le N^{1/2-\varepsilon} \cdot
\big(\frac{2N}{3D}\big)^{1+o(1)} = N^{1-\varepsilon+o(1)}$ (conteo
entero crudo $\#\{(c,e) : ce \le X\} \ll X^{1+o(1)}$). Total:
$$\text{resto total} \;=\;
O\!\Big(N^{1-\varepsilon+o(1)} \cdot R^{2+o(1)} \cdot L^2\Big)
\;=\; O\!\Big(N^{1-\frac{4\varepsilon}{5}+o(1)} L^2\Big)
\qquad [T],$$
y para $\varepsilon = 1/20$: $O\big(N^{24/25 + o(1)} L^2\big) =
o(N)$ ✓. Es la forma pedida por Dal, verificada: el exponente
sobrante es $1 - \varepsilon + \varepsilon/5 = 1 - 4\varepsilon/5$.

## 4. Las tres sumas armónicas [T] — el corazón del argumento

El débito se suma sobre $(r, c, e)$ con peso $1/(rce)$ (§5). Las
sumas son de Mertens sobre rangos exactos; la ganancia está en $e$.

**Suma en $r$ [T].** $z < r \le N^{1/2-\varepsilon}$:
$$\sum_r \frac1r \;=\; \log\log N^{1/2-\varepsilon} - \log\log z +
o(1) \;=\; \log\big(\ell^2(\tfrac12 - \varepsilon)\big) + o(1)
\;\le\; 2\log\ell \qquad [T],$$
pues $\log\log z = \log(L/\ell^2) = \ell - 2\log\ell$ y
$\log\log N^{1/2-\varepsilon} = \ell + \log(\frac12 - \varepsilon)$.

**Suma en $c$ [T].** De $c < e$ y $ce \le \frac{2N}{3D}$:
$c < \sqrt{\frac{2N}{3D}} = N^{1/4} Y/\sqrt3 \cdot (1 + o(1))$, luego
$$\sum_c \frac1c \;\le\; \log\log\sqrt{\tfrac{2N}{3D}} - \log\log z +
o(1) \;=\; 2\log\ell - \log 4 + o(1) \;\le\; 2\log\ell
\qquad [T].$$

**Suma en $e$ para $c$ fijo [T] — la ganancia.** El rango exacto es
$$e \in I_c := \big(\max\{c,\ D/c\},\ \min\{D,\ \tfrac{2N}{3Dc}\}\big],$$
de $e > c$, $ce > D$, $e \le D$, $ce \le \frac{2N}{3D}$. Dos
observaciones de Dal, verificadas: $e > \sqrt{ce} > \sqrt D$ (por
$c < e$ y $ce > D$), y los dos extremos «activos» $D/c$ y
$\frac{2N}{3Dc}$ tienen cociente
$\frac{2N}{3Dc}\big/\frac{D}{c} = \frac{2N}{3D^2} = \frac23 Y^4$:
el intervalo en $\log e$ tiene ancho $\le 4\log Y + O(1)$ a altura
$\log e \ge \frac14 L - O(\log Y)$. Por Mertens,
$H_e(c) := \sum_{e \in I_c} \frac1e = \log\log B_c - \log\log A_c +
o(1) \le \frac{\log B_c - \log A_c}{\log A_c} + o(1)$, y por regímenes:

| régimen de $c$ | extremos activos | $H_e(c)$ |
|---|---|---|
| $z < c \le \frac23 Y^4$ | $(D/c,\ D]$ | $\le \frac{\log c}{\log D}(1+o(1)) \le 8\,\frac{\log\ell}{\ell}(1+o(1))$ |
| $\frac23 Y^4 \le c \le \sqrt D$ | $(D/c,\ \frac{2N}{3Dc}]$ | $\le \frac{4\log Y}{\frac14 L}(1+o(1)) \le 16\,\frac{\log\ell}{\ell}(1+o(1))$ |
| $\sqrt D < c < \sqrt{\frac{2N}{3D}}$ | $(c,\ \frac{2N}{3Dc}]$ | $\le \frac{4\log Y}{\frac14 L}(1+o(1)) \le 16\,\frac{\log\ell}{\ell}(1+o(1))$ |

En los tres: $\log B_c - \log A_c \le 4\log Y + O(1) =
4L\frac{\log\ell}{\ell}(1 + o(1))$ y $\log A_c \ge \frac L4 -
O(\log Y)$ (porque $A_c \ge \sqrt D$ en (i)–(ii) — $A_c = D/c \ge
\sqrt D$ si $c \le \sqrt D$ — y $A_c = c > \sqrt D$ en (iii)). Por
tanto, uniformemente en $c$:
$$\boxed{\;H_e(c) \;\le\; 20\,\frac{\log\ell}{\ell}
\quad \text{para } N \text{ grande}\;} \qquad [T],$$
mientras las sumas de $c$ y de $r$ son $O(\log\ell)$: **la suma en
$e$ es un factor $\asymp \ell/\log\ell$ más pequeña que las otras
dos**, porque el rango de $e$ a $c$ fijo es corto en escala
logarítmica (ancho $4\log Y = o(L)$) y está alto (a altura
$\ge \frac14 L$). Ensamblando:
$$\sum_{(c,e)} \frac{1}{ce} \;=\; \sum_c \frac1c H_e(c)
\;\le\; 2\log\ell \cdot 20\,\frac{\log\ell}{\ell}\,(1 + o(1))
\;=\; 40\,\frac{(\log\ell)^2}{\ell}\,(1 + o(1)) \qquad [T].$$

## 5. Ensamblaje: el descarte con constante explícita [T sobre T-imp]

El débito de una familia es
$\log r \cdot \log f \cdot \#\{t : s(t), f(t) \text{ primos}\}$ con
$\log r \le \frac L2$ y $\log f \le \log\frac{2N}{3D} =
\frac L2 + 2\log Y = \frac L2(1 + o(1))$ (pues $f \le
\frac{2N}{3ce} < \frac{2N}{3D}$). Con §3:
$$\text{débito}(r,c,e) \;\le\;
C_s \cdot 2C_2 \cdot \frac{100}{\varepsilon^2} \cdot
\frac{\log r \cdot \log f}{L^2} \cdot \frac{N}{rce}\,(1 + o(1))
\;+\; O\!\big(R^{2+o(1)} L^2\big)
\;\le\; C_s \cdot 2C_2 \cdot \frac{100}{\varepsilon^2} \cdot
\frac14 \cdot \frac{N}{rce}\,(1 + o(1)) + \cdots$$
Sumando con §4 ($\sum_r \frac1r \le 2\log\ell$,
$\sum_{c,e} \frac{1}{ce} \le 40 \frac{(\log\ell)^2}{\ell}(1+o(1))$)
y el resto total de §3:
$$\boxed{\;
\Big|S_{(b)}^{\mathcal B_\varepsilon}(N)\Big| \;\le\;
\underbrace{20 \cdot 2C_2 \cdot \Big(\frac{10}{\varepsilon}\Big)^2
\cdot C_s}_{=\;C(\varepsilon)} \cdot
N\,\frac{(\log\ell)^3}{\ell}\,\big(1 + o(1)\big)
\;+\; O\!\Big(N^{1-\frac{4\varepsilon}{5}+o(1)} L^2\Big)
\;} \qquad [T\ \text{sobre T-imp}]$$
(la constante sale de $\frac14 \cdot 2\log\ell \cdot
40\frac{(\log\ell)^2}{\ell} = 20 \frac{(\log\ell)^3}{\ell}$ y
$\frac{100}{\varepsilon^2} = (10/\varepsilon)^2$). Para
$\varepsilon = 1/20$: $(10/\varepsilon)^2 = 40\,000$ y
$$C(1/20) \;=\; 20 \cdot 2C_2 \cdot 40\,000 \cdot C_s
\;\approx\; 1.06 \times 10^6 \cdot C_s,$$
$$\Big|S_{(b)}^{\mathcal B_{1/20}}(N)\Big| \;\le\;
1.06\times 10^6 \cdot C_s \cdot N\,\frac{(\log\ell)^3}{\ell}
\,\big(1 + o(1)\big) \;+\; O\!\big(N^{24/25 + o(1)} L^2\big)
\;=\; o(N).$$
Como $(\log\ell)^3/\ell \to 0$ (no a infinito — el error corregido en
el doc 229 no se repite), la reserva $\frac{C_2}{3}N$ absorbe la
subbanda con holgura $\asymp \ell/(\log\ell)^3 \to \infty$:
**la subbanda $\mathcal B_{1/20}$ queda descartada.**

**Observación (contabilidad más fina) [T].** Sustituyendo
$\max \log r \cdot \sum_r \frac1r$ por $\sum_r \frac{\log r}{r} \le
(\frac12 - \varepsilon)L + O(1)$ [T-imp, Mertens] y usando
$\log f \le \frac L2 + 2\log Y$, la misma prueba da
$C'(\varepsilon) = 2C_2 (10/\varepsilon)^2 (10 - 20\varepsilon) C_s$
con $(\log\ell)^2/\ell$ en vez de $(\log\ell)^3/\ell$ (para
$\varepsilon = 1/20$: $\approx 4.8\times 10^5 \cdot C_s$). Se
registra la forma $(\log\ell)^3/\ell$ como teorema por ser la pedida;
la mejora es real pero no cambia el alcance.

## 6. Alcance: qué NO se deduce [T]

1. **El borde $r > N^{1/2-\varepsilon}$ sigue abierto.** Ahí
   $rce$ puede llegar a $N^{1-o(1)}$ (con $r \to D$ y
   $ce \to \frac{2N}{3D}$), la longitud de familia cae a
   $T = N^{o(1)}$, y ningún nivel fijo $R = N^\delta$ cumple
   $R^2 \lesssim T$: el paso §3 muere exactamente ahí. La constante
   $C(\varepsilon) \to \infty$ cuando $\varepsilon \to 0$ lo refleja.
2. **No se deduce la celda (b) completa**, ni (I229) — que es
   uniforme cuando $\alpha = \log r/L \to 1/2$ — ni
   $\Delta_{\mathrm{sym}} \ge -N\mathfrak S/6$. Este doc descarta una
   subbanda (que heurísticamente carga $\approx 9/10$ de la masa en
   $\log r$ de la celda [P]) y deja el borde, de masa heurística
   $\approx 1/10$, intacto.
3. **(I228) no se usa y no hace falta aquí.** La ruta de (I228) era
   BV para el peso del perfil (3c) a nivel $D^2$: suficiente para la
   celda entera si existiera, pero **no necesaria** — esta subbanda
   cae por criba superior pura por familia más la ganancia armónica
   en $e$, sin ningún input de tipo BV. Nada de lo anterior afirma
   que (I228) sea falsa ni que falle en otros rangos; simplemente no
   es la puerta de esta subbanda.
4. La cota es de **orden correcto salvo la constante** $C(\varepsilon)$
   y potencias de $\log\ell$: la escala heurística de la subbanda es
   $\asymp N(\log\ell)^2/\ell$ [P] y lo demostrado es
   $O_\varepsilon(N(\log\ell)^3/\ell)$ (resp.
   $O_\varepsilon(N(\log\ell)^2/\ell)$ con la observación de §5). No
   se afirma constante de Hardy–Littlewood.

## 7. Chequeos [N] — cobertura declarada

Script: `g232/check232.py` (rc = 0; salida en `g232/check232.log`).
Solo identidades exactas, por enumeración directa; generados =
chequeados en cada línea, sin submuestreo silencioso:

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| A: parametrización §1 — $s_0, f_0$, identidad $rs(t) + cef(t) = N$, intervalo ampliado $[0, \lfloor(f_0-1)/r\rfloor]$ y conjunto de pares $(s,f)$ primos contra fuerza bruta ($N = 2^{10}, 2^{12}, 2^{14}$ y $N = 99982 = 2\cdot 49991$) | 480 familias | 480 | 0 |
| B: raíces locales §2 — $\nu_p$ por fuerza bruta mód $p$ ($p \le 47$): $\nu_2 = 1$, $\nu_p = 1$ si $p \in \{r,c,e\}$, $\nu_p = 2$ en otro caso | 225 pares (familia, $p$) | 225 | 0 |
| C (errata E1 del doc 231): intervalo estricto ($b>a$, $d>c$) = intervalo de §2 menos exactamente los puntos diagonales; ≤ 1 punto por diagonal y familia; contra fuerza bruta | 5.038 familias | 5.038 | 0 (192 familias con exactamente un punto diagonal) |
| D (errata E2 del doc 231): en $\Sigma_1$ finito, $T \le N/(3ac)+1$ y $T \le Y_t^4+1$ siempre, con 4 familias con $T > Y_t^{4-2s}$ (el tope $Y^{4-2s}$ **no** vale en $\Sigma_s$); en $a,c \ge D_tY_t$, 0 violaciones del tope $Y_t^{4-2s}+1$ | 392 familias | 392 | 0 (banda complementaria: 1.292 familias, 0 violaciones) |

Los chequeos C y D sustentan la sección de erratas añadida al doc
231 (auditoría de Dal, 2026-12-22). Los chequeos usan regímenes
finitos donde las fórmulas asintóticas de $D$ e $Y$ son degeneradas
($D_t = \lfloor\sqrt N/4\rfloor$, $Y_t = (N/D_t^2)^{1/4}$): son
verificaciones de identidades algebraicas y de extremos, no evidencia
asintótica — la parte asintótica del doc es §3 [T-imp] + §§4–5 [T].

## 8. Veredicto por etiquetas

- **[T]** La subbanda $\mathcal B_\varepsilon$ está dentro de la
  celda (b) y su parametrización por familias $(r,c,e)$ con
  $s(t) = s_0 + cet$, $f(t) = f_0 - rt$, intervalo ampliado de
  longitud $\le 2N/(rce)$ y $rce \le N^{1-\varepsilon+o(1)}$ (§1);
  las raíces locales $\nu_p \in \{1, 2\}$ y
  $\mathfrak S_2(r,c,e) = 2C_2\prod_{p \in \{r,c,e\}}(1 +
  \frac{1}{p-2}) \le 2C_2(1+o(1))$ uniforme para $N = 2^k$ (§2);
  la suma del resto total $O(N^{1-\varepsilon+o(1)}R^{2+o(1)}L^2)
  = O(N^{1-4\varepsilon/5+o(1)}L^2)$ (§3); las tres sumas armónicas:
  $\sum_r 1/r \le 2\log\ell$, $\sum_c 1/c \le 2\log\ell$,
  $H_e(c) \le 20\frac{\log\ell}{\ell}$ uniforme, y
  $\sum_{c,e} \frac{1}{ce} \le 40\frac{(\log\ell)^2}{\ell}(1+o(1))$
  (§4); el ensamblaje con la constante $C(\varepsilon) =
  20\cdot 2C_2 \cdot (10/\varepsilon)^2 C_s$ (§5); que el argumento
  muere en el borde $r > N^{1/2-\varepsilon}$ por falta de nivel
  (§6.1).
- **[T-imp]** La criba superior de dimensión 2 (Selberg /
  Halberstam–Richert) en la forma usada en §3, con su constante
  absoluta $C_s$; las formas de Mertens de §4 y de la observación
  de §5.
- **[P]** La no vacuidad: población esperada
  $\asymp N(\log\ell)^2/\ell \to \infty$ y fracción $\to 1 -
  2\varepsilon$ de la masa en $\log r$ de la celda (§0, §6.2).
- **[N]** Los cuatro chequeos de §7 (rc = 0): 480, 225, 5.038 y
  392 casos, generados = chequeados, 0 fallos.
- **Resultado neto:** primera subbanda no vacía de la celda (b)
  **descartada con demostración** (no por heurística): su débito es
  $o(N)$ con constante explícita en $\varepsilon$, por una ruta que
  no usa BV ni (I228). El canal (b) completo sigue abierto
  exactamente y solo por su borde $r \in (N^{1/2-\varepsilon}, D]$.
  Goldbach sigue abierta; la gráfica no se mueve (38 %).

*Documento local y privado. No publicado, no subido a GitHub ni a
Supabase, no enviado a ningún chat. El doc 206 y sus shards no fueron
tocados.*

---

## Correcciones (Dal, 2026-12-22)

Añadidas tras la recepción de Dal del mismo día (17:48 EST), sin
reescribir el cuerpo. Dal acepta la aritmética de la subbanda y la
criba ($rce \le N^{1-\varepsilon+o(1)}$, raíces locales, sumas
armónicas, $(\log\ell)^3/\ell \to 0$); exige dos precisiones:

**Corrección 1 — terminología de constantes.** Mientras $C_s$ (la
constante de la criba superior de dimensión 2 importada en §3) no
esté fijada numéricamente, $C(\varepsilon) = 20 \cdot 2C_2 \cdot
(10/\varepsilon)^2 \cdot C_s$ **no** debe llamarse «constante
numérica explícita», ni en el veredicto ni en §5. Lo que es [T] es
la **existencia** de la cota con esa forma (dado el [T-imp] de §3,
que garantiza la existencia de *alguna* constante absoluta $C_s$);
la dependencia en $\varepsilon$ sí es explícita y numérica
($20 \cdot 2C_2 \cdot (10/\varepsilon)^2$, con $2C_2 =
1.3203236\ldots$), pero el factor $C_s$ queda **pendiente**.
Lista explícita de constantes pendientes de fijar en este doc:

- **$C_s$**: valor numérico de la constante absoluta de la criba
  superior de dimensión 2 en la normalización de §3 (denominador
  $(\log R)^2$, $R$ = nivel limitado por la longitud del intervalo).
  Estado tras el doc 233 §5: la literatura fija el valor $8$ de
  Selberg en *su* normalización (denominador $(\log x)^2$, $x$ =
  tamaño de los valores; fuente: Lichtman, ANT 19 (2025), Tabla 1;
  Wu, Acta Arith. 114 (2004), p. 2); en la normalización de §3 el
  valor asintótico de $C_s$ es $2$ [T-imp, por el valor medio de
  $h$]; un valor numérico válido a nivel finito en esta
  normalización **no** está fijado por las fuentes citadas y queda
  pendiente — no se inventa.
- **$C'(\varepsilon)$** de la observación de §5: comparte el mismo
  $C_s$; pendiente por la misma razón.
- Los factores $(1 + o(1))$ de §§3–5: sus tasas son absolutas
  (Mertens; $\mathfrak S_2 \le 2C_2(1 + 1/(z-2))^3$; $rce/N \to 0$),
  pero no se fija constante numérica para la tasa; pendiente en ese
  sentido débil.
- **No** quedan pendientes: las constantes armónicas $2$, $20$,
  $40$ de §4 (explícitas [T]); el resto $R^{2+o(1)}$ de §3, cuyo
  $o(1)$ viene de $\sum_{d \le x} 2^{\omega(d)} \le x(1 + \log x)$
  [T elemental, constante $1$ en esa forma]; el exponente
  $1 - 4\varepsilon/5$.

**Corrección 2 — la escala de $T$ en el borde.** La frase de §6.1
«la longitud de familia cae a $T = N^{o(1)}$» es **falsa** como
afirmación sobre todo el borde $r > N^{1/2-\varepsilon}$ con
$\varepsilon$ fijo. Lo correcto [T]: de $T(r,c,e) \ge N/(rce)$ y
$ce \le \frac{2N}{3D}$ se sigue $T(r,c,e) \ge \frac{3D}{2r}$; en la
franja interior $r = N^{1/2-\varepsilon/2}$,
$$T \;\ge\; \tfrac32\, N^{\varepsilon/2} Y^{-2} \;=\;
N^{\varepsilon/2 - o(1)},$$
una **potencia genuina** de $N$, no $N^{o(1)}$. La caída a
$T = N^{o(1)}$ ocurre solo en la subfranja $r \ge D \cdot N^{-o(1)}$
($r$ a distancia $N^{o(1)}$ de $D$). La prueba de §§3–5 muere en el
borde por **dos** razones distintas, que §6.1 confundía: (a) en las
familias con $rce = N^{1-o(1)}$ la longitud $T$ es demasiado corta
para el nivel; (b) en todo el borde el conteo de familias es
$N^{1-o(1)}$ (se pierde la tapa $r \le N^{1/2-\varepsilon}$), así
que el resto sumado con cualquier nivel fijo $R = N^\delta$ es
$\gg N$. El doc 233 refina (b) contando por $rce$ y rescata del
borde exactamente las familias con $rce \le N^{1-\ell^{-1/8}}$
(doc 233 §6). Chequeo [N] de la identidad de escala
$\frac{3D}{2r}\big|_{r = N^{1/2-\varepsilon/2}} =
\frac32 N^{\varepsilon/2}Y^{-2}$: doc 233 §8, chequeo D
(9 = 9, 0 fallos).
