# Doc 236 — La conmutación llega a las celdas (c) y (d) del canal (2,3), y la vía uniforme a $N$ par general

2026-12-23 · Muse. Encargo único de Dal (2026-12-23 17:42 EST),
tras su auditoría del doc 235 (la forma $\Lambda^2$ de aspereza se
deduce de la expansión de Selberg y el resto $\tau_6$; a
$R = N^{1/10}$, $T \ge N^{1/4+o(1)}$, resto$/T = o(1)$; no hace
falta la hipótesis antigua de pares primos). **No** se vuelve a
probar la celda (b). **Prohibido BV para el perfil; prohibidos
contramodelos/LP y barridos con $z$ fijo; sin promedios sobre
$N$. Privado; no publicado, no subido, no enviado. El doc 206
no se toca. La gráfica no se mueve (38 %). No se afirma el
cierre de la celda (a) ni de Goldbach.** Etiquetas: [T] teorema /
verificación exacta · [T-imp] teorema estándar importado, citado
con sus hipótesis · [P] plausible declarado · [N] chequeo
numérico de identidades exactas.

**Veredicto en una línea.** **Parte I: las celdas (c) y (d)
cierran** [T sobre T-imp] con la conmutación del doc 235 a
$R = N^{1/16}$: principal $O\big(N\frac{(\log\ell)^2}{\ell}\big)$
y resto $O(N^{23/24}L^7)$ en (c), $O(N^{7/8+o(1)}L^7)$ en (d),
ambos $o(N)$, para $N = 2^k$ y con los pesos originales. En el
canal (2,3) queda **únicamente la celda (a)** como negativa no
cerrada (§8, identificada con exactitud; su cierre **no** se
afirma). **Parte II: la vía uniforme a $N$ par general vale**
[T sobre T-imp]: tras descartar el sector alineado (doc 227),
las raíces son $\nu_p = 1$ en los primos malos
$\{p \mid N\} \cup \{r, c\}$ y $\nu_p = 2$ en el resto, la
expansión $g_0 = g * h$ y la cota
$G_0(R) \le G(R)\prod_{\text{malos}}(1 + h(p)) \le
\text{const}\cdot\mathfrak S(N)\,G(R)$ se verifican línea a
línea, y el principal uniforme es
$O\big(\mathfrak S(N)\,T/\log^2 R\big)$: los docs 234–235 (y la
Parte I de este) se extienden a todo $N$ par con débito
$o(N\mathfrak S(N))$ cambiando solo las líneas listadas en §12.

---

## 0. Setup

Parámetros del proyecto (docs 228/232–235): $L = \log N$,
$\ell = \log\log N$, $z = e^{L/\ell^2}$,
$Y = \exp(L\log\ell/\ell)$, $D = \lfloor\sqrt N/Y^2\rfloor$,
$D^2 = N^{1-o(1)}$, $J = (N/3, 2N/3)$, $q := N - n$, lados
coprimos. Canal (2,3): $\Omega(n) = 2$, $\Omega(q) = 3$. Las
cuatro celdas negativas (doc 228 §1.3, [T]):

| Celda | $T(n)$ | $T(q)$ | Producto |
|---|---|---|---|
| (a) | $-\log r$ ($r \le D < s$) | (3a) | $-\log r \cdot \log(\text{pareja})$ |
| (b) | $-\log r$ ($r \le D < s$) | (3c): $+\log p_3$ | $-\log r \cdot \log p_3$ |
| (c) | $-\log n$ ($D < r$) | (3a) | $-\log n \cdot \log(\text{pareja})$ |
| (d) | $-\log n$ ($D < r$) | (3c): $+\log p_3$ | $-\log n \cdot \log p_3$ |

Estado previo: (b) cerrada con débito $o(N)$ para $N = 2^k$
(docs 234+235). Este doc: Parte I cierra (c) y (d) para
$N = 2^k$; Parte II extiende (b), (c), (d) a $N$ par general
con débito $o(N\mathfrak S(N))$.

---

# PARTE I — Las celdas (c) y (d) para $N = 2^k$

## 1. Rangos y pesos exactos de (c) y (d) [T]

En ambas celdas $n = rs$ con $D < r < s$ primos, luego
$T(n) = -\log n$ (doc 228 §1.1) y $r^2 < rs < \frac{2N}{3}$ da
$$D \;<\; r \;\le\; \sqrt{\tfrac{2N}{3}} \qquad [T],$$
exactamente el dato de Dal.

**Celda (c):** $q = cef$, $z < c < e < f \le D$ (celda (3a),
$k = 0$). Entonces $c^3 < cef < \frac{2N}{3}$ da
$c \le \big(\frac{2N}{3}\big)^{1/3}$ ✓, y $ce = q/f >
\frac{N/3}{D} = \frac{N}{3D}$ con $e > c$ da
$$e \;>\; \sqrt{\frac{N}{3D}} \;=\; \frac{N^{1/4} Y}{\sqrt 3}
\;=\; N^{1/4 + o(1)} \qquad [T],$$
exactamente el dato de Dal. El peso exacto es
$T(n)T(q) = -\log n \cdot T_{(3a)}(q)$ con
$T_{(3a)}(q) = \sum_{\text{parejas } p_ip_j > D} \log p_k \in
\{\log p_k,\ \log(p_ip_j),\ \log q\}$ (doc 228 §1.2: a lo sumo
una pareja es $\le D$; si exactamente una lo es,
$T_{(3a)}(q) = \log(\text{esa pareja})$; si ninguna,
$T_{(3a)}(q) = \log q$; y en $J$ siempre hay alguna pareja
$> D$, luego $T_{(3a)}(q) > 0$). En particular
$|T(n)T(q)| \le \log n \cdot \log q \le L^2$, con los factores
exactos registrados: $\log n$ no es una cota abstracta, es el
peso.

**Celda (d):** $q = cef$, $z < c < e \le D < f$, $ce > D$
(celda (3c) con $m = ce > D$, $p_3 = f$). Entonces $e^2 > ce >
D$ da $e > \sqrt D$ ✓, y $c^2 < ce < \frac{q}{D} <
\frac{2N}{3D}$ da $c \le \big(\frac{2N}{3D}\big)^{1/2} =
N^{1/4 + o(1)}$ ✓, ambos datos de Dal. El peso exacto es
$T(n)T(q) = -\log n \cdot \log f \le L^2$ [T].

## 2. La conmutación por familias $(r,c)$ con $h = ef$ [T]

Fíjense $r$ (el factor menor de $n$) y $c$ (el factor menor de
$q$) y agrúpese $h := ef$. La ecuación de la celda es
$rs + ch = N$. Como $c \le D < r$ en ambas celdas
(en (c): $c < f \le D < r$; en (d): $c < e \le D < r$), se
tiene $r \ne c$ y $\gcd(r, c) = 1$ automáticamente, y para
$N = 2^k$, $r, c$ impares con $r, c \nmid N$. La
parametrización del doc 235 §3 se aplica verbatim:
$s_0 := (N r^{-1} \bmod c) \in \{1, \dots, c-1\}$,
$h_0 := (N - r s_0)/c \ge 1$, y toda solución entera positiva
es
$$s(t) = s_0 + ct, \qquad h(t) = h_0 - rt, \qquad
\frac{N}{rc} - 2 \;\le\; \#I(r,c) \;\le\; \frac{N}{rc} + 1
\qquad [T],$$
con la identidad de conmutación $r\,s(t) + c\,h(t) = N$
idéntica en $t$. Prueba numérica [N]: §13, A (1.324 familias,
36.882 instancias, igualdad con la fuerza bruta de soluciones
enteras, 0 fallos — incluida la familia borde $h = 1$).

**Aspereza al nivel de cada celda [T].** En una configuración
real: $s$ es primo $> D$. Y $h = ef$ tiene sus dos factores
$\ge e$, con $e > N^{1/4 + o(1)}$ en (c) (§1) y
$e > \sqrt D = N^{1/4}/Y$ en (d): en ambas,
$e > R := N^{1/16}$ con margen $N^{3/16 - o(1)}$. Luego $s$ y
$h$ son $R$-ásperos y el mayorante es, por familia,
$$\sum_{\text{config. en } (r,c)} |T(n)T(q)| \;\le\;
L^2 \cdot \#\big\{t \in I(r,c) : s(t),\, h(t)\
R\text{-ásperos}\big\} \qquad [T],$$
con el peso original dominado factor a factor
($\log n \le L$; $T_{(3a)}(q) \le \log q \le L$ en (c);
$\log f \le \log q \le L$ en (d)): **no** es un $L^2$
abstracto, es el supremo de los pesos exactos de §1.

**Unicidad de $h = ef$ [T].** En (c): $h$ tiene exactamente
dos factores primos $e < f \le D$, determinados por la
factorización única, y el orden $e < f$ está fijado por los
rangos. En (d): $h = ef$ con $e \le D < f$: la factorización
única da la pareja $\{e, f\}$ y el rango decide cuál es $e$
($e = f$ es imposible en ambas celdas). La aplicación
configuración $\mapsto t$ es inyectiva ($s(t)$ estrictamente
creciente) y $(r, c)$ es parte de la configuración: cada
configuración real se cuenta **exactamente una vez**, y la
ampliación por aspereza solo añade $t$'s no negativos, sin
multiplicidad — el argumento del doc 235 §7 verbatim. Prueba
numérica [N]: §13, B (1.378 representaciones en (c), 117.077
en (d), todas únicas) y F.

## 3. Raíces locales y uniformidad de $G$ [T sobre T-imp]

Las dos formas son las mismas del doc 235 §4
($g_1(t) = s_0 + ct$, $g_2(t) = h_0 - rt$, resultante $-N$):
$\nu_2 = 1$ (raíces coincidentes mód 2), $\nu_r = \nu_c = 1$
(la otra forma no se anula), $\nu_p = 2$ en el resto. Luego
$$\mathfrak S_2^{(236)}(r,c) \;=\; 2C_2
\prod_{p \in \{r,c\}}\Big(1 + \frac{1}{p-2}\Big) \;\le\;
2C_2\big(1 + o(1)\big) \qquad [T],$$
y la comparación con $G_0$ del doc 235 §6 se aplica sin
cambios (dos primos excluidos: coste
$\le \frac{4}{z-2}G_0$): $C_s = 3$ asintótico y uniforme para
estas familias, con el mismo $R_0$ finito pendiente heredado
de R3 (registrado en §11.1). Prueba numérica de las raíces
[N]: §13, C (20.966 pares (familia, $p$) por fuerza bruta
mód $p$, incluidos $p \mid N$ para la Parte II, 0 fallos).

## 4. Nivel $R = N^{1/16}$: los márgenes por celda [T]

La forma importada es la $\Lambda^2$ de **aspereza** (doc 235
§5.2, HR cap. 3 / FI §3): sin hipótesis $R^2$ contra $T$; su
utilidad la dan los dos márgenes por familia, con resto
$\sum_{d \le R^2}\tau_3(d)\nu(d) \le \sum_{d \le R^2}\tau_6(d)
\le R^2(\log R^2)^5(1 + o(1))$ [R1] y $R^2 = N^{1/8}$.

**Celda (c):** $rc \le \sqrt{\frac{2N}{3}}\cdot
\big(\frac{2N}{3}\big)^{1/3} = \big(\frac23\big)^{5/6}
N^{5/6}$, luego $T \ge \frac{N}{rc} - 2 \ge c_0 N^{1/6}$:
$$\frac{\text{resto}}{T} \;=\; O\big(N^{-1/24} L^5\big)
\;\to\; 0, \qquad
\frac{\text{resto}}{\text{principal}} \;=\;
O\big(N^{-1/24} L^7\big) \;\to\; 0 \qquad [T].$$
La ventana de niveles útiles es $2\alpha < \frac16$, i.e.
$\alpha < \frac{1}{12}$; $\alpha = \frac{1}{16}$ es interior.

**Celda (d):** $rc \le \sqrt{\frac{2N}{3}}\cdot
\big(\frac{2N}{3D}\big)^{1/2} = N^{3/4 + o(1)}$, luego
$T \ge N^{1/4 - o(1)}$:
$$\frac{\text{resto}}{T} \;=\; O\big(N^{-1/8 + o(1)} L^5\big)
\;\to\; 0, \qquad
\frac{\text{resto}}{\text{principal}} \;=\;
O\big(N^{-1/8 + o(1)} L^7\big) \;\to\; 0 \qquad [T].$$
Ventana $\alpha < \frac18$; $\alpha = \frac{1}{16}$ interior
también aquí. La elección única de Dal, $R = N^{1/16}$,
sirve para las dos celdas con margen.

## 5. Resto total [T]

Número de parejas: en (c),
$\#\{(r,c)\} \le \pi\big(\sqrt{2N/3}\big)\,
\pi\big((2N/3)^{1/3}\big) \le N^{5/6}$ ✓ (el dato de Dal);
en (d), $\#\{(r,c)\} \le N^{3/4 + o(1)}$. Ponderando el resto
de §4 por el peso $\le L^2$:
$$\text{resto}_{(c)} \;\le\; N^{5/6} \cdot L^2 \cdot
N^{1/8} \Big(\frac{L}{8}\Big)^5 \big(1 + o(1)\big) \;=\;
O\big(N^{23/24} L^7\big) \;=\; o(N) \qquad [T],$$
$$\text{resto}_{(d)} \;\le\; N^{3/4 + o(1)} \cdot L^2 \cdot
N^{1/8} \Big(\frac{L}{8}\Big)^5 \big(1 + o(1)\big) \;=\;
O\big(N^{7/8 + o(1)} L^7\big) \;=\; o(N) \qquad [T],$$
la forma de Dal para (c) exacta
($\frac56 + \frac18 = \frac{23}{24}$), y en (d) más fina por
su menor conteo de parejas. El término «$+1$» de
$\#I \le \frac{N}{rc} + 1$ aporta
$\#\text{parejas} \cdot L^2 \cdot C_s\mathfrak S_2
(\log R)^{-2} = O(N^{5/6})$ (resp. $O(N^{3/4 + o(1)})$):
absorbido, pues $(\log R)^2 = \frac{L^2}{256}$ cancela el
peso $L^2$ exactamente.

## 6. Principal: las sumas armónicas, y la pregunta de Dal sobre (d) [T sobre T-imp]

Por familia [T sobre T-imp] (§§3–4):
$\#\{t : s(t), h(t)\ R\text{-ásperos}\} \le
C_s\,\mathfrak S_2^{(236)}\,\frac{T}{(\log R)^2} + \text{resto}$.
Ensamblando con el peso $L^2$ y $(\log R)^2 = \frac{L^2}{256}$:
$$\text{principal} \;\le\; 256\, C_s\, \mathfrak S_2^{(236)}\,
N \Big(\sum_r \frac1r\Big)\Big(\sum_c \frac1c\Big)
\big(1 + o(1)\big).$$
Las sumas, por Mertens [T-imp] con sus valores afilados:
$$\sum_{D < r \le \sqrt{2N/3}} \frac1r \;=\;
\log\log\sqrt{\tfrac{2N}{3}} - \log\log D + o(1) \;=\;
\frac{4\log Y}{L}\big(1 + o(1)\big) \;=\;
\frac{4\log\ell}{\ell}\big(1 + o(1)\big) \;\ll\;
\frac{\log\ell}{\ell} \qquad [T\text{-imp}],$$
(el dato de Dal, con la constante afilada 4:
$\log\log D = \ell - \log 2 - \frac{4\log Y}{L} + o(1)$ y
$\log Y = \frac{L\log\ell}{\ell}$);
$$\sum_{z < c \le (2N/3)^{1/3}} \frac1c \;=\;
\underbrace{\ell - \log 3}_{\log\log (2N/3)^{1/3}} \;-\;
\underbrace{(\ell - 2\log\ell)}_{\log\log z} \;+\; o(1)
\;=\; 2\log\ell - \log 3 + o(1) \;=\; O(\log\ell)
\qquad [T\text{-imp}] \ \text{(celda (c))},$$
$$\sum_{z < c \le (2N/(3D))^{1/2}} \frac1c \;=\;
\underbrace{\ell - \log 4}_{\log\log (2N/(3D))^{1/2}} \;-\;
(\ell - 2\log\ell) \;+\; o(1) \;=\; 2\log\ell - \log 4 +
o(1) \;=\; O(\log\ell) \qquad [T\text{-imp}] \
\text{(celda (d))}.$$
**Respuesta exacta a la pregunta de Dal:** la suma sobre $c$
en (d) da **lo mismo** que en (c) — $2\log\ell + O(1)$, **sin
ningún log extra**. La razón: el extremo superior de $c$ baja
de $N^{1/3}$ a $N^{1/4 + o(1)}$, pero $\log\log$ de ambos
extremos es $\ell - O(1)$ ($\ell - \log 3$ frente a
$\ell - \log 4$); la diferencia contra
$\log\log z = \ell - 2\log\ell$ es $2\log\ell + O(1)$ en los
dos casos. Chequeo del mecanismo [N]: §13, G (cocientes
suma/diferencia-de-$\log\log$ entre 0,72 y 0,98 a escalas
$2^{16}$–$2^{24}$ de juguete, acercándose a 1 en la suma de
$r$).

Total del principal, para **cada** celda:
$$\text{principal} \;\le\; 256 \cdot 3 \cdot 2C_2 \cdot N
\cdot \frac{4\log\ell}{\ell} \cdot 2\log\ell\,
\big(1 + o(1)\big) \;=\; 12288\,C_2 \cdot
N\,\frac{(\log\ell)^2}{\ell}\,\big(1 + o(1)\big) \;=\;
O\!\Big(N\frac{(\log\ell)^2}{\ell}\Big) \;=\; o(N)
\qquad [T\ \text{sobre T-imp}],$$
la forma de Dal. **Sin franja de déficit**: las celdas (c) y
(d) se descartan **enteras**, no solo una sub-banda — sus
familias nunca tienen el intervalo diminuto de la esquina de
(b), porque $r > D$ fuerza $rc \le N^{5/6}$ (resp.
$N^{3/4 + o(1)}$) y $T \ge N^{1/6}$ (resp. $N^{1/4 - o(1)}$).

## 7. Cobertura [T]

Toda configuración de (c) tiene su $(r, c)$ — $r$ el factor
menor de $n$, $c$ el factor menor de $q$, ambos parte de la
configuración — dentro de los rangos sumados (§1), y es
contada por el mayorante de su familia (§2); idénticamente en
(d). Las celdas son disjuntas entre sí ($f \le D$ frente a
$f > D$) y disjuntas de (b) ($r \le D$ frente a $r > D$). No
queda sub-rango sin cubrir en ninguna de las dos. Prueba
numérica [N]: §13, F — a escala juguete
($N = 2^{14}, 2^{16}$, $D_t = \lfloor\sqrt N/4\rfloor$,
$z_t = 5$): 47 configuraciones reales encontradas (7 de (c),
40 de (d)), cada una con $T(n)$, $T(q)$ verificados contra la
suma de divisores y contra las fórmulas cerradas de la tabla
228, cada una contada exactamente una vez (claves
$(N, r, c, t)$ distintas), y la aspereza exacta verificada
($3 D_t e^2 > N$ en (c); $e^2 > D_t$ y $ce > D_t$ en (d)).

## 8. Veredicto de la Parte I: el estado exacto del canal (2,3)

$$\boxed{\;\big|S_{(c)}(N)\big| = o(N), \qquad
\big|S_{(d)}(N)\big| = o(N) \qquad (N = 2^k,\ \text{pesos
originales})\;} \qquad [T\ \text{sobre T-imp}].$$

Con (b) cerrada por los docs 234+235, las celdas negativas
del canal (2,3) quedan así:

- **(b): cerrada** — débito $o(N)$ (234+235).
- **(c): cerrada** — débito $o(N)$ (este doc, §6).
- **(d): cerrada** — débito $o(N)$ (este doc, §6).
- **(a): ABIERTA.** Su forma exacta (doc 228 §1.3):
  $n = rs$ con $z < r \le D < s$ y $T(n) = -\log r$;
  $q = p_1p_2p_3$ con los tres primos $\le D$ (celda (3a),
  $k = 0$), y
  $$S_{(a)}(N) \;=\; -\!\!\sum_{\text{config. de (a)}}
  \log r \cdot T_{(3a)}(q), \qquad
  T_{(3a)}(q) = \sum_{p_ip_j > D} \log p_k \in
  \big\{\log(\text{pareja} \le D),\ \log q\big\}.$$
  **No se afirma su cierre.** Nota estructural (observación,
  no prueba): la conmutación de 235/236 no se aplica verbatim
  a (a) por dos razones exactas: (i) su lado positivo no es
  $\log f$ de un primo distinguido $f > D$ — en (a) **ningún**
  primo de $q$ excede $D$, y el peso positivo es el logaritmo
  de un **producto de pareja** que cruza $D$, una cantidad de
  cruce de parejas, no de un primo; (ii) su lado $n$ tiene
  $r \le D$, el régimen de la frontera clasificada/mixta. El
  primer término exacto no controlado del canal (2,3) es
  $S_{(a)}(N)$ tal cual.

Las celdas (3d)/(3e) dan productos $\ge 0$ (doc 228 §1.3): no
son débito negativo. Por la simetría $n \leftrightarrow q$ de
$\Delta_{\mathrm{sym}}$, el canal espejo (3,2) tiene la misma
tabla con los papeles intercambiados y las mismas pruebas
[observación T por simetría de la parametrización; el encargo
y este doc tratan el (2,3)].

**Alcance honesto:** cerrar las celdas negativas (b), (c),
(d) acota sus débitos; **no** cierra por sí solo la
desigualdad del canal
$B_{\mathrm{mix}} \le A_{\mathrm{mix}} + N\mathfrak S/6$, que
exige además la masa positiva $A_{\mathrm{mix}}$ a su
precisión (la advertencia del doc 228 §3.4 sigue en pie, sin
cambios). No se afirma $\Delta_{\mathrm{sym}} \ge
-N\mathfrak S/6$ ni Goldbach.

---

# PARTE II — Vía uniforme a $N$ par general

## 9. Raíces locales sin asumir $N = 2^k$ [T]

Sea ahora $N$ par general. Primero se descarta el **sector
alineado** (configuraciones con $\gcd(n, N) > 1$) por el doc
227 [T]: $|\Delta - \Delta^0| \ll NL^5\ell^2/z =
O_A(NL^{-A})$, y como $\mathfrak S(N) \ge 2C_2$ (§10) ese
error es también $o(N\mathfrak S(N))$. En el sector no
alineado: $\gcd(n, N) = \gcd(q, N) = 1$, luego
$\gcd(n, q) = 1$; los primos $r \mid n$, $c \mid q$ cumplen
$r, c \nmid N$ y $\gcd(r, c) = 1$ (un primo común dividiría a
$n$ y a $q$). Las familias $(r, c)$ de los docs 234–236 se
construyen igual, con resultante $r g_1 + c g_2 = N$
idéntico: una raíz común mód $p$ fuerza $p \mid N$. Casos
[T]:

- **$p$ impar, $p \nmid N$, $p \notin \{r, c\}$:** pendientes
  invertibles, una raíz por forma, distintas (una común
  daría $p \mid N$): $\nu_p = 2$.
- **$p = r$ o $p = c$:** la otra forma no se anula (como en
  235 §4, usando $r, c \nmid N$ y $\gcd(r,c) = 1$):
  $\nu_p = 1$.
- **$p \mid N$ impar:** $p \nmid rc$ (pues $r, c \nmid N$);
  pendientes invertibles; cada forma tiene una raíz, y las
  dos **coinciden** porque el resultante $N \equiv 0
  \pmod p$: $\nu_p = 1$.
- **$p = 2$:** $N$ par y sector no alineado fuerzan $n, q$
  impares, luego $r, c$ impares y $s_0 \equiv h_0 \pmod 2$
  como en 235 §4: $\nu_2 = 1$, igual que en la referencia
  $G_0$ (donde $\nu_2 = 1$ por definición): el 2 **no** es un
  primo malo en la comparación.

**Primos malos** := $\{p \text{ impar} : p \mid N\} \cup
\{r, c\}$ (disjuntos, pues $r, c \nmid N$): exactamente ahí
$\nu_p = 1$; en todo primo impar restante, $\nu_p = 2$.
Prueba numérica [N]: §13, C — 20.966 pares (familia, $p$) por
fuerza bruta mód $p$ sobre $N \in \{2^{12}, 2^{14}, 30030,
6930\}$ (incluye $N$ no libre de cuadrados y primos
$p \mid N$), 0 fallos.

## 10. El álgebra de Dal: $h(p)$, la factorización y la expansión [T]

Definiciones (densidades de Selberg
$h(p) = \frac{\nu_p}{p - \nu_p}$ en la notación de Dal):
$g_0(p) := \frac{2}{p-2}$ para $p$ impar (el valor con
$\nu_p = 2$), $g_0(2) := 1$; y $g(p) := \frac{1}{p-1}$ en los
primos malos impares (el valor con $\nu_p = 1$), $g(p) :=
g_0(p)$ fuera, $g(2) := 1$. Extensiones multiplicativas a $d$
libre de cuadrados. Sea $h$ multiplicativa con $h(1) = 1$,
$h(p) := g_0(p) - g(p)$ en malos, $h(p) := 0$ fuera —
**incluido $h(2) = 0$: el soporte de $h$ son los cuadrados
libres impares compuestos de primos malos** (el 2 va forzado
al lado $g$, porque $\nu_2 = 1$ en la familia y en la
referencia; esta es la convención exacta, verificada en
§13, D).

- **$h(p)$ [T]:**
  $$h(p) \;=\; \frac{2}{p-2} - \frac{1}{p-1} \;=\;
  \frac{2(p-1) - (p-2)}{(p-2)(p-1)} \;=\;
  \frac{p}{(p-2)(p-1)} \qquad (p \text{ malo}),$$
  y $h(p) \ge 0$ ✓.
- **La factorización [T]:**
  $$1 + h(p) \;=\; \frac{(p-2)(p-1) + p}{(p-2)(p-1)} \;=\;
  \frac{p^2 - 2p + 2}{(p-2)(p-1)} \;=\;
  \frac{(p-1)}{(p-2)}\cdot\frac{(p-1)^2 + 1}{(p-1)^2}
  \;=\; \Big[\frac{p-1}{p-2}\Big]\Big[1 +
  \frac{1}{(p-1)^2}\Big] \qquad ✓$$
  idéntica a la de Dal. Verificación exacta [N]: §13, D —
  ambas identidades en fracciones exactas para los 9.591
  primos impares $\le 10^5$, 0 fallos.
- **La expansión [T]:** para $d$ libre de cuadrados,
  $g_0(d) = \sum_{ab = d} g(a)\,h(b)$. En efecto, ambos lados
  son multiplicativos en $d$ y en cada primo $p \mid d$ el
  factor de la convolución es $g(p) + h(p) = g_0(p)$: en
  primos malos por definición de $h$; en primos buenos
  porque $h(p) = 0$ fuerza $p$ al lado $g$ y
  $g(p) = g_0(p)$; en $p = 2$ porque $h(2) = 0$ fuerza el 2
  al lado $g$ y $g(2) = g_0(2) = 1$. Luego
  $(g * h)(d) = \prod_{p \mid d}\big(g(p) + h(p)\big) =
  \prod_{p \mid d} g_0(p) = g_0(d)$ ∎. Verificación exacta
  [N]: §13, D — 5.469 pares ($d$ libre de cuadrados
  $\le 3000$, tres conjuntos de malos), fracciones exactas,
  0 fallos.

## 11. La cota del producto y $G_0 \le G \cdot \prod(1 + h(p))$ [T sobre T-imp]

**La desigualdad [T].** Todos los términos son $\ge 0$, luego
$$G_0(R) \;=\; \sum_{d \le R} g_0(d) \;=\;
\sum_{ab \le R} g(a)\,h(b) \;\le\;
\Big(\sum_{a \le R} g(a)\Big)\Big(\sum_{b \le R} h(b)\Big)
\;\le\; G(R) \prod_{\text{malos } p} \big(1 + h(p)\big),$$
donde $\sum_{b \le R} h(b) \le \prod_{\text{malos}}(1 + h(p))$
porque $h$ es multiplicativa, no negativa, soportada en
cuadrados libres de primos malos (desarrollar el producto da
todos esos $b$, y más). Verificación [N]: §13, E — a
$R = 10^4, 10^5$ y tres conjuntos de malos,
$G_0/G = 2{,}38$–$3{,}51 \le \prod(1 + h(p)) = 3{,}54$–$6{,}14$
en los seis casos ✓.

**La cota del producto [T].** Separando por la factorización
de §10:
$$\prod_{\text{malos}} \big(1 + h(p)\big) \;=\;
\prod_{\text{malos}} \frac{p-1}{p-2} \;\cdot\;
\prod_{\text{malos}} \Big(1 + \frac{1}{(p-1)^2}\Big).$$
El segundo producto está acotado por una constante absoluta
sobre **todos** los primos impares:
$\prod_{p \ge 3}\big(1 + \frac{1}{(p-1)^2}\big) \le 1{,}4133$
[N: §13, E, producto truncado a $2\cdot10^5$ con cola
$\le e^{1/199999}$]. El primero se separa en $p \mid N$ y en
$\{r, c\}$:
$$\prod_{\substack{p \mid N \\ p \text{ impar}}}
\frac{p-1}{p-2} \;=\; \frac{\mathfrak S(N)}{2C_2}
\qquad [T],$$
la identidad estándar
$\mathfrak S(N) = 2C_2 \prod_{p \mid N,\, p > 2}
\frac{p-1}{p-2}$ para $N$ par (verificada [N] contra el
producto de Euler truncado: §13, E, 4 valores de $N$,
cociente 1 a $2\cdot10^{-3}$); y
$\prod_{p \in \{r,c\}} \frac{p-1}{p-2} =
\big(1 + \frac{1}{r-2}\big)\big(1 + \frac{1}{c-2}\big) \le
\big(1 + \frac{1}{z-2}\big)^2 = 1 + o(1)$, porque en **todas**
las celdas (b), (c), (d) se tiene $r, c > z$ (rugosidad
$\rho$: todo primo divisor de $n$ o de $q$ excede $z$).
Incluyendo $r, c$ en el producto, como pide Dal:
$$\prod_{\text{malos}} \big(1 + h(p)\big) \;\le\;
\frac{\mathfrak S(N)}{2C_2} \cdot 1{,}4133 \cdot
\big(1 + o(1)\big) \;\le\; \text{const}\cdot
\mathfrak S(N), \qquad \text{const} \approx
\frac{1{,}4133}{1{,}32032} \approx 1{,}08 \;\; [T].$$

**Conclusión uniforme [T sobre T-imp].** Con
$G_0(R) \sim \frac{(\log R)^2}{4C_2}$ [T-imp, línea R3]:
$$\frac{T}{G(R)} \;\le\;
\frac{\prod_{\text{malos}}(1 + h(p))}{G_0(R)}\, T
\;=\; O\!\Big(\mathfrak S(N)\,\frac{T}{\log^2 R}\Big)
\qquad [T\ \text{sobre T-imp}],$$
con constante absoluta $\approx 4C_2 \cdot 1{,}08 \approx
2{,}85$ (comparable al $C_s = 3$ de $2^k$), **uniforme en $N$
par y en la familia $(r, c)$** — la dependencia en la familia
entra solo vía $\{r, c\}$, controlada por $r, c > z$. El
débito sumado de cada celda es entonces $o(N\mathfrak S(N))$:
el principal lleva el factor $\mathfrak S(N)$ y las sumas
armónicas y restos de 234–236 no dependen de $N$ salvo vía
$L, \ell$. La uniformidad sobre familias se conserva,
incluido el caso $r$ o $c$ pequeños: no puede ocurrir, pues
$r, c > z$ en toda celda por la rugosidad del soporte — y si
se saliera del soporte $\rho$, el factor sería
$\frac{p-1}{p-2} \le 2$ por primo, aún absoluto, solo que ya
no $1 + o(1)$ (declarado, no usado).

## 12. Aplicación a los docs 234–235 sin duplicar pruebas [T]

La Parte II cambia exactamente estas líneas; todo lo demás
queda idéntico, y ninguna prueba se repite:

**Doc 234 (bandas, familias $(r,c,e)$):**
1. Antes de las familias: insertar el descarte del sector
   alineado (doc 227) y trabajar en el sector no alineado.
2. Raíces: a los casos de $\nu_p \in \{1, 2\}$ se añade el
   caso $p \mid N$ de §9 (malos $= \{p \mid N\} \cup
   \{r, c, e\}$, tres primos de familia, cada uno con factor
   $1 + o(1)$ como en §11).
3. $\mathfrak S_2 \le 2C_2(1 + o(1))$ y $C_s = 3$ se
   sustituyen por el principal uniforme
   $O\big(\mathfrak S(N) T/(\log R)^2\big)$ de §11.
4. Conclusiones: débito por banda
   $O\big(\mathfrak S(N) N \frac{(\log\ell)^2}{\ell\delta_0}\big)$,
   total $O\big(\mathfrak S(N) N/\log\ell\big) =
   o(N\mathfrak S(N))$.
   *Idénticos:* bandas diádicas, Mertens por banda
   ($\delta_0 L + C_M'$), nivel por banda, resto $\tau_6$,
   suma geométrica, la salvedad de umbral $\ell_0$.

**Doc 235 (esquina, familias $(r,c)$):**
1. Paso 2: el argumento «$r = c \Rightarrow r \mid 2^k$» se
   sustituye por «$r = c \Rightarrow r \mid \gcd(n, q) = 1$»,
   imposible — más limpio, misma conclusión
   $\gcd(r, c) = 1$, $r, c \nmid N$.
2. Paso 4: se añade el caso $p \mid N$ de §9 ($\nu_p = 1$).
3. §6 (exclusión en $G_0$): se sustituye por §§10–11 de este
   doc; $C_s = 3$ pasa a ser constante absoluta $\times
   \mathfrak S(N)$.
4. §8–§9: en el ensamblaje, $2C_2 \to \mathfrak S(N)$;
   conclusión $|S_{(b)}(N)| = o(N\mathfrak S(N))$ para todo
   $N$ par.
   *Idénticos:* parametrización e intervalo, márgenes de
   nivel de la forma de aspereza, unicidad de $h = ef$ (punto
   (c)), resto $N^{19/20}L^7$, la salvedad $\ell_0$ (que no
   afecta a la unión).

**Parte I de este doc:** los mismos cambios 1–4 de la lista
del 235, con conclusión
$|S_{(c)}(N)|, |S_{(d)}(N)| = o(N\mathfrak S(N))$ para $N$
par general.

## 13. Chequeos [N] — cobertura declarada

Script: `g236/check236.py` (rc = 0; salida en
`g236/check236.log`). Pruebas dirigidas de identidades
exactas; generados = chequeados por línea, sin submuestreo
silencioso. Los regímenes juguete verifican identidades,
extremos y mecanismos, no la asintótica (que es
§§1–12 [T]/[T-imp]).

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| A (conmutación): $N \in \{2^{12}, 2^{14}, 30030, 6930\}$, toda pareja de primos impares distintos $(r,c)$, $r, c \nmid N$, $rc \le N/2$: $s_0 \in \{1, \dots, c-1\}$, $h_0 \ge 1$, $\#I \in [\frac{N}{rc} - 2, \frac{N}{rc} + 1]$, y el conjunto $\{(s(t), h(t))\}$ **igual** al de la fuerza bruta de soluciones enteras de $rs + ch = N$ | 1.324 familias | 1.324 | 0 |
| A′ (conmutación, instancias): $r\,s(t) + c\,h(t) = N$ exacto en cada $t$ | 36.882 | 36.882 | 0 |
| B (unicidad $h = ef$): (c) $e < f \le D_t = 250$: toda representación única; (d) $e \le D_t < f \le 20000$: toda representación única | 1.378 + 117.077 | 118.455 | 0 |
| C (raíces locales): $\nu_p$ por fuerza bruta mód $p$ ($p \le 47$, $p \in \{r, c\}$, $p \mid N$) sobre las familias de A: $\nu_2 = 1$, $\nu_r = \nu_c = 1$, $\nu_p = 1$ si $p \mid N$, $\nu_p = 2$ en otro caso | 20.966 | 20.966 | 0 |
| D (álgebra Parte II): $h(p) = \frac{p}{(p-2)(p-1)}$ y $1 + h(p) = \frac{p-1}{p-2}\big[1 + \frac{1}{(p-1)^2}\big]$ en fracciones exactas, primos impares $\le 10^5$ | 9.591 | 9.591 | 0 |
| D′ (expansión): $g_0(d) = \sum_{ab=d} g(a)h(b)$ en fracciones exactas, $d$ libre de cuadrados $\le 3000$, tres conjuntos de malos (con $h$ soportada en malos impares, $h(2) = 0$) | 5.469 | 5.469 | 0 |
| E (productos): $\prod_{p \ge 3}\big(1 + \frac{1}{(p-1)^2}\big) \le 1{,}4133 \le 2$ (truncado $2\cdot10^5$ + cola); $\mathfrak S(N)$ por Euler truncado vs $2C_2\prod_{p \mid N}\frac{p-1}{p-2}$ en 4 valores de $N$ (cociente 1 a $2\cdot10^{-3}$); $G_0(R) \le G(R)\prod(1 + h(p))$ a $R = 10^4, 10^5$, tres conjuntos de malos ($G_0/G = 2{,}38$–$3{,}51 \le \prod = 3{,}54$–$6{,}14$) | 1 + 4 + 6 | 11 | 0 |
| F (celdas (c)/(d) juguete): $N = 2^{14}, 2^{16}$, $D_t = \lfloor\sqrt N/4\rfloor$, $z_t = 5$: configuraciones reales de la tabla 228 con lado $n$ en $D_t < r < s$: $T(n)$, $T(q)$ contra suma de divisores y fórmulas cerradas; en (c) y (d): conteo exactamente una vez (claves $(N, r, c, t)$ distintas) y aspereza exacta | 47 (7 de (c), 40 de (d)) | 47 | 0 |
| G (mecanismo armónico): cocientes suma$/(\Delta\log\log)$ en las tres sumas de §6, $N_t = 2^{16}, 2^{20}, 2^{24}$, $D_t = \lfloor\sqrt{N_t}/4\rfloor$: entre 0,72 y 0,98 | 9 | 9 | 0 |

Total: **192.754 generados = 192.754 chequeados, 0 fallos.**
*Incidentes del script, registrados:* la primera corrida dio
64 «fallos» en A y 1.830 en D′; ambos eran defectos del
script, no de las matemáticas: en A, la fuerza bruta excluía
el borde $rs = N - c$ (la solución con $h = 1$, que la
parametrización sí contiene); en D′, el 2 se permitía en
ambos lados de la convolución, cuando la convención correcta
es $h(2) = 0$ con el 2 forzado al lado $g$ (§10). Corregidos
y re-verificado todo a rc = 0.

## 14. Restricciones y términos residuales — lista exacta

1. **La celda (a) queda abierta** (§8): es el primer término
   exacto no controlado del canal (2,3),
   $S_{(a)}(N) = -\sum \log r \cdot T_{(3a)}(q)$ sobre su
   rango. Vale para $2^k$ y, por §12, su estado en $N$ par
   general es el mismo: abierta.
2. **$A_{\mathrm{mix}}$ y $\Delta_{\mathrm{sym}}$ no se
   cierran** (§8): la advertencia del doc 228 §3.4 — la masa
   positiva a su precisión — sigue intacta. Cerrar (b), (c),
   (d) no se presenta como cerrar el canal completo.
3. **La constante uniforme de la Parte II es asintótica**:
   descansa en $G_0(R) \sim \frac{(\log R)^2}{4C_2}$ (línea
   R3), sin umbral finito $R_0$ explícito — el mismo estado
   heredado del $C_s = 3$, no uno nuevo. La constante
   $\approx 2{,}85$ es el valor asintótico, no un umbral.
4. **La Parte II vive en el sector no alineado**: el sector
   alineado es el descarte del doc 227,
   $O_A(NL^{-A}) = o(N\mathfrak S(N))$ porque
   $\mathfrak S(N) \ge 2C_2$ [T]; ningún paso de §§9–12
   trata configuraciones con $\gcd(n, N) > 1$.
5. **El resto de (c) lleva $L^7$ desplegado**
   ($N^{23/24}L^7$), como en 234/235; nada se esconde en un
   $o(1)$ del exponente.
6. **Nada más.** Ni (c) ni (d) dejan sub-rango sin cubrir
   (§7); la Parte II no deja primo sin clasificar (§9) ni
   factor sin acotar (§11).

## 15. Veredicto por etiquetas y alcance

- **[T]** Rangos y pesos exactos de (c) y (d) (§1); la
  conmutación y la unicidad de $h = ef$ en ambas (§2); las
  raíces $\nu_2 = \nu_r = \nu_c = 1$, $\nu_p = 2$ (§3) y sus
  márgenes de nivel a $R = N^{1/16}$ (§4); los restos
  $O(N^{23/24}L^7)$ (c) y $O(N^{7/8 + o(1)}L^7)$ (d) (§5);
  las raíces de la Parte II con primos malos (§9); el álgebra
  $h(p)$, la factorización de $1 + h(p)$ y la expansión
  $g_0 = g * h$ (§10); la desigualdad
  $G_0 \le G\prod(1 + h(p))$ y la cota
  $\prod(1 + h(p)) \le \text{const}\cdot\mathfrak S(N)$ con
  const $\approx 1{,}08$ (§11).
- **[T sobre T-imp]** $C_s = 3$ para las familias de (c), (d)
  (§3); los principales $O\big(N\frac{(\log\ell)^2}{\ell}\big)$
  y los cierres $|S_{(c)}|, |S_{(d)}| = o(N)$ para $2^k$
  (§§6–8); el principal uniforme
  $O\big(\mathfrak S(N)T/\log^2 R\big)$ y la extensión de
  234–235 y de la Parte I a $N$ par general con débito
  $o(N\mathfrak S(N))$ (§§11–12).
- **[T-imp]** La $\Lambda^2$ de aspereza (HR cap. 3; FI §3)
  con el resto $\tau_6$ (R1); Mertens con valores afilados de
  §6; $G_0 \sim \frac{(\log R)^2}{4C_2}$ (R3); el descarte
  alineado del doc 227.
- **[N]** Los nueve chequeos de §13: 192.754 = 192.754,
  0 fallos.
- **Veredictos por encargo:** (c) **cerrada** · (d)
  **cerrada** (en (d) la suma sobre $c$ da lo mismo que en
  (c), $2\log\ell + O(1)$, sin log extra) · en el canal
  (2,3) queda **únicamente (a)** negativa y abierta ·
  Parte II: **sí**, uniforme a $N$ par general bajo los
  importados declarados, aplicable a 234–235 por las líneas
  de §12 sin duplicar pruebas.
- **Alcance.** Cerrado: los débitos negativos completos de
  las celdas (b), (c), (d) del canal (2,3), $o(N)$ para
  $N = 2^k$ y $o(N\mathfrak S(N))$ para $N$ par general, sin
  BV y sin (I228)/(I229). Abierto: la celda (a);
  $A_{\mathrm{mix}}$ a su precisión; $\Delta_{\mathrm{sym}}$;
  el umbral finito $R_0$ (heredado de R3). **No se demuestra
  Goldbach**; la gráfica no se mueve (38 %).

*Documento local y privado. No publicado, no subido a GitHub
ni a Supabase, no enviado a ningún chat. El doc 206 y sus
shards no fueron tocados.*
