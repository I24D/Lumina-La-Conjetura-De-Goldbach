# Doc 233 — $\varepsilon$ decreciente: $\varepsilon_N = \ell^{-1/4}$, uniformidad sin constantes dependientes de $\varepsilon_N$, constante de criba con fuente, y el borde que queda

2026-12-22 · Muse. Orden directa de Dal (2026-12-22 17:48 EST),
tras su recepción del doc 232. Dos partes: las correcciones al doc
232 van anexas al propio doc 232 (sección «Correcciones (Dal,
2026-12-22)»); este doc es el encargo nuevo. **Prohibido usar BV
para el perfil; prohibido atribuir condición necesaria a (I228);
sin promedios sobre $N$; sin modelo independiente.** No se repite
el LP de los docs 212/230 ni la celda de dos semiprimos del doc
231. **Privado; no publicado, no subido, no enviado. El doc 206 no
se toca. La gráfica no se mueve (38 %). No se demuestra Goldbach.**
Etiquetas: [T] teorema / verificación exacta · [T-imp] teorema
estándar importado, citado con sus hipótesis · [P] plausible
declarado · [N] chequeo numérico de identidades exactas.

**Veredicto en una línea.** **Uniformidad SÍ demostrada** [T sobre
T-imp]: con $\varepsilon_N = \ell^{-1/4}$ y $R = N^{\varepsilon_N/20}$,
la subbanda de la celda (b) con $r \le N^{1/2-\varepsilon_N}$ tiene
$rce \le N^{1-\varepsilon_N + 2\log\ell/\ell}$, resto total
$O\big(N^{1-\frac12\ell^{-1/4}} L^4\big) = o(N)$ (válido para
$\ell \ge 55$), y débito fino
$\le 4000 \cdot 2C_2 \cdot C_s \cdot N \frac{(\log\ell)^2}{\sqrt\ell}
(1 + o(1)) = o(N)$ — **sin ninguna constante implícita dependiente
de $\varepsilon_N$**. La constante de criba: existencia [T]; valor
asintótico en nuestra normalización $C_s \to 2$ [T-imp]; la
literatura fija el $8$ de Selberg en *su* normalización (fuente
precisa en §5); un valor numérico de $C_s$ a nivel finito en la
normalización $(\log R)^{-2}$ queda **pendiente, etiquetado, no
inventado**. El corte adaptativo en $ce$ (§6) extiende el descarte
a **todas** las familias con $rce \le N^{1-\ell^{-1/3}}$ y deja
como primer término exacto no acotado la esquina
$\mathcal E^{**} = \{rce > N^{1-\ell^{-1/3}}\}$; la reagrupación
firmada es imposible sin input nuevo (§7). El canal (b) completo
sigue abierto; Goldbach sigue abierta.

---

## 0. Parámetros, la subbanda extendida y qué significa «uniforme»

Los del proyecto (doc 228 §0): $L = \log N$, $\ell = \log\log N$,
$z = e^{L/\ell^2}$, $Y = \exp(L\log\ell/\ell)$,
$D = \lfloor \sqrt N/Y^2 \rfloor$, $J = (N/3, 2N/3)$, $N = 2^k$,
reserva $\frac{C_2}{3}N$. Celda (b) y notación del doc 232:
$n = rs$, $q = cef$, $z < c < e \le D < f$, $D < ce \le
\frac{2N}{3D}$, pesos $-\log r \cdot \log f$, familias $(r,c,e)$
con $s(t) = s_0 + cet$, $f(t) = f_0 - rt$ sobre el intervalo
ampliado de longitud $T(r,c,e) \le \frac{N}{rce} + 1$, raíces
locales $\nu_p \in \{1,2\}$ y
$\mathfrak S_2(r,c,e) = 2C_2 \prod_{p \in \{r,c,e\}}(1 +
\frac{1}{p-2}) \le 2C_2(1 + o(1))$ uniformes para $N = 2^k$
(doc 232 §§1–2, [T], no se repiten).

**Lo nuevo:** $\varepsilon$ ya no es fijo:
$$\varepsilon_N := \ell^{-1/4}, \qquad R := N^{\varepsilon_N/20},
\qquad (\log R)^2 = \frac{\varepsilon_N^2}{400} L^2 =
\frac{L^2}{400\,\ell^{1/2}}.$$
La subbanda extendida es $\mathcal B_{\varepsilon_N}$ = la del
doc 232 §0 con $r \le N^{1/2-\varepsilon_N}$.

**Uniformidad (definición operativa de este doc).** $\varepsilon_N$
es una función de $N$, no un parámetro libre: «uniforme» significa
que ninguna constante implícita de ninguna estimación depende de
$\varepsilon_N$; toda aparición de $\varepsilon_N$ es explícita
($(\log R)^2$, exponentes) y cada $o(1)$ tiene tasa función solo
de $N$ a través de $L, \ell, z$, con constantes absolutas. Cada
paso se verifica con esta regla en §§1–4.

**Comparaciones elementales [T]** (chequeo [N]: §8, chequeo A;
monotonía por derivada: $\frac{d}{d\ell}[\ell^{3/4} - m\log\ell]
> 0$ si $\ell^{3/4} > \frac{4m}{3}$, cierto en los rangos dados):
$$\ell^{3/4} \ge 2\log\ell \quad (\ell \ge 3), \qquad
\ell^{3/4} \ge 4\log\ell \quad (\ell \ge 35), \qquad
\ell^{3/4} \ge 5\log\ell \quad (\ell \ge 55).$$
Equivalencias usadas: $\varepsilon_N \ge \frac{2\log\ell}{\ell}
\iff \ell^{3/4} \ge 2\log\ell$;
$\frac{2\log\ell}{\ell} \le \frac25 \varepsilon_N \iff
\ell^{3/4} \ge 5\log\ell$;
$\frac{2\log\ell}{\ell} \le \frac{\varepsilon_N}{2} \iff
\ell^{3/4} \ge 4\log\ell$. El umbral que manda en este doc es
$\ell \ge 55$, i.e. $\log\log N \ge 55$: régimen asintótico
explícito y declarado (cf. el crossover $\log L \gtrsim 3700$ del
doc 195; la campaña vive en este régimen).

## 1. (a) La cota de $rce$ y la pertenencia a la celda [T]

Para $r \le N^{1/2-\varepsilon_N}$ y $ce \le \frac{2N}{3D}$:
$$rce \;\le\; N^{1/2-\varepsilon_N} \cdot \frac{2N}{3D}
\;=\; \tfrac23\, N^{1-\varepsilon_N} Y^2
\;=\; N^{\,1-\varepsilon_N + \frac{2\log\ell}{\ell} +
\frac{\log(2/3)}{L}} \;\le\;
N^{\,1-\varepsilon_N + O\!\big(\frac{\log\ell}{\ell}\big)}
\qquad [T],$$
con la constante del $O(\cdot)$ **exactamente $2$** (más el término
despreciable $\log(2/3)/L$): ninguna dependencia oculta de
$\varepsilon_N$. Es la afirmación (a) de Dal, con el
$O(\log\ell/\ell)$ explicitado.

Pertenencia a la celda (b) [T]: $r \le N^{1/2-\varepsilon_N} < D$
para $\ell \ge 3$, pues $D = N^{1/2}/Y^2$ y
$N^{\varepsilon_N} > Y^2 \iff \varepsilon_N >
\frac{2\log\ell}{\ell}$ ✓ (§0); y $s > \frac{N}{3r} \ge
\frac13 N^{1/2+\varepsilon_N} > D$ para $N$ grande ✓. Luego
$\mathcal B_{\varepsilon_N}$ está dentro de la celda (b), con la
parametrización y raíces locales del doc 232 intactas.

## 2. Nivel de criba uniforme [T sobre T-imp]

**Input importado [T-imp]** — el mismo del doc 232 §3 (criba
superior de Selberg de dimensión $\kappa = 2$; Halberstam–Richert,
*Sieve Methods*, cap. 7; cf. Friedlander–Iwaniec, *Opera de
Cribro*, §6): existe una constante absoluta $C_s$ tal que para dos
formas lineales con $\nu_p \le 2$, $\nu_p < p$, todo intervalo $I$
de longitud $T$ y todo $R$ con $R^2 \le T^{1/4}$,
$$\#\{t \in I : g_1(t), g_2(t) \text{ primos}\} \le
C_s\, \mathfrak S_2\, \frac{T}{(\log R)^2} +
\sum_{d \le R^2} 2^{\omega(d)}, \qquad
\sum_{d \le x} 2^{\omega(d)} \le x(1 + \log x)\ \ [T\
\text{elemental}].$$
**Uniformidad del input:** las constantes implícitas del [T-imp]
dependen solo de $\kappa = 2$ y de la cota $\nu_p \le 2$; $R$
entra únicamente por $(\log R)^{-2}$ y por la suma de resto,
ambas rastreadas explícitamente abajo. Nada depende de
$\varepsilon_N$.

**Verificación de hipótesis en $\mathcal B_{\varepsilon_N}$
[T].** Por §1, $T(r,c,e) \ge \frac{N}{rce} \ge
\frac32 N^{\varepsilon_N} Y^{-2} = \frac32
N^{\varepsilon_N - \frac{2\log\ell}{\ell}} \ge
N^{\varepsilon_N/2}$ para $\ell \ge 35$ (§0). Con
$R^2 = N^{\varepsilon_N/10}$: $R^2 \le T^{1/4}$ porque
$T^{1/4} \ge N^{\varepsilon_N/8} \ge N^{\varepsilon_N/10}$ ✓ —
holgura de exponente $\varepsilon_N/8 - \varepsilon_N/10 =
\varepsilon_N/40$, explícita. Por familia, con
$\mathfrak S_2 \le 2C_2(1 + \frac{1}{z-2})^3$ y
$T \le \frac{N}{rce}\big(1 + \frac{rce}{N}\big)$,
$\frac{rce}{N} \le N^{-\varepsilon_N + \frac{2\log\ell}{\ell}}
\to 0$:
$$\#\{t : s(t), f(t) \text{ primos}\} \;\le\;
C_s \cdot 2C_2 \cdot \Big(\frac{20}{\varepsilon_N}\Big)^2
\cdot \frac{N}{rce\,L^2}\,\big(1 + o(1)\big)
\;+\; R^2\big(1 + \log R^2\big) \qquad [T\ \text{sobre T-imp}],$$
donde el $(1 + o(1))$ tiene tasa $\le \frac{3}{z-2} +
N^{-\varepsilon_N + \frac{2\log\ell}{\ell}}$: absoluta, sin
$\varepsilon_N$ oculto. Y
$\big(\frac{20}{\varepsilon_N}\big)^2 = 400\,\ell^{1/2}$,
explícito.

## 3. (b) El resto total es $o(N)$, con forma exacta [T]

Ponderando por $\log r \cdot \log f \le L^2$ y sumando el resto
por familia sobre $\mathcal B_{\varepsilon_N}$: el número de
familias es
$$\#\mathrm{fam} \;\le\; N^{1/2-\varepsilon_N} \cdot
\#\{(c,e) : ce \le \tfrac{2N}{3D}\} \;\le\;
N^{1/2-\varepsilon_N} \cdot \frac{2N}{3D}
\Big(1 + \log\frac{2N}{3D}\Big) \;\le\;
N^{1-\varepsilon_N + \frac{2\log\ell}{\ell}}\,(1 + L)
\qquad [T]$$
($\#\{(a,b) \in \mathbb Z^2 : ab \le X\} \le X(1 + \log X)$ [T
elemental]; chequeo [N]: §8, chequeo B). Además
$1 + \log R^2 = 1 + \frac{\varepsilon_N L}{10} \le
\varepsilon_N L$ para $L \ge \frac{10}{9}\ell^{1/4}$ ✓. Total:
$$\text{resto total} \;\le\;
N^{1-\varepsilon_N + \frac{2\log\ell}{\ell}}\,(1+L) \cdot
N^{\varepsilon_N/10}\,\varepsilon_N L \cdot L^2
\;=\; N^{\,1 - \frac{9}{10}\ell^{-1/4} +
\frac{2\log\ell}{\ell}} \cdot \ell^{-1/4} L^3 (1+L)
\qquad [T].$$
Para $\ell \ge 55$: $\frac{2\log\ell}{\ell} \le
\frac25\ell^{-1/4}$ (§0), el exponente es $\le
1 - \frac12\ell^{-1/4}$, y absorbiendo
$\ell^{-1/4}L^3(1+L) \le 2L^4$:
$$\boxed{\;\text{resto total} \;=\;
O\!\Big(N^{\,1-\frac12\ell^{-1/4}} L^4\Big) \;=\; o(N)
\qquad (\ell \ge 55)\;} \qquad [T].$$
Es la afirmación (b): el resto no solo es $o(N)$ sino que decae
como $N^{-\frac12\ell^{-1/4}}$ salvo potencias de $L$ — y
$N^{\frac12\ell^{-1/4}} = e^{\frac12 L/\ell^{1/4}}$ crece más
rápido que cualquier potencia de $L$, porque
$\frac{L}{\ell^{1/4}} \big/ \log L = \frac{L}{\ell^{5/4}} \to
\infty$.

## 4. (c) La versión ponderada fina: $O\big(N
(\log\ell)^2/\sqrt\ell\,\big)$ [T sobre T-imp]

Las sumas armónicas del doc 232 §4 no dependen de $\varepsilon$
(son sobre $(c,e)$ y sobre $r$ con Mertens de error absoluto):
$\sum_{c,e} \frac{1}{ce} \le 40\frac{(\log\ell)^2}{\ell}(1 +
o(1))$ [T], y con la contabilidad fina,
$$\sum_{z < r \le N^{1/2-\varepsilon_N}} \frac{\log r}{r}
\;=\; \Big(\tfrac12 - \varepsilon_N\Big)L - \frac{L}{\ell^2}
+ O(1) \;\le\; \frac L2 \qquad [T\text{-imp, Mertens}],$$
con $O(1)$ **absoluto** (no depende de $\varepsilon_N$: es el
error de Mertens $\sum_{p \le x} \frac{\log p}{p} = \log x +
O(1)$ evaluado en los dos extremos). Con $\log f \le
\frac L2 + 2\log Y = \frac L2(1 + o(1))$ y §2:
$$\text{débito}\big(\mathcal B_{\varepsilon_N}\big) \;\le\;
C_s \cdot 2C_2 \cdot 400\ell^{1/2} \cdot \frac{N}{L^2}
\cdot \frac L2 \cdot \frac L2\big(1 + o(1)\big) \cdot
40\,\frac{(\log\ell)^2}{\ell} \;+\; \text{resto de §3}$$
$$=\; \underbrace{4000 \cdot 2C_2}_{\approx\;5281} \cdot C_s
\cdot N\,\frac{(\log\ell)^2}{\sqrt\ell}\,\big(1 + o(1)\big)
\;+\; O\!\Big(N^{1-\frac12\ell^{-1/4}} L^4\Big)
\;=\; o(N) \qquad [T\ \text{sobre T-imp}].$$
Es la afirmación (c) de Dal, con la constante de la forma
explícita salvo el factor $C_s$ pendiente (§5). La versión cruda
(con $\max \log r \cdot \sum_r \frac1r \le
\frac L2 \cdot 2\log\ell$) da análogamente
$O\big(C_s N \frac{(\log\ell)^3}{\sqrt\ell}\big)$: también
$o(N)$, peor en $(\log\ell)$.

**Consecuencia.** La subbanda descartada llega hasta
$r \le N^{1/2 - \ell^{-1/4}}$; del borde de la celda solo queda,
por el lado de $r$, la franja
$\frac{\log r}{L} \in \big(\frac12 - \ell^{-1/4},\
\frac12 - \frac{2\log\ell}{\ell} + O(\frac1L)\big]$ — exponente
genuinamente decreciente. Pero el borde real tras §6 es aún más
fino: es una esquina en $rce$, no solo en $r$.

## 5. La constante de criba: fuente, conversión, y lo que queda pendiente

**Lo que la literatura fija, con fuente precisa.** La cronología
de la constante $c$ en $\pi_2(x) \lesssim c \cdot \Pi(x)$,
$\Pi(x) := 2C_2 \frac{x}{(\log x)^2}$ (forma de Hardy–Littlewood),
está tabulada en: **J. D. Lichtman, *A modification of the linear
sieve, and the count of twin primes*, Algebra & Number Theory
**19**:1 (2025) 1–38, DOI 10.2140/ant.2025.19.1, Tabla 1, p. 4.**
Ahí: **Selberg (1949): $c = 8$, por su criba $\Lambda^2$ pura**
(sin BV); Bombieri–Davenport (1966): $c = 4$ (usa BV — **no**
importable bajo la regla de Dal); Chen (1978): $3.9171$; Wu
(2004): $3.39951$ (**J. Wu, *Chen's double sieve, Goldbach's
conjecture and the twin prime problem*, Acta Arith. **114**
(2004) 215–273**; su p. 2: «In 1949 Selberg proved
$D(N) \le \{16 + o(1)\}\Theta(N)$ with the help of his well known
$\lambda^2$-upper bound sieve» — el $16$ del lado Goldbach es el
doble del $8$ gemelo); Lichtman (2025): $3.29956$ (criba lineal
modificada con niveles tipo BV — tampoco es la criba pura por
familia de aquí). **La única constante de esa tabla obtenida por
el método exacto de este doc (criba superior pura, sin BV) es el
$8$ de Selberg.**

**Conversión de normalización [T-imp].** El $8$ de Selberg está
en la normalización $(\log x)^{-2}$ con nivel
$R \approx x^{1/2}/(\log x)^A$, i.e. $(\log R)^2 =
\frac{(\log x)^2}{4}(1 + o(1))$: el factor $8 = 2 \times 4$ es
$2 \times (\log x / \log R)^2$. En la normalización del doc 232
§3 (denominador $(\log R)^2$, $R$ = nivel limitado por la
longitud del intervalo), el término principal de Selberg es
$T/G(R)$ con $G(R) = \sum_{d \le R} h(d)$,
$h(p) = \frac{\nu_p}{p - \nu_p}$, y el valor medio
$G(R) = \frac{H(1)}{2}(\log R)^2 (1 + o(1))$ con
$H(1) = \frac{1}{2C_2}\prod_{p \in \{r,c,e\}}\frac{p-2}{p-1}$
(doc 232, corrección 1; cálculo de la serie singular de §2 del
232) da $G(R) \cdot \mathfrak S_2(r,c,e) =
\frac{(\log R)^2}{2}(1 + o(1))$, luego
$$C_s \;\longrightarrow\; 2 \qquad (R \to \infty)
\qquad [T\text{-imp}],$$
**uniformemente en la familia** (el producto sobre
$\{r,c,e\}$ se cancela contra $\mathfrak S_2$). Es decir: el
valor asintótico de $C_s$ en nuestra normalización **es $2$**,
y el $8$ de Selberg es el mismo hecho en su normalización.

**Lo que queda pendiente (etiquetado, no inventado).** Pasar de
«$C_s \to 2$» a un número válido a nivel finito exige una cota
de error explícita en $\sum_{d \le R} h(d) =
\frac{H(1)}{2}(\log R)^2\big(1 + O(\frac{1}{\log R})\big)$ para
el sistema $\nu_p$ del doc 232 §2, con la constante del $O(\cdot)$
numérica. **Ninguna de las fuentes citadas la da en esta
normalización**: Halberstam–Richert y Friedlander–Iwaniec dan la
existencia de $C_s$; Lichtman/Wu dan constantes numéricas solo
en la normalización $(\log x)^{-2}$ para las formas gemelas
sobre intervalos completos. Por tanto:
- $C_s$ **numérico a nivel finito: PENDIENTE** (así queda en la
  lista de la corrección 1 del doc 232).
- Fijados sí: la existencia [T sobre T-imp], el valor asintótico
  $2$ [T-imp], y el $8$ de Selberg con fuente en su
  normalización.
- **El error, verificado con pesos** (lo pedido por Dal): el
  resto por familia es $\sum_{d \le R^2} 2^{\omega(d)} \le
  R^2(1 + \log R^2)$ [T elemental, constante $1$], y entra en
  §3 multiplicado por el peso exacto $\log r \cdot \log f \le
  L^2$ y por el conteo exacto de familias: la cota de error
  total con pesos es la de §3,
  $O\big(N^{1-\frac12\ell^{-1/4}}L^4\big)$, sin constantes
  pendientes salvo las ya listadas.

*Observación [T] (no usada):* una cota inferior elemental
$G(R) \ge c_0 \frac{(\log R)^2}{(\log\log R)^2 \mathfrak S_2}$
con $c_0$ explícita sale del truco de Rankin truncando por
$\Omega(d) \le K \asymp \log\log R$; pierde $(\log\log R)^2$ y
por eso no fija $C_s$ en la forma pedida — se registra para que
conste que la forma $(\log R)^2/\mathfrak S_2$ es correcta
también por vía elemental, con esa pérdida.

## 6. Corte adaptativo en $ce$: el descarte llega a $rce \le N^{1-\ell^{-1/3}}$, y la esquina que queda [T sobre T-imp]

El intento (i) de Dal, ejecutado: el umbral no se pone en $r$
sino en el producto $rce$ — para cada $r$, se descartan las
familias con $ce \le N^{1-\delta_0}/r$, con
$$\delta_0 := \ell^{-1/3}.$$
Sea $\mathcal D := \{(r,c,e) \text{ de la celda} : rce \le
N^{1-\delta_0}\}$. **Para $\ell \ge 90$, $\mathcal D$ contiene a
$\mathcal B_{\varepsilon_N}$**: la contención equivale a
$\varepsilon_N - \frac{2\log\ell}{\ell} \ge \delta_0$, i.e.
$\ell^{2/3}\big(\ell^{1/12} - 1\big) \ge 2\log\ell$, que vale
para $\ell \ge 90$ y falla en casi todo $[55, 90)$ (chequeo A
(iv) de §8: 190/200 puntos de $[55,90)$ en contra). Para
$55 \le \ell < 90$ una subfranja de $\mathcal B_{\varepsilon_N}$
con $rce \in \big(N^{1-\delta_0},
N^{1-\varepsilon_N + \frac{2\log\ell}{\ell}}\big]$ cae en
$\mathcal E^{**}$, pero ya está descartada directamente por
§4: nada se pierde. Además $\mathcal D$ contiene familias del
borde con $r$ hasta $D$, si su $ce$ es pequeño.

**Nivel por clase [T].** En $\mathcal D$:
$T(r,c,e) \ge \frac{N}{rce} - 1 \ge \frac12 N^{\delta_0}$.
Tómese el nivel adaptado a la clase,
$R_{\delta_0} := N^{\delta_0/16}$: $R_{\delta_0}^2 =
N^{\delta_0/8} \le T^{1/4}$ ✓, y $(\log R_{\delta_0})^2 =
\frac{\delta_0^2 L^2}{256}$.

**Resto [T].**
$\#\mathcal D \le \#\{(a,b,c) \in \mathbb Z^3 : abc \le
N^{1-\delta_0}\} \le N^{1-\delta_0}(1 + L)^2$ [T elemental;
chequeo B de §8]. Resto total $\le \#\mathcal D \cdot
R_{\delta_0}^2 (1 + \log R_{\delta_0}^2) \cdot L^2 \le
N^{1-\delta_0 + \delta_0/8} \cdot \delta_0 L \cdot L^2 (1+L)^2
= O\big(N^{1-\frac78\delta_0} L^5\big) = o(N)$ ✓ (pues
$N^{\delta_0} = e^{L/\ell^{1/3}}$ domina a toda potencia de $L$).

**Término principal [T sobre T-imp].** Como en §4, con
$(\frac{1}{\log R_{\delta_0}})^2 = \frac{256}{\delta_0^2 L^2}$ y
las sumas completas de la celda ($\sum_{r \le D}
\frac{\log r}{r} \le \frac L2$, $\sum_{c,e} \frac{1}{ce} \le
40\frac{(\log\ell)^2}{\ell}(1 + o(1))$; la suma sobre
$\mathcal D$ es $\le$ la suma sobre el producto completo por
positividad):
$$\text{débito}(\mathcal D) \;\le\;
2560 \cdot 2C_2 \cdot C_s \cdot
N\,\frac{(\log\ell)^2}{\ell\,\delta_0^2}\,\big(1 + o(1)\big)
\;+\; o(N) \;=\;
O\!\Big(C_s\, N \frac{(\log\ell)^2}{\ell^{1/3}}\Big)
\;=\; o(N).$$
La primalidad de $s$ y $f$ se conserva intacta: es la misma
criba por familia; solo cambia qué familias se incluyen y con
qué nivel. **La frontera exacta del método** es
$\frac{(\log\ell)^2}{\ell\delta^2} \to 0$, i.e.
$\delta \gg \frac{\log\ell}{\sqrt\ell}$: para
$\delta \asymp \frac{\log\ell}{\sqrt\ell}$ el término principal
ya es $\asymp C_s N$, no $o(N)$. El $\delta_0 = \ell^{-1/3}$
elegido está cómodamente dentro ($\ell\delta_0^2 =
\ell^{1/3} \gg (\log\ell)^2$).

**La esquina restante y su primer término exacto.** Partición
exacta de la celda (b) [T]:
$$S_{(b)}(N) \;=\; -\,\mathrm{Deb}(\mathcal D) \;-\;
E^{**}(N), \qquad |\mathrm{Deb}(\mathcal D)| = o(N)
\ \text{[T sobre T-imp]},$$
donde el **primer término exacto no acotado** es
$$\boxed{\;E^{**}(N) \;=\; \sum_{(r,c,e) \in \mathcal E^{**}}
\log r \sum_{t \in I(r,c,e)} \log f(t)\;
\mathbf 1[s(t) \in \mathbb P]\,\mathbf 1[f(t) \in \mathbb P]\;}
\qquad [T\ \text{como identidad}],$$
$$\mathcal E^{**} = \Big\{(r,c,e) :\ z < r \le D,\ z < c < e
\le D,\ D < ce \le \tfrac{2N}{3D},\ rce >
N^{1-\ell^{-1/3}}\Big\}.$$
Sobre $\mathcal E^{**}$: $\frac32 \le T(r,c,e) <
N^{\ell^{-1/3}} + 1$ [T], y la condición $rce >
N^{1-\delta_0}$ con $ce \le \frac{2N}{3D}$ fuerza
$r > \frac32 D N^{-\delta_0}$, i.e.
$\frac{\log r}{L} \in \big(\frac12 - \delta_0 -
\frac{2\log\ell}{\ell} + O(\frac1L),\
\frac12 - \frac{2\log\ell}{\ell} + O(\frac1L)\big]$ [T].
**Por qué el ancho $o(1)$ no basta por sí solo** [T]: la cota
trivial da $E^{**} \le \frac{L^2}{4} \sum_{\mathcal E^{**}}
(T + 1)$ con $\sum_{\mathcal E^{**}} T \le
80\,N\frac{(\log\ell)^2}{\ell^{4/3}}(1 + o(1))$ — inútil por
el factor $L^2$; y la criba sobre $\mathcal E^{**}$ muere por
las dos razones de la corrección 2 del doc 232: (a) el término
principal necesitaría $(\log R)^2 \gtrsim L^2 \cdot
\frac{(\log\ell)^2}{\ell}$-ahorro con $\log R \le
\frac12 \log T \le \frac{\delta_0 L}{2}$, que es exactamente la
frontera $\delta_0 \gg \frac{\log\ell}{\sqrt\ell}$ violada por
definición de la esquina; (b) el resto: $\#\mathcal E^{**}$
es $N^{1-o(1)}$ [T: ya las familias con $r \in (D/2, D]$ y
$ce \in \big(\frac{N^{1-\delta_0}}{D}, \frac{2N}{3D}\big]$
están en $\mathcal E^{**}$ y son
$\gg \frac{D}{\log D} \cdot
\frac{(N/D)^{1-o(1)}}{(\log N)^2} = N^{1-o(1)}$; la forma del
conteo entero subyacente, chequeo B de §8], así que cualquier
nivel $R = N^c$ con $c > 0$ fijo suma resto $\gg N$. Escala
heurística [P]: por la uniformidad de la masa en
$(\log r, \log ce)$ cerca de la esquina (doc 229),
$E^{**} \asymp 2\delta_0 \cdot N\frac{(\log\ell)^2}{\ell} =
2N\frac{(\log\ell)^2}{\ell^{4/3}}$ — $o(N)$ heurístico, **no
demostrado**, y no se afirma que baste el ancho: lo que falta
es una cota de pares primos en intervalos de longitud
$N^{o(1)}$ con nivel útil, que es (I229) en esta esquina.

## 7. Reagrupación firmada: imposible sin input nuevo [T]

El débito de la celda es $-\sum w$ con
$w = \log r \cdot \log f(t) > 0$ término a término sobre los
pares $(s(t), f(t))$ primos. Toda reagrupación que **conserve
la primalidad de $s$ y $f$** es una biyección del conjunto de
índices $\{(r,c,e,t) : s(t), f(t) \text{ primos}\}$: permuta
términos no negativos y la suma no cambia [T, trivial pero
exacto]. Para ganar cancelación habría que reescribir
$\mathbf 1[s \in \mathbb P]\mathbf 1[f \in \mathbb P]$ con
pesos con signo (expansión en $\mu$): en el primer paso de esa
expansión el «término principal» reagrupado reproduce el conteo
esperado del mismo objeto y el error es una suma de tipo
dispersión sobre las dos progresiones simultáneas — es decir
(I229), excluida por las reglas de Dal y no demostrada. La
reagrupación muere exactamente ahí: **o es una permutación
(sin ganancia) o deja de conservar los indicadores de primo
(fuera de las reglas)**. No se ejecuta.

## 8. Chequeos [N] — cobertura declarada

Script: `g233/check233.py` (rc = 0; salida en
`g233/check233.log`). Solo identidades exactas y conteos
mecánicos; generados = chequeados por línea, sin submuestreo
silencioso:

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| A: desigualdades en rejilla ($\ell^{3/4} \ge 2\log\ell$ en $[3, 10^4]$; $\ge 4\log\ell$ en $[35, 10^4]$; $\ge 5\log\ell$ en $[55, 10^4]$; (iv) $\ell^{2/3}(\ell^{1/12}-1) \ge 2\log\ell$ en $[90, 10^4]$); delimitación: (ii) falla en 166/200 puntos de $[30,35)$, (iii) en 183/200 de $[45,55)$, (iv) en 190/200 de $[55,90)$ — los umbrales 35, 55 y 90 están en la zona correcta | 1.252 | 1.252 | 0 |
| B: conteos exactos $\#\{ab \le X\} \le X(1 + \log X)$ y $\#\{abc \le X\} \le X(1 + \log X)^2$, $X \in \{10, 50, 100, 500, 1000, 2000\}$ (p. ej. $X = 2000$: pares $15.518 \le 17.202$; triples $69.924 \le 147.951$) | 12 | 12 | 0 |
| C: álgebra de rangos de Mertens a escala finita (sanidad, **no** evidencia asintótica): $x = 2^k$, $k = 12..20$: $\big|\sum_{x^{0.01} < p \le x^{0.45}} \frac{\log p}{p} - 0.44\log x\big| \le 3$ y $\big|\sum_{x^{0.1} < p \le x^{0.45}} \frac1p - (\log\log x^{0.45} - \log\log x^{0.1})\big| \le 1.5$ (con $a = 0.01$ el segundo chequeo es degenerado: $x^a \approx 1$ y $\log\log x^a$ no representa la suma; por eso se usa $a = 0.1$) | 18 | 18 | 0 |
| D: identidad de escala de la franja (corrección 2 del doc 232): con $\varepsilon = 1/20$, $D_t = \lfloor\sqrt x/4\rfloor$, $Y_t = (x/D_t^2)^{1/4}$: $\frac{3D_t}{2 x^{1/2-\varepsilon/2}} \big/ \frac32 x^{\varepsilon/2} Y_t^{-2} \in [0.95, 1.05]$, $x = 2^k$, $k = 10..18$ | 9 | 9 | 0 |

Total: **1.291 generados = 1.291 chequeados, 0 fallos.** Los
chequeos usan regímenes finitos donde $\ell$ es pequeño y
$\varepsilon_N$ sería degenerado ($\ell^{-1/4} > 1/2$ para
$\ell < 16$): verifican identidades algebraicas, extremos y la
forma de los conteos, no la asintótica — la parte asintótica
del doc es §§1–6 [T]/[T-imp].

## 9. Veredicto por etiquetas y alcance

- **[T]** Las comparaciones de §0 con umbrales explícitos
  ($\ell \ge 55$ el que manda); (a): $rce \le
  N^{1-\varepsilon_N + 2\log\ell/\ell}$ con constante $2$
  explícita en el $O(\cdot)$, y $\mathcal B_{\varepsilon_N}$
  dentro de la celda (§1); el resto total
  $O\big(N^{1-\frac12\ell^{-1/4}}L^4\big) = o(N)$ (§3); los
  conteos de familias $\le X(1 + \log X)$ y $\le X(1 +
  \log X)^2$ (§§3, 6); la partición exacta
  $S_{(b)} = -\mathrm{Deb}(\mathcal D) - E^{**}$ y la forma
  cerrada de $E^{**}$ con $T < N^{\ell^{-1/3}} + 1$ sobre
  $\mathcal E^{**}$ (§6); la imposibilidad de la reagrupación
  firmada conservando primalidad (§7).
- **[T sobre T-imp]** (b) y (c): el descarte uniforme de
  $\mathcal B_{\varepsilon_N}$ con débito fino $\le
  4000 \cdot 2C_2 \cdot C_s \cdot N
  \frac{(\log\ell)^2}{\sqrt\ell}(1 + o(1))$ (§§2–4) y el
  descarte extendido de $\mathcal D$ con débito
  $O\big(C_s N \frac{(\log\ell)^2}{\ell^{1/3}}\big)$ (§6) —
  sin constantes implícitas dependientes de $\varepsilon_N$
  en ningún paso.
- **[T-imp]** La criba superior de dimensión 2 (existencia de
  $C_s$ absoluta); Mertens con $O(1)$ absoluto; el valor medio
  $G(R) = \frac{H(1)}{2}(\log R)^2(1 + o(1))$ que da
  $C_s \to 2$ en nuestra normalización (§5).
- **Constante de criba — estado final:** fuente precisa para
  el $8$ de Selberg en su normalización (Lichtman 2025, Tabla
  1; Wu 2004, p. 2); valor asintótico en la nuestra: $2$;
  **valor numérico a nivel finito en la normalización
  $(\log R)^{-2}$: PENDIENTE**, etiquetado en la corrección 1
  del doc 232. No se ha inventado ningún número.
- **[P]** La escala heurística $E^{**} \asymp
  2N\frac{(\log\ell)^2}{\ell^{4/3}}$ (§6).
- **[N]** Los cuatro chequeos de §8: 1.291 = 1.291, 0 fallos.
- **Alcance.** Descartado: toda familia de la celda (b) con
  $rce \le N^{1-\ell^{-1/3}}$ — en particular toda la subbanda
  $r \le N^{1/2-\ell^{-1/4}}$ con la tasa fina de §4. Abierto:
  la esquina $\mathcal E^{**}$ (que incluye el borde
  $r > N^{1/2-\varepsilon}$ del doc 232 con $ce$ grande), la
  celda (b) completa, (I229) en la esquina, y
  $\Delta_{\mathrm{sym}}$. **No se demuestra Goldbach**; la
  gráfica no se mueve (38 %).

*Documento local y privado. No publicado, no subido a GitHub ni
a Supabase, no enviado a ningún chat. El doc 206 y sus shards no
fueron tocados.*

---

## Reparaciones (auditoría de Dal, 2026-12-23)

Añadidas tras la revisión de Dal del doc 233 publicado
(commit e3d75b2), sin reescribir el cuerpo. Dal confirma que el
descarte asintótico se sostiene con dos reparaciones (R1, R2),
fija $C_s = 3$ (R3) y precisa el alcance de la frontera de §6
(R4). Verificación de Muse con chequeos [N] propios:
`g234/check234.py` (rc = 0; log en `g234/check234.log`;
totales compartidos con el doc 234: 1.279.837 generados =
1.279.837 chequeados, 0 fallos).

**Reparación 1 — el peso del resto es $\tau_3(d)\nu(d) \le
\tau_6(d)$, no $2^{\omega(d)}$. CONFIRMADA [T].** En la criba de
Selberg general el resto por familia no es
$\sum_{d \le R^2} 2^{\omega(d)}$ sino
$\sum_{d \le R^2} \tau_3(d)\,\nu(d)$, donde $\nu$ es la función
multiplicativa del setup de los docs 232/233 con
$\nu(p) = \nu_p \in \{1, 2\}$ (las raíces locales de la familia)
y soporte en $d$ cuadrado libre (el soporte de los pesos
$\Lambda^2$). **Desigualdad puntual [T]:** para $d$ cuadrado
libre, $\tau_3(d) = 3^{\omega(d)}$ (factor local
$\frac{(1+1)(1+2)}{2} = 3$), $\nu(d) = \prod_{p \mid d} \nu_p
\le 2^{\omega(d)}$, y $\tau_6(d) = 6^{\omega(d)}$ (factor local
$\binom{6}{5} = 6$); luego
$$\tau_3(d)\,\nu(d) \;\le\; 3^{\omega(d)} \cdot 2^{\omega(d)}
\;=\; 6^{\omega(d)} \;=\; \tau_6(d),$$
con **igualdad en el peor caso** $\nu_p = 2$ para todo $p$. Es
la desigualdad **puntual** la que sostiene el resto (no hace
falta apoyarse en la sumada); la versión sumada es corolario:
$\sum_{d \le x} \tau_3(d)\nu(d) \le \sum_{d \le x} \tau_6(d)
= \frac{x(\log x)^5}{120}(1 + o(1)) \ll x(\log x)^5$
[T-imp: serie de Dirichlet $\zeta(s)^6$]. Chequeos [N]:
puntual en los 1.215.876 $d$ cuadrados libres $\le 2\cdot10^6$
— igualdad $\tau_3 \cdot 2^{\omega} = \tau_6$ en **todos**, y
$\tau_3 \nu \le \tau_6$ también para una asignación mixta
$\nu_p \in \{1,2\}$; sanidad de la criba de $\tau_3, \tau_6$ en
18.120 potencias de primo; cocientes
$\sum_{d \le x}\tau_6(d)/(x(\log x)^5) = 0{,}02681$,
$0{,}02174$, $0{,}01879$, $0{,}01813$ en
$x = 10^4, 10^5, 10^6, 2\cdot10^6$, decrecientes hacia
$1/120 \approx 0{,}00833$ y todos $< 1$: la forma
$\sum_{d \le R^2}\tau_3\nu \le R^2(\log R^2)^5$ vale con
constante $1$ a estas escalas. **Consecuencia para el cuerpo:**
el resto por familia es $O\big(R^2(\log R)^5\big)$ (con
$(\log R^2)^5 = 32(\log R)^5$ absorbido en el $O(\cdot)$), y:
- en **§3**, el factor $(1 + \log R^2) \le \varepsilon_N L$ se
  sustituye por $(\log R^2)^5 \le L^5$: el resto total pasa de
  $O\big(N^{1-\frac12\ell^{-1/4}} L^4\big)$ a
  $O\big(N^{1-\frac12\ell^{-1/4}} L^8\big)$ — **L⁴ → L⁸**;
- en **§6**, el resto total pasa de
  $O\big(N^{1-\frac78\delta_0} L^5\big)$ a
  $O\big(N^{1-\frac78\delta_0} L^9\big)$ — **L⁵ → L⁹**;
- la frase de §5 «el resto por familia es
  $\sum_{d \le R^2} 2^{\omega(d)} \le R^2(1 + \log R^2)$» se lee
  con el mismo peso reparado.
**El ahorro de exponente sobrevive en ambos casos** [T]:
$N^{\frac12\ell^{-1/4}}$ y $N^{\frac78\ell^{-1/3}}$ dominan a
$L^8$ y $L^9$ respectivamente (pues
$L/\ell^{1/4} \gg \log L$ y $L/\ell^{1/3} \gg \log L$), así que
ambos restos siguen siendo $o(N)$ y ningún veredicto del doc
cambia.

**Reparación 2 — el suelo de $D$ y el significado de $T$.
CONFIRMADA [T].** (i) $D = \lfloor \sqrt N/Y^2 \rfloor \ge
\sqrt N/Y^2 - 1$; con $u := Y^2/\sqrt N = o(1)$,
$$\frac{2N}{3D} \;\le\; \tfrac23 \sqrt N\, Y^2 \cdot
\frac{1}{1-u} \;\le\; \tfrac23 \sqrt N\, Y^2 (1 + 3u)
\qquad (u \le \tfrac12),$$
de modo que el factor $(1 + 3u) = 1 + o(1)$ se absorbe en los
$o(1)$ ya presentes: toda aparición de la cota
$rce \le \frac23 N^{1-\varepsilon}Y^2$ (docs 232 §1 y 233 §1)
se lee con factor $\frac23(1 + o(1))$, y ningún uso posterior
(que es a precisión $N^{o(1)}$ o con la holgura explícita del
$\frac32$ recíproco) cambia. Chequeo [N]: la absorción
$-\log(1-u) \le \log(1+3u)$ con $u \le 1/2$ en la rejilla
$\ell \in \{9.5, 10, 12, 15, 20, 30, 50\}$: 7 = 7, 0 fallos.
(ii) $T(r,c,e)$ es la longitud del **intervalo ampliado** de
todas las soluciones enteras positivas de $rs + cef = N$ para
la familia, no necesariamente el subintervalo «real» recortado
por $rs \in J$ y $f > D$: exactamente,
$\#\{t\} = \lfloor (f_0 - 1)/r \rfloor + 1 \in
\big[\frac{N}{rce} - 2,\ \frac{N}{rce} + 1\big]$ [T], y los
puntos de la celda son un subconjunto de ese intervalo, que es
donde la criba se aplica. Chequeo [N]: 45.350 familias
($N = 2^{12}, 2^{14}$), generadas = chequeadas, 0 fallos.

**Reparación 3 — $C_s = 3$ basta, asintótica y uniformemente.
CONFIRMADA [T sobre T-imp], sin umbral finito.** Sea $G_0(R)$
la suma de Selberg con $\nu_2 = 1$, $\nu_p = 2$ ($p$ impar):
$h_0(2) = 1$, $h_0(p) = \frac{2}{p-2}$, soporte cuadrado libre.
Su producto de Euler da
$\prod_p (1 - \frac1p)^2 (1 + h_0(p)) = \frac12 \cdot
\frac{1}{C_2}$ (el factor $\frac12$ es $p = 2$; el resto es
$\prod_{p \ge 3} \frac{(p-1)^2}{p(p-2)} = 1/C_2$), luego por el
valor medio estándar de funciones multiplicativas [T-imp]
$$G_0(R) \;=\; \frac{(\log R)^2}{2} \cdot \frac{1}{2C_2}\,
\big(1 + o(1)\big) \;=\; \frac{(\log R)^2}{4C_2}\big(1 + o(1)\big).$$
Chequeo [N]: $\rho(R) := G_0(R) \cdot 4C_2/(\log R)^2 =
1{,}8955$, $1{,}6675$, $1{,}5316$, $1{,}4418$ en
$R = 10^3, 10^4, 10^5, 10^6$, estrictamente decreciente con
$(\rho - 1)\log R \approx 6{,}19, 6{,}15, 6{,}12, 6{,}10$ —
consistente con $\rho \to 1$ a tasa $O(1/\log R)$. Para la
familia: $G(r,c,e) \ge G_0^{\mathrm{excl}}(R)$ [T] (los
términos con $\gcd(d, rce) = 1$ coinciden con los de $G_0$ y
los demás son $\ge 0$), y excluir $r, c, e$ de $G_0$ cuesta
$$G_0 - G_0^{\mathrm{excl}} \;\le\; \sum_{p \in \{r,c,e\}}
h_0(p)\, G_0(R) \;=\; \sum_{p \in \{r,c,e\}} \frac{2}{p-2}
G_0(R) \;\le\; \frac{6}{z-2} G_0(R) \qquad [T],$$
pues cada $d$ divisible por $p$ aporta
$h_0(p) \sum_{d' \le R/p,\, p \nmid d'} h_0(d') \le h_0(p)
G_0(R)$. Chequeo [N] a $R = 10^6$: costes medidos $0{,}57866
\le 1{,}28889$ (tripleta $\{5,7,11\}$, cota vacua $> 1$ pero
desigualdad cierta), $0{,}02976 \le 0{,}05905$
($\{101,103,107\}$), $0{,}00195 \le 0{,}00593$
($\{1009,1013,1019\}$); y
$(\log R)^2/(G_{\mathrm{fam}} \mathfrak S_2) = 1{,}2620$,
$1{,}3676$, $1{,}3844$ en las tres tripletas. Como
$\mathfrak S_2(r,c,e) \ge 2C_2$ y
$G \ge G_0\big(1 - \frac{6}{z-2}\big)$, el término principal
cumple
$$\frac{T}{G} \;\le\; \frac{4C_2}{2C_2} \cdot
\frac{\mathfrak S_2\, T}{(\log R)^2}\, \big(1 + o(1)\big)
\;=\; 2\,\frac{\mathfrak S_2 T}{(\log R)^2}\big(1 + o(1)\big)
\;\le\; 3\,\frac{\mathfrak S_2 T}{(\log R)^2}
\quad (R \text{ grande}),$$
uniformemente en la familia. **Estado de $C_s$ tras esta
reparación:** $C_s = 3$ es válido asintóticamente y con
uniformidad en $(r,c,e)$; lo que sigue **pendiente** es un
umbral finito explícito $R_0$ a partir del cual $C_s = 3$
vale — la asintótica de $G_0$ prueba el principal uniforme,
no un umbral finito. La línea de §5 y de §9 «valor numérico a
nivel finito: PENDIENTE» se lee ahora así: pendiente el
$R_0$ explícito, no el valor asintótico uniforme, que es
$C_s = 3$ (y el límite $C_s \to 2$ de §5 es el mismo hecho con
el $(1 + o(1))$ desplegado).

**Reparación 4 — la frontera $\delta \gg \frac{\log\ell}
{\sqrt\ell}$ es del mayorante global de §6, no de toda criba.
CONFIRMADA como precisión de alcance [T, por inspección de
§6].** En §6 el débito de $\mathcal D$ se acotó con las sumas
**globales** $\sum_r \frac{\log r}{r} \le \frac L2$ y
$\sum_{c,e} \frac{1}{ce} \le 40\frac{(\log\ell)^2}{\ell}$ sobre
todo $\mathcal D$ a un único nivel $R_{\delta_0}$, dando
$\mathrm{Deb}(\mathcal D) \lesssim C_s N
\frac{(\log\ell)^2}{\ell\delta_0^2}$, que es $o(N)$ si y solo
si $\delta_0 \gg \frac{\log\ell}{\sqrt\ell}$. Esa frontera es
un artefacto de ese mayorante: cargando a cada banda diádica
de $\delta$ su propia suma de Mertens ($\delta_0 L$ en vez de
$L/2$), la frontera se mueve a $\delta \gg
\frac{(\log\ell)^2}{\ell}$ — es el doc 234. Ninguna afirmación
de §6 sobre $\mathcal E^{**}$ cambia: $\mathcal E^{**}$ sigue
siendo el primer término exacto no acotado **por el método de
§6**; el doc 234 lo estrecha a la esquina
$\delta < (\log\ell)^3/\ell$ (con la salvedad de umbral
registrada allí: el estrechamiento es efectivo para
$\ell > \ell_0 \approx 4{,}183 \cdot 10^4$).
