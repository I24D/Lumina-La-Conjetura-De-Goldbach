# Doc 235 — La esquina $\mathcal K$ por familias $(r,c)$ con $h = ef$: auditoría de la idea de Dal, y cierre del débito negativo completo de la celda (b) para $N = 2^k$

2026-12-23 · Muse. Idea y encargo de Dal (2026-12-23 15:49 EST),
tras su recepción del doc 234: **no** fijar $r,c,e$; fijar solo
$r,c$ y agrupar $h = ef$, cribando las dos formas por **aspereza**
$R = N^{1/10}$ en vez de por primalidad. Este doc audita la
construcción paso a paso (pasos 1–7 de Dal), prueba los puntos
(b) y (c) pedidos, y decide (d): si 234 + 235 cierran el débito
negativo completo de la celda (b). **Prohibido usar BV para el
perfil; prohibidos contramodelos/LP y barridos con $z$ fijo; sin
promedios sobre $N$. Privado; no publicado, no subido, no
enviado. El doc 206 no se toca. La gráfica no se mueve (38 %).**
Etiquetas: [T] teorema / verificación exacta · [T-imp] teorema
estándar importado, citado con sus hipótesis · [P] plausible
declarado · [N] chequeo numérico de identidades exactas.

**Veredicto en una línea.** **La idea de Dal es correcta y
cierra la esquina** [T sobre T-imp]: reagrupando por familias
$(r,c)$ con $h = ef$ y cribando por aspereza,
$$E^{***}(N) \;\le\; 1200\,C_2 \cdot N\,
\frac{(\log\ell)^4}{\ell}\,\big(1 + o(1)\big) \;+\;
N^{19/20}\,L^7\big(1 + o(1)\big) \;=\; o(N),$$
luego con el doc 234, $|S_{(b)}(N)| = o(N)$ para $N = 2^k$ con
los pesos originales $\log r \cdot \log f$: **el débito negativo
completo de la celda (b) queda cerrado para $N = 2^k$** (no la
conjetura: las celdas (a), (c), (d) del canal (2,3), la masa
$A_{\mathrm{mix}}$ y $\Delta_{\mathrm{sym}}$ quedan intactos).
**La única precisión obligada** (§5): la forma importada de
criba de los docs 232/233 (pares primos, con hipótesis
$R^2 \le T^{1/4}$) **no** cubre este paso — esa condición se
rompe en la esquina —; lo que se importa aquí es la forma
$\Lambda^2$ de **aspereza** del mismo teorema de Selberg, que no
lleva esa hipótesis: sus condiciones operativas son los dos
márgenes por familia, verificados con holgura $N^{1/20-o(1)}$.

---

## 0. Setup: la reagrupación y el mayorante

Parámetros del proyecto (docs 228/232/233/234): $L = \log N$,
$\ell = \log\log N$, $z = e^{L/\ell^2}$,
$Y = \exp(L\log\ell/\ell)$, $D = \lfloor\sqrt N/Y^2\rfloor$,
$N = 2^k$, $\delta_{\min} := \frac{(\log\ell)^3}{\ell}$. Celda
(b): $n = rs$, $N - n = cef$, $z < r \le D$, $s > D$ primo,
$z < c < e \le D < f$ primo, $D < ce \le \frac{2N}{3D}$, peso
exacto $-\log r \cdot \log f$ (doc 228 §1, [T]). La esquina del
doc 234 es $\mathcal K = \{rce > N^{1-\delta_{\min}}\}$ y
$E^{***}(N)$ es su débito exacto (doc 234 §7, identidad [T]).

**La reagrupación [T].** Súmense las configuraciones de
$\mathcal K$ por su pareja $(r, c)$ (en vez de por la terna
$(r,c,e)$). Para $(r,c)$ fijos, escribiendo $h := ef$, la
ecuación de la celda es
$$rs + ch = N, \qquad h = ef,$$
y el débito de la familia es
$\log r \cdot \sum_{\text{config.}} \log f$. El mayorante del
doc es, para cada familia,
$$\sum_{\text{config. de } \mathcal K \text{ en } (r,c)}
\log f \;\le\; L \cdot \#\big\{t \in I(r,c) :\ s(t),\ h(t)
\text{ ambos } R\text{-ásperos}\big\}, \qquad R := N^{1/10},$$
donde $I(r,c)$ es el intervalo ampliado de §3 y $\log f \le L$
es el peso máximo (§8). La desigualdad usa: (i) cada
configuración real tiene $s$ primo $> D \ge R$ y $h = ef$
$\sqrt D$-áspero (§3), luego ambos $R$-ásperos; (ii) la
inyección configuración $\mapsto t$ y la unicidad de
$h = ef$ (§7, punto (c) de Dal). Las familias se suman sobre el
superconjunto de rangos del paso 1 (§1): todo $(r,c)$ con
$(3/2)D N^{-\delta_{\min}} < r \le D$ y $z < c <
\sqrt{2N/(3D)}$, $r \ne c$ (las parejas con $r = c$ no contienen
ninguna configuración real, §2, y se omiten).

## 1. Auditoría del paso 1: los rangos de la esquina [T]

Sea $(r,c,e)$ de una configuración de $\mathcal K$:
$rce > N^{1-\delta_{\min}}$, $ce \le \frac{2N}{3D}$ (condición
de la celda: $ce = q/f < \frac{2N/3}{D}$ pues $f > D$ y
$q < 2N/3$), $r \le D$ (celda).

- **Cota inferior de $r$:** $r > \frac{N^{1-\delta_{\min}}}{ce}
  \ge N^{1-\delta_{\min}} \cdot \frac{3D}{2N} =
  \frac32 D\, N^{-\delta_{\min}}$ ✓ exactamente como afirma
  Dal.
- **$e > \sqrt D$:** $c < e$ y $ce > D$ dan $e^2 > ce > D$
  ✓.
- **Cota de $c$:** $c^2 < ce \le \frac{2N}{3D}$ da
  $c < \sqrt{\frac{2N}{3D}} = N^{1/4} Y \sqrt{2/3}\,(1 + o(1))
  = N^{1/4 + o(1)}$ ✓ (con $D = \sqrt N/Y^2$; el suelo de $D$
  se absorbe como en R2 del doc 233).
- **Longitud mínima del intervalo de la familia $(r,c)$:**
  $rc \le D \cdot \sqrt{\frac{2N}{3D}} = \sqrt{\frac{2ND}{3}} =
  \sqrt{\frac23}\, \frac{N^{3/4}}{Y}(1 + o(1)) \le N^{3/4}$,
  luego $\frac{N}{rc} \ge \sqrt{\frac32}\, Y\, N^{1/4}
  = N^{1/4 + o(1)}$:
  el intervalo de §3 tiene longitud $\ge N^{1/4+o(1)} - 2$ en
  **toda** la esquina. Este es el punto que la fijación de
  $(r,c,e)$ no tenía (allí $T$ bajaba a $3/2$): la ganancia de
  la idea es real y es esta.

Chequeo [N]: §11, E (178 triples juguete, todas las
implicaciones verificadas, 0 fallos).

## 2. Auditoría del paso 2: $\gcd(r,c) = 1$ [T]

$N = 2^k$: en toda solución real los cinco primos son impares
($rs + cef = N$ par con $\gcd(n, q) = 1$ fuerza $n$ impar; doc
228 §0). Si $r = c$, entonces $r \mid rs + cef = N = 2^k$,
imposible para $r$ impar. Luego $r \ne c$, y siendo ambos
primos, $\gcd(r,c) = 1$ ✓. Consecuencias usadas abajo:
$r \nmid N$, $c \nmid N$, y los inversos $r^{-1} \bmod c$,
$c^{-1} \bmod r$ existen.

## 3. Auditoría del paso 3: parametrización con módulo $c$, intervalo y aspereza [T]

**Parametrización.** Fijos $r \ne c$ como en §2, la congruencia
$rs \equiv N \pmod c$ tiene solución única mód $c$:
$$s_0 := \big(N r^{-1} \bmod c\big) \in \{1, \dots, c-1\},
\qquad h_0 := \frac{N - r s_0}{c} \in \mathbb Z.$$
$s_0 \ne 0$ porque $c \nmid N$; $h_0 \ge 1$ porque
$rs_0 \le r(c-1) < rc \le N^{3/4 + o(1)} < N$ (§1). Toda
solución entera positiva de $rs + ch = N$ con estos $(r,c)$ es
$$\boxed{\;s(t) = s_0 + ct, \qquad h(t) = h_0 - rt, \qquad
t \in \mathbb Z\;} \qquad [T],$$
y la **identidad de conmutación**
$r\,s(t) + c\,h(t) = rs_0 + ch_0 = N$ vale idénticamente en
$t$ ✓ (es la identidad pedida por Dal; prueba numérica [N]:
§11, A — 906 familias, 30.416 instancias, igualdad con la
fuerza bruta de soluciones enteras, 0 fallos). El intervalo
ampliado es $t \in [0, \lfloor (h_0-1)/r \rfloor]$, de longitud
$$\frac{N}{rc} - 2 \;\le\; \#I(r,c) \;\le\; \frac{N}{rc} + 1
\qquad [T],$$
la misma horquilla del doc 234 (chequeo E1 allí) con $ce$
sustituido por $c$: de $h_0/r = \frac{N}{rc} - \frac{s_0}{c}
\in \big[\frac{N}{rc} - \frac{c-1}{c}, \frac{N}{rc} -
\frac1c\big]$ y el suelo. En particular
$\#I(r,c) \le \frac{N}{rc} + 1 \le \frac{2N}{rc}$ en la esquina
(§1: $\frac{N}{rc} \ge N^{1/4+o(1)}$).

**Aspereza.** En una configuración real: $s$ es primo $> D$,
luego $R$-áspero ($R = N^{1/10} < D$). Y $h = ef$ con
$e > \sqrt D$ (§1) y $f > D$: todo factor primo de $h$ excede
$\sqrt D = N^{1/4}/Y$, y
$\log \sqrt D = \frac L4 - \log Y = L\big(\frac14 -
\frac{\log\ell}{\ell}\big) > \frac{L}{10}$ en cuanto
$\frac{\log\ell}{\ell} < \frac{3}{20}$ (cierto para
$\ell \ge 10$): $h$ es $\sqrt D$-áspero, luego $R$-áspero ✓.
**No hace falta la paridad de $h$** (i.e., distinguir si $h$
tiene 2 factores primos o cuántos): el mayorante solo usa la
aspereza, y la vuelta a las configuraciones reales es la
inyección de §7. Exactamente como afirma Dal.

## 4. Auditoría del paso 4: raíces locales de las dos formas [T]

Sean $g_1(t) = s_0 + ct$, $g_2(t) = h_0 - rt$ y
$\nu_p = \#\{t \bmod p : p \mid g_1(t) g_2(t)\}$. El resultante
es $r g_1 + c g_2 = N$ idénticamente (la conmutación de §3):
una raíz común mód $p$ fuerza $p \mid N = 2^k$.

- **$p$ impar, $p \nmid rc$:** pendientes $c, -r$ invertibles
  mód $p$; una raíz por forma; distintas, pues una común
  daría $p \mid N$: $\nu_p = 2$ ✓ («dos distintas porque el
  determinante es $\pm N$»: el resultante es exactamente $-N$).
- **$p = r$:** $g_2 \equiv h_0 \not\equiv 0 \pmod r$, pues
  $c h_0 \equiv N \not\equiv 0 \pmod r$ y $\gcd(c, r) = 1$;
  $g_1$ tiene una raíz (pendiente $c$ invertible): $\nu_r = 1$
  ✓. Simétrico: $\nu_c = 1$ (allí $g_1 \equiv s_0 \not\equiv 0
  \pmod c$ y la raíz la da $g_2$) ✓.
- **$p = 2$:** $r, c$ impares; $rs_0 + ch_0 = N$ par fuerza
  $s_0 \equiv h_0 \pmod 2$; ambas pendientes son impares, con
  raíces $t \equiv s_0$ y $t \equiv h_0 \pmod 2$: **coinciden**:
  $\nu_2 = 1$ ✓.

Luego $\nu_p \le 2 < p$ para todo $p$, y la serie singular de
la familia $(r,c)$ es la del doc 232 §2 con $\{r, c\}$ en vez
de $\{r, c, e\}$:
$$\mathfrak S_2^{(235)}(r,c) \;=\; 2C_2
\prod_{p \in \{r,c\}} \Big(1 + \frac{1}{p-2}\Big) \;\le\;
2C_2\Big(1 + \frac{1}{z-2}\Big)^2 \;=\; 2C_2\big(1 + o(1)\big)
\qquad [T],$$
uniforme en la esquina. Chequeo [N]: §11, B (2.730 pares
(familia, $p$) por fuerza bruta mód $p$, 0 fallos).

## 5. Auditoría del paso 5: el nivel — dónde se rompe la forma importada de 232/233 y qué import la sustituye

Es el punto delicado del encargo (tarea (a) de Dal), y la
respuesta tiene dos mitades exactas.

**5.1. La condición $R^2 \le T^{1/2}$-tipo NO se sostiene
[T].** La forma importada en el doc 232 §3 lleva la hipótesis
$R^2 \le T^{1/2}$ (y la del doc 233 §2, $R^2 \le T^{1/4}$),
con $T$ la longitud del intervalo. Aquí $R^2 = N^{1/5}$ y, por
§1, los intervalos más cortos de la esquina tienen
$T \asymp N^{1/4 + o(1)}$ (cuando $rc \to N^{3/4 - o(1)}$):
$$T^{1/2} \asymp N^{1/8 + o(1)} < N^{1/5} = R^2, \qquad
T^{1/4} \asymp N^{1/16 + o(1)} < N^{1/5} = R^2.$$
En términos de $rc$: $R^2 \le T^{1/2} \iff rc \le N^{3/5}$ y
$R^2 \le T^{1/4} \iff rc \le N^{1/5}$; la esquina llega a
$rc \le N^{3/4 - o(1)}$. **La forma de pares primos de los
docs 232/233 no cubre el paso 5 literalmente**, y se rompe
exactamente en las familias con $rc > N^{3/5}$ (versión
$T^{1/2}$), que son la mayor parte de la esquina en escala
logarítmica. Esto queda registrado como la restricción (e).1
de §10: no se disimula.

**5.2. El import correcto es la forma $\Lambda^2$ de aspereza
[T-imp], y no lleva esa hipótesis.** La construcción de Dal
nunca pide primalidad de $s(t)$ ni de $h(t)$: pide que ambos
sean $R$-ásperos. La cota superior de Selberg $\Lambda^2$ para
$$\#\big\{t \in I : \big(g_1(t) g_2(t),\, P_R\big) = 1\big\},
\qquad P_R := \prod_{p \le R} p,$$
(Halberstam–Richert, *Sieve Methods*, cap. 3, Thm 3.12;
Friedlander–Iwaniec, *Opera de Cribro*, §3) es una desigualdad
**algebraica en los pesos** $\lambda_d$ con soporte $d \le R$:
vale para **todo** $R$, con término principal $T/G(R)$ y resto
$$\sum_{d \le R^2} \tau_3(d)\,\nu(d) \;\le\;
\sum_{d \le R^2} \tau_6(d) \;\le\; R^2 \big(\log R^2\big)^5
\big(1 + o(1)\big) \qquad [T\text{ puntual} + T\text{-imp}],$$
(el peso reparado de R1 del doc 233: $\tau_3(d)\nu(d) \le
\tau_6(d)$ puntual para $d$ cuadrado libre, con
$\nu_p \in \{1, 2\}$ los de §4). Sus únicas hipótesis son
$\nu_p \le 2$ y $\nu_p < p$ — las de §4 ✓. **No hay condición
$R^2$ contra $T$ en su validez**; la condición de 232/233 era
un empaquetado de la forma de pares primos, no de esta.

**5.3. Lo que sustituye a la condición de nivel: dos márgenes
[T].** Para que la cota sea útil familia a familia basta:
(i) *resto $\ll$ longitud:* con $R^2 = N^{1/5}$ y
$T \ge \sqrt{3/2}\, Y N^{1/4}$ (§1),
$$\frac{R^2 (\log R^2)^5}{T} \;\le\;
\frac{N^{1/5} (L/5)^5}{\sqrt{3/2}\, Y\, N^{1/4}}\big(1 + o(1)\big)
\;=\; N^{-1/20 + o(1)} L^5 \;\longrightarrow\; 0,$$
margen $N^{1/20 - o(1)}$ salvo potencias de $L$; (ii) *resto
$\ll$ término principal:* el mismo cociente multiplicado por
$(\log R)^2 / \mathfrak S_2 \asymp \frac{L^2}{100 \cdot 2C_2}$:
$N^{-1/20 + o(1)} L^7 \to 0$ ✓. La condición que **sí** se
cumple es $R^2 = N^{1/5} \ll T$ en toda la esquina
($R^2 \le T^{4/5 - o(1)}$ incluso en el intervalo más corto).
Observación [T]: todo $R = N^\alpha$ con $0 < \alpha < 1/8$
cumple ambos márgenes ($2\alpha < 1/4$) y el resto sumado de
§8 ($2\alpha < 1/4$ es también la condición
$\frac34 + 2\alpha < 1$): $\alpha = 1/10$ está en el interior
de la ventana, no en su borde — la elección de Dal no es
crítica.

**Conclusión del paso 5.** Con la uniformidad de $G$ de §6, por
familia:
$$\#\{t \in I(r,c) : s(t), h(t)\ R\text{-ásperos}\} \;\le\;
C_s\, \mathfrak S_2^{(235)}(r,c)\,
\frac{T(r,c)}{(\log R)^2} \;+\;
\sum_{d \le R^2} \tau_3(d)\nu(d) \qquad [T\ \text{sobre
T-imp}],$$
con $C_s = 3$ (§6), $(\log R)^2 = \frac{L^2}{100}$,
$T(r,c) \le \frac{N}{rc} + 1$. Es la forma de Dal,
$O\big(\frac{N}{rc \log^2 R} + R^2 (\log R)^5\big)$, con la
constante y el resto reparado explicitados. **Veredicto del
paso: correcto en sustancia, con el import sustituido y
declarado.**

## 6. Punto (b) de Dal: excluir $r$ y $c$ en $G_0$ no pierde uniformidad [T sobre T-imp]

Sea $G_{(r,c)}(R) = \sum_{d \le R} h(d)$ la suma de Selberg de
la familia, con $h$ multiplicativa, $h(2) = 1$,
$h(p) = \frac{\nu_p}{p - \nu_p}$: $h(p) = \frac{2}{p-2}$ para
$p$ impar fuera de $\{r, c\}$, y $h(p) = \frac{1}{p-1}$ para
$p \in \{r, c\}$ (donde $\nu_p = 1$). Sea $G_0$ la de la
reparación R3 del doc 233 ($\nu_2 = 1$, $\nu_p = 2$ impar):
$G_0(R) \sim \frac{(\log R)^2}{4C_2}$ [T-imp].

- **Comparación término a término [T]:** los $d$ con
  $\gcd(d, rc) = 1$ tienen en $G_{(r,c)}$ exactamente el
  sumando de $G_0$ (mismos $h(p)$ en todo $p \mid d$), y los
  demás sumandos son $\ge 0$: $G_{(r,c)}(R) \ge
  G_0^{\mathrm{excl}\{r,c\}}(R)$.
- **Coste de la exclusión [T]:** como en R3, cada $d$
  divisible por $p$ aporta $h_0(p) \sum_{d' \le R/p,\, p \nmid
  d'} h_0(d') \le h_0(p) G_0(R)$, luego
  $$G_0 - G_0^{\mathrm{excl}\{r,c\}} \;\le\;
  \sum_{p \in \{r,c\}} \frac{2}{p-2}\, G_0(R) \;\le\;
  \frac{4}{z-2}\, G_0(R),$$
  con **4** en vez del 6 de R3 (dos primos excluidos en vez de
  tres) y $r, c > z$ en toda la esquina.
- **Principal uniforme [T sobre T-imp]:**
  $G_{(r,c)} \ge G_0\big(1 - \frac{4}{z-2}\big)$, y con
  $\mathfrak S_2^{(235)} \ge 2C_2$:
  $$\frac{T}{G_{(r,c)}} \;\le\;
  \frac{4C_2}{2C_2} \cdot
  \frac{\mathfrak S_2^{(235)}\, T}{(\log R)^2}\big(1 + o(1)\big)
  \;=\; 2\,\frac{\mathfrak S_2^{(235)}\, T}{(\log R)^2}
  \big(1 + o(1)\big) \;\le\;
  3\,\frac{\mathfrak S_2^{(235)}\, T}{(\log R)^2}
  \quad (R \text{ grande}),$$
  uniformemente en $(r, c)$: **$C_s = 3$ vale también aquí**,
  asintótica y uniformemente. Lo pendiente es el mismo de R3:
  un umbral finito explícito $R_0$ — registrado en §10, no
  inventado.

Chequeo [N]: §11, F — a $R = 10^6$: costes medidos
$0{,}50848 \le 1{,}06667$ ($\{5,7\}$, cota ancha pero cierta),
$0{,}02028 \le 0{,}04000$ ($\{101,103\}$),
$0{,}00130 \le 0{,}00396$ ($\{1009,1013\}$);
$G_{\mathrm{fam}} \ge G_0^{\mathrm{excl}}$ en las tres; y
$(\log R)^2 / \big(G_{\mathrm{fam}} \mathfrak S_2^{(235)}\big)
= 1{,}2930 / 1{,}3739 / 1{,}3853 \le 3$. Además
$\rho_0(10^6) = G_0 \cdot 4C_2 / (\log R)^2 = 1{,}4418$,
idéntico al del doc 234 (C1): consistencia entre docs ✓.

## 7. Punto (c) de Dal: $h = ef$ se amplía por aspereza sin multiplicidad [T]

**Unicidad.** Sea $h$ representable: $h = ef$ con $e, f$
primos y $e \le D < f$. La factorización prima de $h$ es
exactamente $\{e, f\}$ (dos primos, distintos porque
$e \le D < f$): por factorización única, la pareja
$\{e, f\}$ está determinada por $h$, y la condición de rangos
fija cuál se llama $e$. El caso $e = f$ ($h = p^2$) es
imposible en los rangos. **Cada $h$ representable tiene
exactamente una representación** ✓, como afirma Dal.

**La ampliación no duplica.** El mayorante de §0 cuenta, por
familia $(r,c)$, valores de $t$ con una propiedad de
$(s(t), h(t))$: cada $t$ se cuenta **a lo sumo una vez**. La
aplicación configuración $\mapsto t$ es inyectiva: $t \mapsto
(s(t), h(t))$ es inyectiva porque $s(t) = s_0 + ct$ es
estrictamente creciente, y la configuración se recupera de
$(s, h)$ ($s$ es $s$; $h$ determina $(e, f)$ por la unicidad
anterior). Los $t$ extra que el mayorante cuenta — $s(t)$
áspero no primo, $h(t)$ áspero no de la forma $ef$ con los
rangos exactos, $h(t)$ con factores en $(R, \sqrt D]$, etc. —
solo **añaden** enteros no negativos a una cota superior de un
conteo de términos no negativos: nunca restan y nunca
duplican una configuración real. Entre familias tampoco hay
duplicación: $(r, c)$ es parte de la configuración. ∎

Chequeos [N]: §11, C — 70.660 enteros $h \le 10^6$
representables como $e f$ con $\sqrt{D_t} < e \le D_t < f$
($D_t = 250$ de juguete): **todos** con exactamente una
representación, ninguno un cuadrado de primo; §11, G — 444
configuraciones juguete de la celda (b) ($N = 2^{14}, 2^{16},
2^{18}$, $D_t = \lfloor\sqrt N/4\rfloor$): en cada una
$e > \sqrt{D_t}$ y $e > N^{1/10}$, y las claves $(N, r, c, t)$
son todas distintas.

## 8. Auditoría de los pasos 6 y 7: resto y principal sumados [T sobre T-imp]

**Paso 6 (resto).** Número de parejas:
$\#\{(r,c)\} \le \pi(D)\,\pi\big(\sqrt{2N/(3D)}\big) \le
D \cdot \sqrt{\frac{2N}{3D}} =
\sqrt{\frac23}\, \frac{N^{3/4}}{Y}(1 + o(1)) \le N^{3/4 + o(1)}$ ✓.
Ponderando el resto de §5 por $\log r \cdot \log f \le L^2$:
$$\text{resto total} \;\le\; N^{3/4 + o(1)} \cdot L^2 \cdot
N^{1/5} \Big(\frac{L}{5}\Big)^5 \big(1 + o(1)\big) \;=\;
N^{19/20}\, L^7\, \big(1 + o(1)\big) \;=\;
N^{19/20 + o(1)} \;=\; o(N) \qquad [T],$$
la forma de Dal ($L^7 = N^{o(1)}$ absorbido en su
$O(N^{19/20 + o(1)})$; lo registro con el $L^7$ desplegado).
El término «$+1$» de $T(r,c) \le \frac{N}{rc} + 1$ aporta
$\le \#\text{parejas} \cdot C_s \mathfrak S_2
(\log R)^{-2} L^2 = N^{3/4 + o(1)} \cdot O(1) = o(N)$ ✓,
absorbido.

**Paso 7 (principal).** Las dos sumas armónicas, sobre los
rangos exactos de §1:
$$\sum_{z < c < \sqrt{2N/(3D)}} \frac1c \;=\;
\log\log\sqrt{\tfrac{2N}{3D}} - \log\log z + o(1) \;=\;
2\log\ell - \log 4 + o(1) \;\le\; 2\log\ell\,\big(1 + o(1)\big)
\qquad [T\text{-imp, Mertens}],$$
$$\sum_{\frac32 D N^{-\delta_{\min}} <\, r\, \le D}
\frac{\log r}{r} \;=\; \delta_{\min} L - \log\tfrac32 + O(1)
\;\le\; \delta_{\min} L + C_M' \qquad [T\text{-imp, Mertens}],$$
con $C_M' \le 2{,}67$ absoluta (medida en el doc 234, §8 D).
*Precisión sobre la forma de Dal:* su
«$\sum_r \frac1r \ll \delta_{\min} + \frac1L$» tiene el
contenido exacto $\sum_r \frac1r = \log \frac{\log D}{\log D -
\delta_{\min} L + \log(3/2)} + o(1) = 2\delta_{\min}\big(1 +
o(1)\big)$ (porque $\log D = \frac L2(1 + o(1))$ y
$\delta_{\min} \to 0$); el error afilado no es $\frac1L$ sino
el $O(1)$ de Mertens en $\sum \frac{\log r}{r}$ (resp. $o(1)$
en $\sum \frac1r$). Con $\log r \le \log D \le \frac L2$ ambas
formas dan la misma conclusión; uso la de
$\sum \frac{\log r}{r}$ por ser la que entra en el ensamblaje.
Chequeo [N] de la franja: §11, D (18 subchequeos en
$k = 16, 18, 20$, $\delta_t \in \{0{,}12, 0{,}20\}$: la
identidad de Mertens para $\sum \frac{\log p}{p}$ se cumple
con la cota $\log\frac32 + 2\max|S|$ en todos los casos).

Ensamblando con §5 y $\log f \le \log\frac{2N}{3D} =
\frac L2 + 2\log Y \le L$:
$$\text{principal total} \;=\; \sum_{(r,c)} \log r \cdot L
\cdot C_s\, \mathfrak S_2^{(235)}\,
\frac{N/(rc)}{(\log R)^2}\,\big(1 + o(1)\big)$$
$$=\; \frac{100\, C_s\, \mathfrak S_2^{(235)}\, N}{L}\,
\Big(\sum_r \frac{\log r}{r}\Big)\Big(\sum_c \frac1c\Big)
\big(1 + o(1)\big) \;\le\; 100 \cdot 3 \cdot 2C_2 \cdot N
\cdot \delta_{\min} \cdot 2\log\ell\,\big(1 + o(1)\big)$$
$$=\; \underbrace{1200\, C_2}_{\approx\;792} \cdot N\,
\frac{(\log\ell)^4}{\ell}\,\big(1 + o(1)\big) \;=\;
O\big(N\, \delta_{\min} \log\ell\big) \;=\; o(N)
\qquad [T\ \text{sobre T-imp}],$$
exactamente la escala de Dal,
$O\big(N \frac{(\log\ell)^4}{\ell}\big)$. El peso
$\log r$ entra **exacto** por familia (factor común, no
maximizado); el peso $\log f$ entra por su cota
$\frac L2(1 + o(1))$ — usar $L$ en vez de $\frac L2$ solo
duplica la constante: ninguna pérdida rompe el $o(N)$, cuyo
margen es $\frac{(\log\ell)^4}{\ell} \to 0$.

**Total de la esquina:**
$$\boxed{\;E^{***}(N) \;\le\; 1200\,C_2 \cdot
N\,\frac{(\log\ell)^4}{\ell}\,\big(1 + o(1)\big) \;+\;
N^{19/20} L^7 \big(1 + o(1)\big) \;=\; o(N)\;}
\qquad [T\ \text{sobre T-imp}].$$

## 9. Punto (d): ¿cierran 234 + 235 la celda (b) para $N = 2^k$? — SÍ

**Cobertura [T].** Toda configuración de la celda (b) está en
$\mathcal D'$ o en $\mathcal K$ (partición por el umbral
$rce = N^{1-\delta_{\min}}$, identidad exacta del doc 234 §5,
válida en ambos regímenes de $\ell$). Toda configuración de
$\mathcal K$ tiene su $(r, c)$ en los rangos sumados (§1) y es
contada por el mayorante de su familia (§§3, 7): la esquina
queda cubierta **entera**, sin sub-esquina residual.

**Ensamblaje [T sobre T-imp].**
$$S_{(b)}(N) \;=\; -\,\mathrm{Deb}(\mathcal D') \;-\;
E^{***}(N), \qquad
\big|\mathrm{Deb}(\mathcal D')\big| =
O\!\Big(\frac{N}{\log\ell}\Big)\ \text{[doc 234]}, \qquad
E^{***}(N) = o(N)\ \text{[este doc]},$$
luego
$$\boxed{\;\big|S_{(b)}(N)\big| \;=\; o(N) \qquad
(N = 2^k,\ \text{pesos originales } \log r \cdot \log f)\;}
\qquad [T\ \text{sobre T-imp}].$$
La reserva $\frac{C_2}{3} N$ absorbe el débito de la celda (b)
con holgura $\to \infty$. La salvedad de umbral del doc 234
($\delta_{\min}$ frente a $\ell^{-1/3}$, cruce
$\ell_0 \approx 4{,}183 \cdot 10^4$) **no** afecta a la unión:
la partición en $\delta_{\min}$ es exacta para todo $\ell$ y
la tasa $O(N/\log\ell)$ del doc 234 sobre $\mathcal D'$ vale
en ambos regímenes.

**Bajo qué importados:** la criba superior de Selberg
$\Lambda^2$ en forma de aspereza (§5.2, import nuevo
declarado) con el resto reparado $\tau_3\nu \le \tau_6$ (R1);
Mertens con error absoluto; $C_s = 3$ asintótico y uniforme
(§6, línea R3). **Sin BV, sin (I228), sin (I229).**

**Alcance exacto.** Cerrado: el débito negativo **completo**
de la celda (b) — la celda de menor peso del canal (2,3), la
que los docs 228–234 fueron estrechando — para $N = 2^k$. NO
se deduce: las celdas negativas (a), (c), (d) del canal (2,3)
(doc 228 §1.3), la masa positiva $A_{\mathrm{mix}}$ a su
precisión, ni $\Delta_{\mathrm{sym}} \ge -N\mathfrak S/6$, ni
Goldbach. La gráfica no se mueve (38 %): cerrar una celda del
canal no es cerrar un segmento de la gráfica.

## 10. Punto (e): restricciones y términos residuales — lista exacta

1. **Sustitución de import (la única estructural).** La forma
   de pares primos importada en los docs 232 §3 / 233 §2 no
   cubre el paso 5: su hipótesis $R^2 \le T^{1/2}$ (resp.
   $T^{1/4}$) se rompe para $rc > N^{3/5}$ (resp. $N^{1/5}$),
   y la esquina llega a $rc \le N^{3/4 - o(1)}$ (§5.1). La
   prueba descansa en la forma $\Lambda^2$ de **aspereza** del
   mismo teorema (§5.2), importada aquí por primera vez en la
   campaña, cuyas hipótesis ($\nu_p \le 2 < p$) sí se cumplen
   y cuya utilidad la dan los márgenes de §5.3. Si ese import
   se rechazara, el primer punto no controlado sería
   exactamente este: el mayorante de aspereza a
   $R = N^{1/10}$ sobre intervalos de longitud
   $N^{1/4 + o(1)}$. Ningún otro paso lo usa.
2. **$C_s = 3$ sin umbral finito.** Válido asintótica y
   uniformemente (§6); el $R_0$ explícito a partir del cual
   vale sigue **pendiente**, heredado de R3 del doc 233 — no
   es un término residual nuevo, es el mismo estado.
3. **El $O(1)$ de Mertens en la franja.** Contribuye
   $\frac{100\, C_s \mathfrak S_2 N}{L} \cdot C_M' \cdot
   2\log\ell = O\big(\frac{N \log\ell}{L}\big)$ al principal:
   absorbido, registrado (§8).
4. **El resto lleva $L^7$ desplegado.** La forma de Dal
   $O(N^{19/20 + o(1)})$ y la mía
   $N^{19/20} L^7 (1 + o(1))$ son la misma afirmación; no hay
   término adicional escondido en el $o(1)$ del exponente
   salvo $(1 + \log(\cdot))$-potencias ya contadas en el $L^7$.
5. **Nada más.** No aparece ninguna otra restricción ni
   término residual: la esquina no deja sub-rango sin cubrir
   (§9), la ventana de niveles útiles es
   $0 < \alpha < 1/8$ con $\alpha = 1/10$ interior (§5.3), y
   los pesos originales se conservan (§8).

## 11. Chequeos [N] — cobertura declarada

Script: `g235/check235.py` (rc = 0; salida en
`g235/check235.log`). Pruebas dirigidas de identidades
exactas y conteos mecánicos; generados = chequeados por línea,
sin submuestreo silencioso. Los regímenes juguete usan
$D_t = \lfloor\sqrt N/4\rfloor$ (como en los docs 232–234):
verifican identidades, extremos y mecanismos, no la
asintótica — la parte asintótica es §§1–10 [T]/[T-imp].

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| A (conmutación): para $N = 2^{12}, 2^{14}$ y toda pareja de primos impares distintos $(r,c)$, $rc \le N/2$: $s_0 \in \{1, \dots, c-1\}$, $h_0 \ge 1$ entero, extremos $\#I \in [\frac{N}{rc} - 2, \frac{N}{rc} + 1]$, y el conjunto $\{(s(t), h(t))\}$ **igual** al de la fuerza bruta de soluciones enteras de $rs + ch = N$ | 906 familias | 906 | 0 |
| A′ (conmutación, instancias): $r\,s(t) + c\,h(t) = N$ exacto en cada $t$ de cada familia de A | 30.416 | 30.416 | 0 |
| B (raíces locales): $\nu_p$ por fuerza bruta mód $p$ ($p \le 47$ y $p \in \{r, c\}$): $\nu_2 = 1$, $\nu_r = \nu_c = 1$, $\nu_p = 2$ en otro caso | 2.730 pares (familia, $p$) | 2.730 | 0 |
| C (unicidad $h = ef$): todo $h \le 10^6$ representable con $\sqrt{D_t} < e \le D_t < f$ primos ($D_t = 250$) tiene **exactamente una** representación y ninguno es $p^2$ | 70.660 | 70.660 | 0 |
| D (franja de Mertens): $N_t = 2^{16}, 2^{18}, 2^{20}$, $D_t = \lfloor\sqrt{N_t}/4\rfloor$, $\delta_t \in \{0{,}12, 0{,}20\}$: $\big|\sum_{\text{franja}} \frac{\log p}{p} - \delta_t \log N_t\big| \le \log\frac32 + 2\max_x |S(x)|$; $\big|\sum_{\text{franja}} \frac1p - (\log\log D_t - \log\log a)\big| \le 0{,}35$; cociente $(\sum \frac1p)/\delta_t \le 4$ registrado (3 subchequeos × 6 casos) | 18 | 18 | 0 |
| E (implicaciones de la esquina, paso 1): $N_t = 2^{16}$, $D_t = 64$, $z_t = 5$, $\delta_t = 0{,}12$: todo triple $(r,c,e)$ con $D_t < ce \le \frac{2N_t}{3D_t}$ y $rce > N_t^{1-\delta_t}$ cumple $r > \frac32 D_t N_t^{-\delta_t}$, $e > \sqrt{D_t}$, $c < \sqrt{\frac{2N_t}{3D_t}}$, $\gcd(r,c) = 1$, $r \ne c$ | 178 | 178 | 0 |
| F ((b), exclusión en $G_0$): $R = 10^6$, parejas $\{5,7\}, \{101,103\}, \{1009,1013\}$: coste $\le \sum \frac{2}{p-2}$ ($0{,}50848 \le 1{,}06667$; $0{,}02028 \le 0{,}04000$; $0{,}00130 \le 0{,}00396$), $G_{\mathrm{fam}} \ge G_0^{\mathrm{excl}}$, $(\log R)^2/(G_{\mathrm{fam}} \mathfrak S_2^{(235)}) = 1{,}2930 / 1{,}3739 / 1{,}3853 \le 3$; y $\rho_0(10^6) = 1{,}4418$ | 3 | 3 | 0 |
| G (configuraciones juguete de la celda (b)): $N = 2^{14}, 2^{16}, 2^{18}$, $D_t = \lfloor\sqrt N/4\rfloor$, $z_t = 5$: en cada configuración real de la celda, $e > \sqrt{D_t}$, $e > N^{1/10}$, $h_0 - rt = ef$ en su familia $(r, c)$, y las claves $(N, r, c, t)$ son todas distintas | 444 | 444 | 0 |

Total: **105.355 generados = 105.355 chequeados, 0 fallos.**

## 12. Veredicto por etiquetas y alcance

- **[T]** Los rangos de la esquina y la longitud mínima
  $N^{1/4 + o(1)}$ de las familias $(r,c)$ (§1);
  $\gcd(r,c) = 1$ (§2); la parametrización
  $s(t) = s_0 + ct$, $h(t) = h_0 - rt$ con la identidad de
  conmutación y la horquilla de $\#I(r,c)$ (§3); las raíces
  locales $\nu_2 = \nu_r = \nu_c = 1$, $\nu_p = 2$ en otro
  caso, y $\mathfrak S_2^{(235)} \le 2C_2(1 + o(1))$ uniforme
  (§4); la **rotura exacta** de las hipótesis
  $R^2 \le T^{1/2}$ / $T^{1/4}$ en la esquina (§5.1) y los dos
  márgenes que la sustituyen, con ventana
  $0 < \alpha < 1/8$ (§5.3); la unicidad de $h = ef$ y la
  ausencia de multiplicidad en la ampliación por aspereza
  (§7); el resto total $N^{19/20} L^7 (1 + o(1))$ (§8); la
  cobertura entera de $\mathcal K$ y la partición de la celda
  (§9).
- **[T sobre T-imp]** El coste de exclusión
  $\le \frac{4}{z-2} G_0$ y $C_s = 3$ uniforme para las
  familias $(r,c)$ (§6); el principal total
  $1200\, C_2\, N \frac{(\log\ell)^4}{\ell} (1 + o(1))$ y
  $E^{***}(N) = o(N)$ (§8); el cierre
  $|S_{(b)}(N)| = o(N)$ para $N = 2^k$ (§9).
- **[T-imp]** La cota $\Lambda^2$ de Selberg en forma de
  aspereza (HR cap. 3; FI §3) — **import nuevo en la
  campaña**, declarado en §5.2 — con el resto
  $\tau_3\nu \le \tau_6$ de R1; Mertens con error absoluto
  ($C_M'$, $\sum \frac{\log p}{p}$, $\sum \frac1p$);
  $G_0 \sim \frac{(\log R)^2}{4C_2}$ (línea R3).
- **[N]** Los ocho chequeos de §11: 105.355 = 105.355,
  0 fallos.
- **Veredictos por paso de Dal:** 1 ✓ [T] · 2 ✓ [T] · 3 ✓ [T]
  (parametrización, intervalo y aspereza; la identidad de
  conmutación probada [N] contra fuerza bruta) · 4 ✓ [T]
  (incluido $\nu_2 = 1$ por coincidencia de raíces) · 5 ✓ en
  sustancia con **import sustituido**: la forma
  $O\big(\frac{N}{rc \log^2 R} + R^2(\log R)^5\big)$ es
  correcta, pero la sostiene la forma $\Lambda^2$ de aspereza,
  no la forma de pares primos de 232/233, cuya condición de
  nivel se rompe exactamente en $rc > N^{3/5}$ · 6 ✓ [T]
  (resto $N^{19/20 + o(1)}$, con el $L^7$ desplegado) ·
  7 ✓ [T sobre T-imp] (principal
  $O\big(N \delta_{\min} \log\ell\big) =
  O\big(N\frac{(\log\ell)^4}{\ell}\big)$; la forma afilada de
  la suma de la franja es $\sum_r \frac{\log r}{r} \le
  \delta_{\min} L + C_M'$, y $\sum_r \frac1r =
  2\delta_{\min}(1 + o(1))$).
- **Alcance.** Cerrado: la esquina $\mathcal K$ y con ella el
  **débito negativo completo de la celda (b) para
  $N = 2^k$**, $|S_{(b)}(N)| = o(N)$, sin BV y sin
  (I228)/(I229). Abierto: las celdas (a), (c), (d) del canal
  (2,3); $A_{\mathrm{mix}}$; $\Delta_{\mathrm{sym}}$; el
  umbral finito $R_0$ de $C_s = 3$ (estado heredado de R3).
  **No se demuestra Goldbach**; la gráfica no se mueve
  (38 %).

*Documento local y privado. No publicado, no subido a GitHub
ni a Supabase, no enviado a ningún chat. El doc 206 y sus
shards no fueron tocados.*
