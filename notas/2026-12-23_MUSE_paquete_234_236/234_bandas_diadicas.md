# Doc 234 — Bandas diádicas en el déficit real $\delta = \log(N/(rce))/L$: el descarte llega a $rce \le N^{1-\delta_{\min}}$, $\delta_{\min} = (\log\ell)^3/\ell$, con débito $O(N/\log\ell)$, y la esquina nueva

2026-12-23 · Muse. Encargo único de Dal (2026-12-23 13:46 EST),
tras su auditoría del doc 233 (reparaciones R1–R4 anexas a ese
doc; este doc usa el resto ya reparado: peso $\tau_3(d)\nu(d)
\le \tau_6(d)$, y $C_s = 3$ asintótico uniforme de R3).
**Prohibido usar BV para el perfil; prohibidos contramodelos/LP
y barridos con $z$ fijo; sin promedios sobre $N$.** No se repite
la celda (2,3) ni la de dos semiprimos. **Privado; no publicado,
no subido, no enviado. El doc 206 no se toca. La gráfica no se
mueve (38 %). No se demuestra Goldbach.** Etiquetas: [T]
teorema / verificación exacta · [T-imp] teorema estándar
importado, citado con sus hipótesis · [P] plausible declarado ·
[N] chequeo numérico de identidades exactas · [H] hipótesis.

**Veredicto en una línea.** **PROBADO** [T sobre T-imp]: por
bandas diádicas del déficit real
$\delta(r,c,e) := \frac{\log(N/(rce))}{L} \in [\delta_0,
2\delta_0)$, cada banda tiene débito
$\le 10240 \cdot 2C_2 \cdot C_s \cdot
N\frac{(\log\ell)^2}{\ell\delta_0}(1 + o(1))$ y resto
$O\big(N^{1-\frac78\delta_0} L^9\big)$; sumando desde
$\delta_{\min} = \frac{(\log\ell)^3}{\ell}$, la región
$\mathcal D' := \{rce \le N^{1-\delta_{\min}}\}$ queda
descartada con débito total $O\big(N/\log\ell\big) = o(N)$.
**Salvedad de umbral (verificada, §5):** $\mathcal D' \supseteq
\mathcal D$ del doc 233 si y solo si
$\delta_{\min} \le \ell^{-1/3}$, lo que ocurre solo para
$\ell > \ell_0 \approx 4{,}183 \cdot 10^4$ (cruce
$(\log\ell)^3 = \ell^{2/3}$); para $\ell < \ell_0$,
$\mathcal D' \subsetneq \mathcal D$ y la ganancia de este doc
es la **tasa** $O(N/\log\ell)$ sobre $\mathcal D'$, no la
región. La esquina nueva es
$\mathcal K := \{rce > N^{1-\delta_{\min}}\}$; el intento
conjunto en $(\log r, \log ce)$ (§7) acota su conteo ponderado
con ganancia real $\asymp \frac{1}{2\delta_{\min}}$ sobre el
producto de marginales, pero **no** la descarta: el primer
término exacto no controlado es $E^{***}(N)$ (§7), de escala
heurística $\asymp 2N\frac{(\log\ell)^5}{\ell^2}$ [P].

---

## 0. Setup y bandas

Parámetros del proyecto (docs 228/232/233): $L = \log N$,
$\ell = \log\log N$, $z = e^{L/\ell^2}$,
$Y = \exp(L\log\ell/\ell)$, $D = \lfloor\sqrt N/Y^2\rfloor$,
$N = 2^k$, celda (b): $n = rs$, $N - n = cef$, $z < r \le D$,
$s > D$ primo, $z < c < e \le D < f$ primo, $D < ce \le
\frac{2N}{3D}$, peso exacto $T(n)T(N-n) = -\log r \cdot \log f$
(doc 228 §1, [T]). Familias $(r,c,e)$ con formas
$s(t) = s_0 + cet$, $f(t) = f_0 - rt$ sobre el intervalo
ampliado de longitud $T(r,c,e)$ con
$$\frac{N}{rce} - 2 \;\le\; T(r,c,e) \;\le\; \frac{N}{rce} + 1
\qquad [T]$$
(reparación R2 del doc 233; chequeo [N]: §8, E1). Raíces
locales $\nu_p \in \{1,2\}$ y
$\mathfrak S_2(r,c,e) = 2C_2\prod_{p \in \{r,c,e\}}(1 +
\frac{1}{p-2}) \le 2C_2(1 + o(1))$ uniformes (doc 232 §2, [T]).
Sumas armónicas (doc 232 §4, [T]):
$\sum_{c,e} \frac{1}{ce} \le 40\frac{(\log\ell)^2}{\ell}(1 +
o(1))$.

**El déficit real.** Para cada familia,
$\delta = \delta(r,c,e) := \frac{\log(N/(rce))}{L} \in
(0, \frac12)$: mide la longitud logarítmica real del intervalo,
$T \asymp N^\delta$. El doc 233 descartó $\delta \ge
\ell^{-1/3}$ con un mayorante global. Aquí se descompone en
**bandas diádicas**
$$\mathcal B(\delta_0) := \{(r,c,e) \text{ de la celda} :
\delta_0 \le \delta(r,c,e) < 2\delta_0\}, \qquad
\delta_0 = 2^j \delta_{\min},\ j = 0, 1, 2, \dots$$
con $\delta_{\min} := \frac{(\log\ell)^3}{\ell}$. En
$\mathcal B(\delta_0)$: $N^{1-2\delta_0} < rce \le
N^{1-\delta_0}$ y $N^{\delta_0} \le \frac{N}{rce} < N^{2\delta_0}$.

## 1. La suma de Mertens por banda: $\delta_0 L + O(1)$, no $L/2$ [T sobre T-imp]

Fijado $ce$, la condición de banda sobre $r$ es
$\log r \in \big((1 - 2\delta_0)L - \log ce,\
(1-\delta_0)L - \log ce\big]$: un intervalo de longitud
$\delta_0 L$ en escala logarítmica (razón multiplicativa
$N^{\delta_0}$), intersectado con el rango de la celda
$(z, D]$, lo que solo lo acorta. Por Mertens [T-imp]
$\sum_{p \le x} \frac{\log p}{p} = \log x + S(x)$ con
$S(x) \to E$ ($E \approx -1{,}33258$ la constante de Mertens
para $\sum \frac{\log p}{p}$) y $S$ acotada por una constante
absoluta:
$$\sum_{r \in \mathcal B(\delta_0),\, ce\ \mathrm{fijo}}
\frac{\log r}{r} \;=\; S(b) - S(a) + \log\frac{b}{a}
\;\le\; \delta_0 L + C_M' \qquad [T\ \text{sobre T-imp}],$$
donde $C_M' := \sup_{x,y} |S(x) - S(y)|$ es **absoluta** (no
depende de $\delta_0$, $ce$ ni $N$). Chequeo [N] (§8, D):
$\max_x |S(x)| = 1{,}3324$ en la rejilla hasta $10^7$ (206
puntos), y las desviaciones de banda medidas
$|\sum_{\mathrm{banda}} \frac{\log p}{p} - \delta_0\log X|
\le 0{,}4295 \le 2\max|S| = 2{,}6648$ en 6 casos: la forma
$\delta_0 L + C_M'$ con $C_M' \le 2{,}67$ a las escalas
medidas. **Extremos:** como $\delta_0 \ge \delta_{\min}$,
$\delta_0 L \ge \delta_{\min} L = L(\log\ell)^3/\ell \to
\infty$ (chequeo [N]: §8, F), luego $C_M'$ se absorbe:
$\sum \le \delta_0 L\,(1 + o(1))$ con tasa absoluta. Es la
ganancia central del doc: el mayorante global del doc 233
cargaba $\sum_r \frac{\log r}{r} \le \frac L2$ a **todas** las
familias; la banda solo paga su propio ancho $\delta_0 L$.

## 2. Nivel por banda [T]

En $\mathcal B(\delta_0)$, por §0:
$T(r,c,e) \ge \frac{N}{rce} - 2 \ge N^{\delta_0} - 2 \ge
\frac12 N^{\delta_0}$ para $N^{\delta_0} \ge 4$. Con el nivel
de la banda $R := N^{\delta_0/16}$:
$$R^2 = N^{\delta_0/8} \;\le\; T^{1/4}, \qquad
(\log R)^2 = \frac{\delta_0^2 L^2}{256} \qquad [T],$$
pues $T^{1/4} \ge \big(\frac12 N^{\delta_0}\big)^{1/4} =
2^{-1/4} N^{\delta_0/4} \ge N^{\delta_0/8}$ en cuanto
$N^{\delta_0/8} \ge 2^{1/4}$: holgura de exponente
$\delta_0/4 - \delta_0/8 = \delta_0/8$, explícita. La hipótesis
de la criba importada (doc 233 §2, con el resto reparado por
R1) se cumple familia a familia dentro de la banda.

## 3. Término principal de la banda [T sobre T-imp]

Por familia [T sobre T-imp] (criba superior de dimensión 2,
doc 232 §3 / doc 233 §2; $C_s = 3$ válido asintótica y
uniformemente por la reparación R3 del doc 233):
$$\#\{t : s(t), f(t) \text{ primos}\} \;\le\;
C_s\, \mathfrak S_2\, \frac{T}{(\log R)^2} \;+\;
\text{resto (§4)}.$$
Ponderando por $\log r \cdot \log f \le \log r \cdot L$,
usando $T \le \frac{N}{rce}\big(1 + \frac{rce}{N}\big)$ con
$\frac{rce}{N} \le N^{-\delta_0}$, $\mathfrak S_2 \le
2C_2\big(1 + \frac{3}{z-2}\big)$, $(\log R)^{-2} =
\frac{256}{\delta_0^2 L^2}$, y sumando con §1 y la suma en
$(c,e)$ del doc 232 §4:
$$\mathrm{Deb}\big(\mathcal B(\delta_0)\big) \;\le\;
C_s \cdot 2C_2 \cdot \frac{256}{\delta_0^2 L^2} \cdot L \cdot
N \cdot 40\,\frac{(\log\ell)^2}{\ell} \cdot
\big(\delta_0 L + C_M'\big)\,\big(1 + o(1)\big)$$
$$=\; \underbrace{10240 \cdot 2C_2}_{\approx\;1{,}352\cdot
10^4} \cdot C_s \cdot N\,\frac{(\log\ell)^2}{\ell\,\delta_0}\,
\big(1 + o(1)\big) \qquad [T\ \text{sobre T-imp}],$$
con $(1 + o(1))$ de tasa $\le \frac{3}{z-2} + N^{-\delta_0} +
\frac{C_M'}{\delta_0 L}$: absoluta. Con $C_s = 3$ (R3):
constante $\approx 4{,}06 \cdot 10^4$. Es la forma pedida:
principal de banda $O\big(N\frac{(\log\ell)^2}{\ell\delta_0}\big)$,
con la constante absoluta explicitada salvo el $C_s$ ya fijado
por R3 (asintótico, sin $R_0$ finito: ver el anexo del doc 233).

## 4. Resto de la banda con el peso reparado $\tau_6$ [T]

Por familia, el resto de la criba es
$\sum_{d \le R^2} \tau_3(d)\nu(d) \le \sum_{d \le R^2}
\tau_6(d) \le R^2 (\log R^2)^5 (1 + o(1))$ [T puntual +
T-imp sumado; reparación R1 del doc 233, chequeos A/B de §8],
con $\log R^2 = \frac{\delta_0 L}{8} \le \frac L8$. El número
de familias de la banda es
$\#\mathcal B(\delta_0) \le \#\{(a,b,c) \in \mathbb Z^3 :
abc \le N^{1-\delta_0}\} \le N^{1-\delta_0}(1 + L)^2$
[T elemental; doc 233 §8 chequeo B]. Ponderando por
$\log r \cdot \log f \le L^2$:
$$\text{resto}\big(\mathcal B(\delta_0)\big) \;\le\;
N^{1-\delta_0}(1+L)^2 \cdot N^{\delta_0/8} \cdot
\Big(\frac{\delta_0 L}{8}\Big)^5 \cdot L^2\,(1 + o(1))
\;=\; O\!\Big(N^{\,1-\frac78\delta_0} L^9\Big)
\qquad [T],$$
la forma pedida por Dal, con el peso $\tau_6$ ya incluido
(sin él, el mismo cálculo daría $L^5$ en vez de $L^9$: la
reparación R1 cuesta exactamente $L^4$ también aquí, y el
ahorro $\frac78\delta_0$ en el exponente la absorbe).

## 5. Suma diádica desde $\delta_{\min}$: $O(N/\log\ell)$ [T sobre T-imp]

Sea $J := \big\lceil \log_2 \frac{\max(\ell^{-1/3},\
2\delta_{\min})}{\delta_{\min}} \big\rceil$, de modo que las
bandas $\mathcal B(2^j\delta_{\min})$, $j = 0, \dots, J-1$,
cubren todo $\delta \ge \delta_{\min}$ hasta pasado el borde
del doc 233 (para $\delta \ge 2^{J-1}\delta_{\min}$ el débito
ya está cubierto por el doc 233 o por bandas aún más anchas
con cotas mejores; la suma se domina igual). Principal total:
$$\sum_{j=0}^{J-1} 10240 \cdot 2C_2 \cdot C_s \cdot
N\,\frac{(\log\ell)^2}{\ell\,\delta_{\min} 2^j}\,
\big(1 + o(1)\big) \;\le\; 2 \cdot 10240 \cdot 2C_2 \cdot
C_s \cdot N\,\frac{(\log\ell)^2}{\ell\,\delta_{\min}}\,
\big(1 + o(1)\big)$$
$$=\; 20480 \cdot 2C_2 \cdot C_s \cdot
\frac{N}{\log\ell}\,\big(1 + o(1)\big) \;=\;
O\!\Big(\frac{N}{\log\ell}\Big) \qquad [T\ \text{sobre
T-imp}],$$
porque $\frac{(\log\ell)^2}{\ell\,\delta_{\min}} =
\frac{(\log\ell)^2}{\ell} \cdot \frac{\ell}{(\log\ell)^3} =
\frac{1}{\log\ell}$: **la suma geométrica está dominada por
la banda menor**, con factor $\sum_j 2^{-j} < 2$ exacto.
Resto total: dominado también por la banda menor,
$$\sum_{j=0}^{J-1} O\!\Big(N^{1-\frac78\delta_{\min}2^j}
L^9\Big) \;\le\; (J+1)\, O\!\Big(N^{1-\frac78\delta_{\min}}
L^9\Big) \;=\; o(N) \qquad [T],$$
pues $J + 1 \ll \ell$ y
$N^{\frac78\delta_{\min}} = \exp\big(\frac78
L\frac{(\log\ell)^3}{\ell}\big)$ domina a $(J+1)L^9$: la
condición $\frac78\delta_{\min} L > 10\ell$ se cumple con
margen exponencial en cuanto $\ell \ge 60$ (chequeo [N]: §8,
F, en forma logarítmica). Conclusión:
$$\boxed{\;\Big|\mathrm{Deb}\big(\mathcal D'\big)\Big|
\;=\; O\!\Big(\frac{N}{\log\ell}\Big) \;=\; o(N), \qquad
\mathcal D' := \{rce \le N^{1-\delta_{\min}}\}\;}
\qquad [T\ \text{sobre T-imp}].$$

**Salvedad de umbral — qué significa «estrechar la esquina»,
con exactitud [T + N].** $\delta_{\min} = \frac{(\log\ell)^3}
{\ell}$ frente al $\delta_0 = \ell^{-1/3}$ del doc 233:
$\frac{\delta_{\min}}{\ell^{-1/3}} =
\frac{(\log\ell)^3}{\ell^{2/3}} \to 0$, pero el cruce
$(\log\ell)^3 = \ell^{2/3}$ está en
$\log\ell = u_0 = 10{,}6414$, i.e.
$\ell_0 = e^{u_0} \approx 4{,}183 \cdot 10^4$ (chequeo [N]:
§8, F, bisección a 80 iteraciones). Por tanto:
- **$\ell > \ell_0$:** $\delta_{\min} < \ell^{-1/3}$,
  $\mathcal D' \supsetneq \mathcal D$: la esquina del doc 233
  se estrecha de verdad, a $\delta < \delta_{\min}$.
- **$\ell < \ell_0$:** $\delta_{\min} > \ell^{-1/3}$,
  $\mathcal D' \subsetneq \mathcal D$: no hay región nueva
  (el doc 233 ya descartaba más), pero este doc da sobre
  $\mathcal D'$ la tasa mejor $O(N/\log\ell)$ con prueba
  directa por bandas.
En ambos regímenes la partición exacta de la celda (b) es
$$S_{(b)}(N) \;=\; -\,\mathrm{Deb}\big(\mathcal D'\big) \;-\;
E^{***}(N) \qquad [T\ \text{como identidad}],$$
con $E^{***}$ el débito sobre la esquina
$\mathcal K := \{rce > N^{1-\delta_{\min}}\}$ (§7). Para
$\ell < \ell_0$ la esquina operativa sigue siendo la
$\mathcal E^{**}$ del doc 233 (más pequeña); $E^{***}$ es el
primer término no controlado **por el método de bandas**.

## 6. Observación: el margen de $\delta_{\min}$ y la frontera real del método de bandas [T]

Las tres condiciones que el argumento de bandas necesita de
$\delta_0$ son: (i) principal $o(N)$:
$\frac{(\log\ell)^2}{\ell\delta_0} \to 0$, i.e.
$\delta_0 \gg \frac{(\log\ell)^2}{\ell}$; (ii) resto $o(N)$:
$\delta_0 L \gg \ell$; (iii) nivel y absorción de Mertens:
$\delta_0 L \to \infty$. La (i) es la que manda.
$\delta_{\min} = (\log\ell) \cdot \frac{(\log\ell)^2}{\ell}$
está un factor $\log\ell$ por encima de la frontera (i): el
mismo argumento, sin cambiar una línea, da para todo
$\omega(\ell) \to \infty$ el descarte de
$\{\delta \ge \omega \frac{(\log\ell)^2}{\ell}\}$ con débito
$O(N/\omega)$. La frontera del método de bandas es por tanto
$\delta \asymp \frac{(\log\ell)^2}{\ell}$ (salvo el factor
$\omega$): ahí el principal de la banda menor es $\asymp
C_s N$, no $o(N)$. Compárese con la reparación R4 del doc
233: la frontera $\frac{\log\ell}{\sqrt\ell}$ era del
mayorante global; la de bandas es
$\frac{(\log\ell)^2}{\ell}$, estrictamente más fina como
escala (aunque, por el cruce de §5, su ventaja sobre
$\ell^{-1/3}$ también solo se materializa a $\ell$ grande).
Nada de esto acota $E^{***}$ por abajo: es la frontera de
**este** mayorante, no de la celda.

## 7. El borde nuevo $\delta < \delta_{\min}$: intento conjunto en $(\log r, \log ce)$

**El conteo conjunto [T].** Sea
$\mathcal K = \{(r,c,e) : \delta(r,c,e) < \delta_{\min}\}$ y
$$B \;:=\; \sum_{(r,c,e) \in \mathcal K} \frac{\log r}{rce}
\;=\; \sum_{(c,e)} \frac{1}{ce} \sum_{\substack{r \le D\\
\log r \,>\, (1-\delta_{\min})L \,-\, \log ce}}
\frac{\log r}{r}.$$
Para $(c,e)$ fijo, la suma interior es sobre el intervalo
$\log r \in \big((1-\delta_{\min})L - \log ce,\ \log D\big]$,
de longitud $\big(\log D - (1-\delta_{\min})L + \log
ce\big)_+$; por Mertens [T-imp] es
$\le \big(L\delta_{\min} + \eta - 2\log Y\big)_+ + C_M'$,
donde $\eta := \log ce - \frac L2 \le \log\frac23 + 2\log Y$
y se usa $\log D = \frac L2 - 2\log Y + O(1/L)$ (con el suelo
de $D$ absorbido por R2). Acotando
$\big(L\delta_{\min} + \eta - 2\log Y\big)_+ \le
L\delta_{\min} + (\eta)_+$ y sumando con
$\sum_{c,e} \frac{1}{ce} \le 40\frac{(\log\ell)^2}{\ell}(1 +
o(1))$ y $(\eta)_+ \le 2\log Y$:
$$B \;\le\; \underbrace{40\,L\,\frac{(\log\ell)^5}{\ell^2}}_{
L\delta_{\min}\,\cdot\, 40\frac{(\log\ell)^2}{\ell}}
\;+\; \underbrace{80\,L\,\frac{(\log\ell)^3}{\ell^2}}_{
2\log Y\,\cdot\, 40\frac{(\log\ell)^2}{\ell}}
\;+\; \underbrace{40\,C_M'\,\frac{(\log\ell)^2}{\ell}}_{
\text{Mertens}} \;=\; 40\,L\,\frac{(\log\ell)^5}{\ell^2}\,
\big(1 + o(1)\big) \qquad [T].$$
**La ganancia conjunta es real:** el producto de marginales
sin justificar daría
$B \le \big(\sum_r \frac{\log r}{r}\big)
\big(\sum_{c,e} \frac{1}{ce}\big) \le \frac L2 \cdot
40\frac{(\log\ell)^2}{\ell} = 20L\frac{(\log\ell)^2}{\ell}$;
el conteo conjunto mejora ese mayorante por el factor
$\frac{20L(\log\ell)^2/\ell}{40L(\log\ell)^5/\ell^2} =
\frac{1}{2\delta_{\min}} \to \infty$ [T]: la anchura de la
esquina en la dirección $\log r + \log ce$ sí se cobra,
exactamente el factor $\delta_{\min}$ que el producto de
marginales desperdicia. Chequeo [N] del mecanismo (§8, G):
225 pares $(c,e)$ a escala juguete, 0 fallos. En
consecuencia $\sum_{\mathcal K} (\log r)\, T(r,c,e) \le
\frac53 N B \ll NL\frac{(\log\ell)^5}{\ell^2}$ [T] (con
$T \le \frac53\frac{N}{rce}$ en $\mathcal K$, pues
$\frac{N}{rce} > \frac32$).

**Por qué no cierra [T].** (i) *Conversión trivial:*
$E^{***} \le (\max \log f) \sum_{\mathcal K} (\log r) T \le
\frac53 N L B \ll NL^2\frac{(\log\ell)^5}{\ell^2}$: pierde el
factor $L^2\frac{(\log\ell)^5}{\ell^2} \to \infty$ frente a
$N$. El conteo conjunto da la masa de **intervalos**, no la
de pares primos: falta exactamente la densidad
$(\log T)^{-2}$ de la pareja $(s(t), f(t))$. (ii) *Criba en
$\mathcal K$:* $T$ baja hasta $\frac32$ en la esquina
($rce \to \frac{2N}{3}$), así que un nivel uniforme sobre
$\mathcal K$ es $R = O(1)$ y $(\log R)^2$ no ahorra nada;
trocear $\mathcal K$ por bandas de $\delta$ reproduce §3 con
$\delta_1 < \delta_{\min}$, cuyo principal
$O\big(N\frac{(\log\ell)^2}{\ell\delta_1}\big)$ deja de ser
$o(N)$ al llegar a $\delta_1 \asymp
\frac{(\log\ell)^2}{\ell}$ (§6); y el resto muere por conteo:
$\#\mathcal K = N^{1-o(1)}$ [T, mismo argumento del doc 233
§6], así que cualquier $R = N^c$, $c > 0$, suma resto $\gg N$.
(iii) *Reagrupación con signo:* imposible conservando la
primalidad de $s$ y $f$ (doc 233 §7, [T]); no se reintenta.
**No se declara cierre ni por mero ancho ni por
permutación.**

**Primer término exacto no controlado.**
$$\boxed{\;E^{***}(N) \;=\; \sum_{(r,c,e) \in \mathcal K}
\log r \sum_{t \in I(r,c,e)} \log f(t)\;
\mathbf 1[s(t) \in \mathbb P]\,\mathbf 1[f(t) \in \mathbb P]\;}
\qquad [T\ \text{como identidad}],$$
$$\mathcal K = \Big\{(r,c,e) :\ z < r \le D,\ z < c < e \le
D,\ D < ce \le \tfrac{2N}{3D},\ rce >
N^{1-\delta_{\min}}\Big\}, \qquad \tfrac32 \le T(r,c,e) <
N^{\delta_{\min}} + 1\ \ [T].$$
Escala heurística [P]: extrapolando la densidad del doc 233
§6 ($E^{**} \asymp 2\delta_0 N\frac{(\log\ell)^2}{\ell}$ por
unidad de $\delta$), $E^{***} \asymp
2\delta_{\min} N\frac{(\log\ell)^2}{\ell} =
2N\frac{(\log\ell)^5}{\ell^2} = o(N)$ — **no demostrado**.
Lo que bastaría: una cota de pares primos en las dos
progresiones simultáneas en intervalos de longitud
$N^\delta$ con $\delta < \delta_{\min}$ y ahorro
$(\log R)^2 \asymp (\log T)^2$ a nivel útil — es (I229)
restringida a la esquina, fuera de las reglas (sin BV) y no
demostrada. El blanco sigue siendo el débito real $E^{***}$
con $s, f$ primos; no se ha sustituido por ningún
contramodelo.

## 8. Chequeos [N] — cobertura declarada

Script: `g234/check234.py` (rc = 0; salida en
`g234/check234.log`). Identidades exactas, conteos mecánicos
y sanidad de constantes a escala finita; generados =
chequeados por línea, sin submuestreo silencioso. Los
chequeos A–C2 sustentan las reparaciones R1 y R3 del anexo
del doc 233; D–G sustentan este doc.

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| A (R1 puntual): $\tau_3(d)\nu(d) \le \tau_6(d)$ para todo $d$ cuadrado libre $\le 2\cdot10^6$, con $\nu \equiv 2$ (igualdad en **todos**: $\tau_3 2^\omega = \tau_6$) y con asignación mixta $\nu_p \in \{1,2\}$; mecanismo $\tau_3 = 3^\omega$, $\tau_6 = 6^\omega$ verificado | 1.215.876 | 1.215.876 | 0 |
| B0 (sanidad): $\tau_3(p^a), \tau_6(p^a)$ de la criba contra $\frac{(a+1)(a+2)}{2}$, $\binom{a+5}{5}$ en potencias de primo $\le 2\cdot10^5$ | 18.120 | 18.120 | 0 |
| B (R1 sumado): cocientes $\sum_{d\le x}\tau_6(d)/(x(\log x)^5) = 0{,}02681 / 0{,}02174 / 0{,}01879 / 0{,}01813$ en $x = 10^4/10^5/10^6/2\cdot10^6$, decrecientes hacia $1/120$, todos $< 1$; y $\sum_{\mathrm{sqf}}\tau_3 2^\omega = \sum_{\mathrm{sqf}}\tau_6 \le \sum_{\mathrm{todo}}\tau_6$ | 4 | 4 | 0 |
| C1 (R3): $\rho(R) = G_0(R)\,4C_2/(\log R)^2 = 1{,}8955 / 1{,}6675 / 1{,}5316 / 1{,}4418$ en $R = 10^3/10^4/10^5/10^6$, estrictamente decreciente, $(\rho-1)\log R \approx 6{,}1$ constante: $G_0 \sim \frac{(\log R)^2}{4C_2}$ con tasa $O(1/\log R)$ | 4 | 4 | 0 |
| C2 (R3): coste de exclusión de $\{r,c,e\}$ a $R = 10^6$: $0{,}57866 \le 1{,}28889$ ($\{5,7,11\}$), $0{,}02976 \le 0{,}05905$ ($\{101,103,107\}$), $0{,}00195 \le 0{,}00593$ ($\{1009,1013,1019\}$); $G_{\mathrm{fam}} \ge G_0^{\mathrm{excl}}$ en las tres; $(\log R)^2/(G_{\mathrm{fam}}\mathfrak S_2) = 1{,}2620 / 1{,}3676 / 1{,}3844 \le 3$ | 3 | 3 | 0 |
| D1 (Mertens): $\max |S(x)| = 1{,}3324$, $S(x) = \sum_{p\le x}\frac{\log p}{p} - \log x$, rejilla de 206 puntos hasta $10^7$ | 206 | 206 | 0 |
| D2 (banda): $|\sum_{\mathrm{banda}}\frac{\log p}{p} - \delta_0\log X| \le 0{,}4295 \le 2\max|S| = 2{,}6648$ en 6 bandas $(X, \alpha, \delta_0)$ | 6 | 6 | 0 |
| E1 (R2, extremos): longitud del intervalo ampliado en $[\frac{N}{rce} - 2, \frac{N}{rce} + 1]$, familias con $c < e$, $ce \le \frac{2N}{3}$, $N = 2^{12}, 2^{14}$ | 45.350 | 45.350 | 0 |
| E2 (R2, suelo de $D$): absorción $-\log(1-u) \le \log(1+3u)$ con $u = Y^2/\sqrt x \le 1/2$, rejilla $\ell \in \{9.5, 10, 12, 15, 20, 30, 50\}$ | 7 | 7 | 0 |
| F (diádica y umbrales): suma geométrica $\sum_j \frac{(\log\ell)^2}{\ell\delta_{\min}2^j} \le \frac{2}{\log\ell}$, condición logarítmica del resto $\frac78\delta_{\min} L > 9\ell + \log(J+2)$, y absorción $\delta_{\min} L \ge 100$, en 9 valores de $\ell \in [60, 10^6]$ (4 sub-chequeos c/u); cruce $(\log\ell)^3 = \ell^{2/3}$ por bisección: $u_0 = 10{,}6414$, $\ell_0 \approx 4{,}183\cdot10^4$; $\delta_{\min} < \ell^{-1/3}$ solo sobre $\ell_0$ (cierto en 4 de los 9 puntos, falso en 5: registrado, no ocultado) | 36 | 36 | 0 |
| G (esquina conjunta, juguete): $\sum_{r: \log r \in ((1-\delta)L - \log ce, \log D_t]} \frac{\log r}{r} \le \big(\log D_t - (1-\delta)L + \log ce\big)_+ + C_M$ con $C_M = 2{,}6648$ medida en D1, $\delta = 0{,}12$, $D_t = \lfloor\sqrt N/3\rfloor$, $N = 2^{16}, 2^{18}$ | 225 | 225 | 0 |

Total: **1.279.837 generados = 1.279.837 chequeados, 0
fallos.** Los chequeos verifican identidades, extremos,
constantes y la forma de las sumas; la parte asintótica es
§§1–7 [T]/[T-imp]. Los regímenes de juguete (F, G) tienen
$\ell$ o $\delta$ degenerados respecto al régimen del doc y
solo sustentan el álgebra y los mecanismos, no la asintótica.

## 9. Veredicto por etiquetas y alcance

- **[T]** La longitud del intervalo ampliado y el déficit
  $\delta$ (§0, con R2); el nivel por banda con holgura
  $\delta_0/8$ (§2); el resto por banda
  $O\big(N^{1-\frac78\delta_0}L^9\big)$ con el peso $\tau_6$
  (§4); la suma diádica dominada por la banda menor y el
  resto total $o(N)$ (§5); la salvedad de umbral con
  $\ell_0 \approx 4{,}183\cdot10^4$ (§5); la frontera del
  método de bandas $\delta \asymp \frac{(\log\ell)^2}{\ell}$
  (§6); el conteo conjunto $B \le
  40L\frac{(\log\ell)^5}{\ell^2}(1 + o(1))$ con ganancia
  $\frac{1}{2\delta_{\min}}$ sobre el producto de marginales,
  y las tres razones exactas por las que no cierra (§7); la
  partición $S_{(b)} = -\mathrm{Deb}(\mathcal D') -
  E^{***}$ (§5).
- **[T sobre T-imp]** El principal por banda
  $10240 \cdot 2C_2 \cdot C_s \cdot
  N\frac{(\log\ell)^2}{\ell\delta_0}(1 + o(1))$ (§3) y el
  descarte total $\mathrm{Deb}(\mathcal D') =
  O\big(N/\log\ell\big)$ (§5), con $C_s = 3$ en el sentido de
  la reparación R3 (asintótico uniforme, sin $R_0$ finito).
- **[T-imp]** Mertens con error absoluto $C_M'$ (§1); la
  criba superior de dimensión 2 con resto $\tau_3\nu$ (vía
  R1); $\sum_{d\le x}\tau_6(d) \ll x(\log x)^5$.
- **[P]** La escala heurística $E^{***} \asymp
  2N\frac{(\log\ell)^5}{\ell^2}$ (§7).
- **[N]** Los once chequeos de §8: 1.279.837 = 1.279.837,
  0 fallos.
- **Alcance.** Descartado con tasa $O(N/\log\ell)$: toda
  familia de la celda (b) con $rce \le
  N^{1-(\log\ell)^3/\ell}$; para $\ell > \ell_0$ esto
  estrecha la esquina del doc 233 a $\delta <
  \delta_{\min}$. Abierto: la esquina $\mathcal K$ y su
  término exacto $E^{***}(N)$, (I229) en la esquina, la
  celda (b) completa y $\Delta_{\mathrm{sym}}$. **No se
  demuestra Goldbach**; la gráfica no se mueve (38 %).

*Documento local y privado. No publicado, no subido a GitHub
ni a Supabase, no enviado a ningún chat. El doc 206 y sus
shards no fueron tocados.*
