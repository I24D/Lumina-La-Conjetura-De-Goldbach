# Doc 227 — Inducción cuantitativa por divisores de N: desarrollo exacto, hipótesis inductiva y obstrucción

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, por orden directa de Dal
(15:48 EST, tras revisar él mismo el doc 225 publicado en el commit a21a4bce):
convertir el mecanismo del dip (docs 219–225) en una posible inducción
cuantitativa por divisores de $N$, con las dos correcciones E1–E2 al doc 225
registradas como errata. **Frente nuevo; el doc 206 sigue en paralelo y no se
toca aquí.**
**Estado:** documento local. No publicado, no subido, no enviado.
**Etiquetas (las de la orden):** [T] teorema demostrado · [P]
parcial/provisional (derivado bajo hipótesis declaradas) · [N] numérico.
**Método:** derivación teórica. Por orden expresa de Dal no hay barridos con
$z$ fijo ni cotas de densidad tipo «$G(N/p)>0$»; los únicos cómputos son
chequeos puntuales [N] de identidades algebraicas (§7).

**Veredicto en una frase.** La inducción por divisores **no cierra**, por tres
razones cuantitativas independientes, en orden de aparición en el desarrollo:
(0) el término $\Delta^0(N)$ — pares no alineados en ningún primo $p\mid N$,
$p>z$ — no lo toca ninguna hipótesis a nivel $<N$, y para $N=2^k$ es el
100 % de la suma, con el 100 % del margen por cubrir y exactamente 0
aportado por el mecanismo; (1) con el $z$ real, $z=e^{L/\ell^2}$, todo el
sector alineado es $O_A(NL^{-A})$ por cotas triviales [T]: la inducción
controlaría una cantidad que ya está dentro de la clase de error de la
propia reducción; (2) dentro de la expansión alineada, el contenido de
pares primos a nivel $N/p$ se cancela idénticamente (coeficiente
$1-2+1=0$ [T]) y ningún término cruzado es el operador de nivel $N/p$
(umbrales $D$ y $D/p$ frente a $D(N/p)$, rugosidad $z(N)\ne z(N/p)$,
clasificación que no desciende): la hipótesis inductiva no tiene dónde
agarrarse. El desarrollo exacto, la hipótesis enunciada y las cuentas de la
reserva siguen; el primer término no controlado y la obstrucción
cuantitativa están en §6.

---

## 0. Errata del doc 225 (revisión de Dal, 2026-12-21) — verificada

**(E1) La identidad de transferencia exige las dos marginales.** La identidad
del doc 225 §1,
$R_{\mathrm{comp}}-1=\dfrac{a^{2}(\bar g-1)}{(1-a)^{2}}$,
vale solo si las marginales izquierda y derecha de $\neg C$ bajo $(A,A)$
coinciden. La forma general [T, álgebra de covarianzas: por lados,
$C=1-\neg C$ como indicadores, luego
$\mathrm{Cov}(C_L,C_R)=\mathrm{Cov}(\neg C_L,\neg C_R)$ exactamente] es,
con $a_L=P(\neg C_L\mid A,A)$, $a_R=P(\neg C_R\mid A,A)$ y
$\bar g:=P(\neg C,\neg C\mid A,A)/(a_La_R)$:

$$R_{\mathrm{comp}}-1
=\frac{\mathrm{Cov}(C_L,C_R)}{(1-a_L)(1-a_R)}
=\frac{a_La_R\,(\bar g-1)}{(1-a_L)(1-a_R)}.$$

*¿Afecta a los números del doc 225?* **No, y se puede decir por qué [T] con
chequeo [N].** La población de la etapa A del diseño (docs 224–225) es el
conjunto de pares $(n',m')$ con $n'+m'=S$, $n'$ recorriendo los múltiplos
de $p$ en $J=(N/3,2N/3)$. La involución $n\mapsto N-n$ preserva $J$,
preserva los múltiplos de $p$ (pues $p\mid N$), preserva la condición
$(A,A)$ (es simétrica por lados) e intercambia $n'\leftrightarrow m'$; los
pesos $u$ del diseño dependen solo de la fila $(z,N,p)$. Por tanto, en cada
fila y en todo agregado con esos pesos, el conteo
$\#\{(A,A)\wedge\neg C_L\}$ es **exactamente igual** al de $\neg C_R$:
$a_L=a_R$ no aproximadamente sino al entero. Chequeo [N] sobre el
instrumento real (`g227/check227.py`, parte A): 15 filas muestreadas de las
tres celdas $(5,7)$, $(5,13)$, $(11,13)$ — marginal izquierda recalculada
$=$ marginal derecha recalculada $=$ `aa_ncL` del CSV del doc 225, en las
15/15, al entero. (El doc 225 midió solo la marginal izquierda,
`aa_ncL`, y definió $R_{\mathrm{comp}}^{*}$ con $P(C\mid A_L)^2$ en el
denominador: en su diseño ambas elecciones coinciden.) **Celdas afectadas
por E1: ninguna cifra; solo la generalidad del enunciado**, que queda
corregida arriba y en la errata añadida al propio doc 225.

**(E2) El producto CRT no demuestra la correlación de pares primos.** El
paso 2 del doc 225 §3 presenta los factores locales
$f_q=\frac{q}{q-1}$ ($q\mid S$), $\frac{q(q-2)}{(q-1)^2}$ ($q\nmid S$) como
«factores locales de pares primos [CRT]». Dal tiene razón: ese producto es
el factor que la correlación de pares primos *tendría* si los primos se
equidistribuyeran mód $q$ en la ventana de sumandos; no es una demostración
de la correlación, y los residuos medidos del doc 225 (su §5: atenuación en
$(5,13)$ a $q\ge30$, niveles $\le1{,}5\%$) son mediciones en el régimen
finito, **no cotas uniformes** en $S$, $q$ ni en los parámetros.
**Consecuencia: la conclusión del doc 225 baja de [T]/[E] a [P].** Lo que
subsiste: la identidad contable
$\bar T=\frac{R_{\mathrm{rug}}}{\bar C}\cdot R_{\mathrm{comp}}^{*}$ con
$\bar g$ como **input medido** [T el álgebra, N los factores], y la
afirmación «la firma de la cola es la de la serie singular de pares
primos, transferida por la identidad de covarianzas con amplificación
$\kappa(a)$» pasa a ser **[P]: consistencia de firma medida en el diseño
finito**, no una derivación de la serie singular. La propia §5 del doc 225
ya localizaba el punto exacto de no-uniformidad (ventana demasiado corta
para la equidistribución mód $q$), coherente con esta corrección. La
errata queda añadida al final del doc 225.

---

## 1. Objeto y parámetros reales (no el régimen finito)

Todo lo que sigue usa los parámetros del operador de la campaña
(docs 197, 203, 218 §1), no los del régimen finito de los docs 218–225:

$$L=\log N,\qquad \ell=\log L,\qquad s=\log\ell,\qquad
z=e^{L/\ell^{2}},\qquad Y=e^{Ls/\ell},\qquad
D=\Bigl\lfloor \frac{\sqrt N}{Y^{2}}\Bigr\rfloor=N^{1/2-2s/\ell},$$

$\rho(n)=\mathbf 1\{n\ z\text{-rugoso}\}$,
$T(n)=\rho(n)\sum_{d\mid n,\,d>D}\mu(d)\log(n/d)$,
$I+T=\rho\Lambda$ puntualmente [T], $J=(N/3,2N/3)$,

$$\Delta_{\mathrm{sym}}(N)=\sum_{n\in J}T(n)T(N-n),\qquad
R(N)=\frac{N\mathfrak S(N)}3+\Delta_{\mathrm{sym}}(N)+O_A(NL^{-A})$$

(docs 197–198: [T] la identidad; la evaluación de $P_1,M_2$ es [T-cond] al
lema $S_j$ y a BV-$\Lambda$ publicado, como quedó auditado). Blanco
suficiente: $\Delta_{\mathrm{sym}}(N)\ge-\frac{N\mathfrak S(N)}6$ para todo
$N$ par grande.

**Clasificación [T] (doc 199, álgebra válida para todo $z,D$):** si $n$ es
libre de cuadrados con $m(n):=\prod_{p\mid n,\,p\le D}p\le D$, entonces
$T(n)=\Lambda(n)-\log n\cdot\mathbf 1_{m=1}-\Lambda(m)\in\{0,-\log n,
-\log m\}\le0$. En consecuencia (doc 218 §4.1, mismo argumento, válido aquí)
la parte clasificada–clasificada $S_0(N)\ge0$ [T], todo par cruzado
(producto $<0$) tiene al menos un lado no clasificado, y con
$A_{\mathrm{mix}},B_{\mathrm{mix}}$ las masas de mismo signo y cruzada
sobre pares con algún lado no clasificado, el blanco equivale a

$$B_{\mathrm{mix}}(N)\ \le\ A_{\mathrm{mix}}(N)+\frac{N\mathfrak S(N)}6,
\qquad\text{donde}\qquad
B_{\mathrm{mix}}-A_{\mathrm{mix}}=-\bigl(\Delta_{\mathrm{sym}}(N)-S_0(N)\bigr).$$

---

## 2. Descomposición exacta por alineación, y el tamaño real del sector alineado

Sea $R_N=\prod_{p\mid N,\,p>z}p$ (producto vacío $=1$) y, para $d\mid R_N$,

$$\Delta_{[d]}(N)=\sum_{\substack{n\in J\\ d\,\mid\, n}}T(n)T(N-n),
\qquad
\Delta^{0}(N)=\sum_{\substack{n\in J\\ (n,R_N)=1}}T(n)T(N-n).$$

**Identidad [T]** (Möbius sobre $R_N$, álgebra pura):
$\Delta^{0}(N)=\sum_{d\mid R_N}\mu(d)\,\Delta_{[d]}(N)$, y
$\Delta_{\mathrm{sym}}(N)-\Delta^{0}(N)$ es la suma sobre los pares
alineados en al menos un primo $p\mid N$ con $p>z$.

**Cota trivial del sector alineado [T, con insumos clásicos].**
$|T(n)|\le L\,\tau(n)$; si $p\nmid u$, $\tau(pu)\le2\tau(u)$, y en general
$\tau(pu)\le2\tau(u)$ también si $p\mid u$
($\tau(p^{a+1}m)=\frac{a+2}{a+1}\tau(p^am)\le2\tau$). Por Cauchy–Schwarz y
$\sum_{u\le x}\tau(u)^2\ll x\log^3x$ [clásico]:

$$\bigl|\Delta_{[p]}(N)\bigr|
\le L^{2}\!\!\sum_{u\in J',\,u+v=N'}\!\!\tau(pu)\tau(pv)
\le 4L^{2}\Bigl(\sum_{u\le N'}\tau(u)^2\Bigr)^{1/2}
\Bigl(\sum_{v\le N'}\tau(v)^2\Bigr)^{1/2}
\ll \frac{N L^{5}}{p},\qquad N':=N/p.$$

El número de primos $p\mid N$ con $p>z$ es
$\le \frac{\log N}{\log z}=\ell^{2}$. Sumando (unión, sin necesidad de
inclusión–exclusión para la cota):

$$\boxed{\ \bigl|\Delta_{\mathrm{sym}}(N)-\Delta^{0}(N)\bigr|
\ \ll\ \frac{N L^{5}\,\ell^{2}}{z}\ =\ O_A\!\bigl(NL^{-A}\bigr)
\ \ \text{para todo }A\text{ fijo,}\ }$$

porque $\log z=L/\ell^{2}\gg \ell^{2}\log2+5\log L$ (equivale a
$L\gg\ell^{4}$). **Conclusión de §2 [T]: con el $z$ real, todo el sector
alineado — el único sector sobre el que una inducción por divisores puede
hablar — ya está dentro de la clase de error $O_A(NL^{-A})$ de la propia
reducción.** La desigualdad objetivo es equivalente, salvo ese error, a
$\Delta^{0}(N)\ge-\frac{N\mathfrak S(N)}6$ (§5), un enunciado sobre una
suma *al mismo nivel* $N$.

*Contraste con el régimen finito (por qué los docs 219–225 no contradicen
esto):* allí $z\in\{5,11\}$ y $p\in[7,37]$, con lo que $L^{5}/p\gg1$ y la
cota trivial es vacua; el dip medido, de tamaño
$\kappa\frac{\log p}{p-1}$ en unidades de $N\mathfrak S$ por primo, es un
fenómeno de $z$ fijo. Con $p>z=e^{L/\ell^{2}}$ se tendría
$\frac{\log p}{p-1}<\frac{L}{z}$, y aun concediendo la ley del dip sin
cambio, su total sobre $p\mid N$ sería
$\ll\kappa\,N\mathfrak S\,\ell^{2}L/z=o(N\mathfrak S)$ [P: cota bajo la
extrapolación más favorable de la ley finita; se usa solo como techo del
mecanismo]. Los dos límites ($z$ fijo, $z\to\infty$ con $N$) no conmutan —
la misma advertencia del doc 218 §6.4, ahora con la cuenta hecha.

---

## 3. La contribución alineada, exactamente

Fijo un primo $p\mid N$, $p>z$; $N'=N/p$; pares $n=pu$, $N-n=pv$,
$u+v=N'$, $u,v\in J'=(N'/3,2N'/3)$. Estratos según $v_p$:

- **Genérico:** $p\nmid u$, $p\nmid v$. (Si $v_p(N)\ge2$, $p\mid N'$ y
  $p\nmid u\Rightarrow p\nmid v$ automáticamente.)
- **Mixto** (solo si $v_p(N)=1$): $p\nmid u$, $p\mid v$; y **residual:**
  $p\mid u$ (si $v_p(N)=1$, $p\nmid v$; si $v_p(N)\ge2$, $p\mid v$).
  Ambos estratos tienen $\ll N'/p$ pares y aportan
  $\ll NL^{7}/p^{2}$ en total por la cota de §2 aplicada a un lado:
  absorbidos en el error de §2. Se registran por exactitud; el desarrollo
  se hace en el genérico.

### 3.1 Identidades del kernel [T]

Para $p>z$, $p\nmid u$ (doc 220, rederivada en forma de divisores):

$$U_D(pu)=\log p\cdot M_D(u)+U_D(u)-U_{D/p}(u),\qquad
M_D(u)=\sum_{\substack{d\mid u\\ d>D}}\mu(d),$$

y como $U_{\tilde D}=\Lambda-I_{\tilde D}$ puntualmente para todo umbral
$\tilde D$, los dos últimos términos colapsan a una suma de ventana
**[T]**:

$$\boxed{\ T(pu)=\rho(u)\Bigl[\log p\cdot M_D(u)-\tilde W(u)\Bigr],\qquad
\tilde W(u)=\sum_{\substack{d\mid u\\ D/p\,<\,d\,\le\,D}}\mu(d)\log(u/d).\ }$$

Nótese: $\tilde W$ y $M_D$ son sumas de divisores puras; **ningún resto
$\Lambda$ sobrevive en $T(pu)$** (esto es la cancelación de §3.3).
Para el estrato $p^{2}$ ($p\nmid w$), la identidad análoga **[T]**
(derivación idéntica separando divisores $d$, $pd$ de $p^{2}w$):

$$U_D(p^{2}w)=\log p\cdot M_D(w)
-\sum_{\substack{d\mid w\\ D/p\,<\,d\,\le\,D}}\mu(d)\log(pw/d).$$

Efectos laterales **[T]**: $\rho(pu)=\rho(u)$ (porque $p>z$);
$m_D(pu)=p\cdot m_D(u)$ si $p\le D$, y $=m_D(u)$ si $p>D$: **la
clasificación no desciende** (doc 220): un par alineado puede ser mixto a
nivel $N$ y clasificado a nivel $N'$, o al revés, así que ni siquiera la
*dicotomía* $S_0$/mixto de $\Delta_{[p]}$ es un objeto de nivel $N'$.
Chequeos [N] de ambas identidades: §7.

### 3.2 Colapso para $p$ grande [T]: el sector alineado lejano es $\ge0$

Si $p\ge\frac{2N}{3D}=\frac23\sqrt N\,Y^{2}(1+o(1))$, todo $u\in J'$
cumple $u<\frac{2N'}3\le D$, luego $M_D(u)=U_D(u)=0$ y, como además
$p>D$ (pues $\frac23\sqrt NY^{2}/D=\frac23Y^{4}\to\infty$) se tiene
$D/p<1$ y $U_{D/p}(u)=\Lambda(u)$. Por tanto, en el estrato genérico,

$$T(pu)=-\rho(u)\Lambda(u),\qquad T(pv)=-\rho(v)\Lambda(v),\qquad
\Delta_{[p]}^{\mathrm{gen}}(N)
=+\!\!\sum_{u\in J'}\rho(u)\rho(v)\Lambda(u)\Lambda(v)\ \ge\ 0
\quad\textbf{[T]},$$

sin ninguna hipótesis: para estos $p$ la contribución alineada es una suma
de pares de potencias de primo a nivel $N'$, manifiestamente no negativa
(y de hecho clasificada×clasificada a nivel $N$: $m(pu)=m(u)\le D$). El
desarrollo no trivial vive solo en $z<p<\frac23\sqrt N\,Y^{2}$.

### 3.3 La expansión completa: los 9 términos cruzados y su clasificación

En el estrato genérico, con $\rho(u)\rho(v)$ fuera y
$X_1=\log p\cdot M_D$, $X_2=U_D$, $X_3=-U_{D/p}$ (de modo que
$T(pu)=\rho(u)[X_1+X_2+X_3](u)$):

$$\Delta_{[p]}^{\mathrm{gen}}(N)=\sum_{i,j\in\{1,2,3\}}S_{ij},
\qquad
S_{ij}=\sum_{u\in J'_{\mathrm{gen}}}\rho(u)\rho(v)\,X_i(u)X_j(v),$$

con $S_{ij}=S_{ji}$ [T, simetría $u\leftrightarrow v$]. Clasificación
pedida: (a) depende de un solo lado (controlable por momentos/medias de
los docs 221–222); (b) producto genuino sobre el par a nivel $N'$;
(c) mezcla de umbrales no reducible.

| Término | Objeto | Clase | Estado |
|---|---|---|---|
| $S_{11}=(\log p)^{2}\sum\rho\rho\, M_D(u)M_D(v)$ | correlación $\mu\mu$ de la masa $M_D$ a nivel $N'$ | **(b)** | **No controlado** (§6): objeto distinto del operador $\Delta$; su expansión CRT tiene $\asymp(N')^{2}$ tuplas $(d,e)$, $d,e>D$, con errores $O(1)$ por tupla — frente a $M_2$ del doc 197, donde las variables de Möbius son $\le D$ y las tuplas $\le N/Y^{2}$ |
| $S_{12}=S_{21}=\log p\sum\rho\rho\, M_D(u)U_D(v)$ | masa-$\mu$ × kernel a umbral $D$ | **(c)** | No controlado: expandir $M_D$ da módulos $d>D(N)=\sqrt p\,\sqrt{N'}/Y^{2}$ sobre la diagonal $u+v=N'$; fuera del rango BV de nivel $N'$ en general, y con parámetros $(z(N),D(N))$ que no son los de nivel $N'$ |
| $S_{13}=S_{31}=-\log p\sum\rho\rho\, M_D(u)U_{D/p}(v)$ | masa-$\mu$ × kernel a umbral $D/p$ | **(c)** | Ídem, con el segundo umbral |
| $S_{22}=\sum\rho\rho\, U_D(u)U_D(v)$ | producto de pares a nivel $N'$, umbral $D\gg D(N')$ | **(b)** en forma, **(c)** en parámetros | Contiene $+\sum\rho\rho\Lambda(u)\Lambda(v)$ (vía $U_D=\Lambda-I_D$); no es el operador de nivel $N'$: $D/D(N')=\sqrt p\,(Y'/Y)^{2}=p^{1/2-o(1)}\gg1$, $\rho=\rho_{z(N)}$ con $z(N)/z(N')=p^{1/\ell^{2}(1+o(1))}>1$ |
| $S_{23}=S_{32}=-\sum\rho\rho\, U_D(u)U_{D/p}(v)$ | umbrales cruzados $D\times D/p$ | **(c)** | Irreducible: contiene $-\sum\rho\rho\Lambda(u)\Lambda(v)$ |
| $S_{33}=\sum\rho\rho\, U_{D/p}(u)U_{D/p}(v)$ | producto de pares a nivel $N'$, umbral $D/p\ll D(N')$ | **(b)** en forma, **(c)** en parámetros | Contiene $+\sum\rho\rho\Lambda(u)\Lambda(v)$; $(D/p)/D(N')=p^{-1/2-o(1)}$; es el término donde los docs 223–225 localizaron $\gamma_{33}$ y el contenido de pares primos (celdas WL, vía el lema de signo del doc 222: $U_{D/p}(w)=-\log w$ en la celda WL, $0$ en primos) |

**Cancelación exacta [T].** El coeficiente de
$\sum_{J'}\rho\rho\,\Lambda(u)\Lambda(v)$ en
$S_{22}+2S_{23}+S_{33}$ es $1-2+1=0$: es la misma cancelación de la forma
de dos términos de §3.1 ($\tilde W$ y $M_D$ no tienen componente
$\Lambda$). **La suma de pares primos a nivel $N'$ no aparece como un
término agarrrable en ninguna parte de la expansión alineada**: lo que los
docs 223–225 midieron como su «contenido» en $S_{33}$ entra solo a través
de la asimetría $I_{D/p}$ frente a $I_D$ sobre la alternativa
primo/compuesto (celdas WL), es decir, a través de correlaciones de
$\Lambda$ a nivel $N'$ contra sumas de divisores de ventana con módulos en
$(D/p,D]$ — módulos que a nivel $N'$ llegan hasta
$D\approx\sqrt{pN'}/Y^{2}$, fuera de su rango BV para $p>Y^{4}$, y con la
rugosidad equivocada para $z<p<Y^{4}$.

**Clase (a): vacía.** Ninguno de los 9 términos depende de un solo lado:
todos son sumas diagonales sobre $u+v=N'$. Los momentos unilaterales de
los docs 221–222 ($E[\rho M_D]$, $E[\rho U_{D/p}]$, segundos momentos)
determinan únicamente la *línea base de independencia* de cada $S_{ij}$;
el factor de correlación de cada uno es un objeto genuino de dos variables
a nivel $N'$, de clase (b) o (c). (En el régimen finito esos factores son
los $\gamma_{ij}$ y $\rho_{xT}$ medidos en los docs 222–223: existen, son
$\ne1$, y ningún momento unilateral los produce.)

Regrupando [T]: $\Delta_{[p]}^{\mathrm{gen}}
=(\log p)^{2}\mathrm{MM}-2\log p\,\mathrm{MW}+\mathrm{WW}$ con
$\mathrm{MM}=\sum\rho\rho M_D(u)M_D(v)$,
$\mathrm{MW}=\sum\rho\rho M_D(u)\tilde W(v)$,
$\mathrm{WW}=\sum\rho\rho\tilde W(u)\tilde W(v)
=S_{22}-2S_{23}+S_{33}$ — la forma compacta de la misma obstrucción: tres
correlaciones diagonales a nivel $N'$, ninguna de ellas el operador
$\Delta_{\mathrm{sym}}(N')$.

---

## 4. La hipótesis inductiva, enunciada con exactitud

La hipótesis que el mecanismo necesitaría en su forma mínima:

> **(HI)** Para todo $N$ par y todo par $M$ con $N_0\le M<N$:
> $\Delta_{\mathrm{sym}}^{(M)}(M)\ge-\dfrac{M\mathfrak S(M)}6$, con el
> operador evaluado en los parámetros propios de $M$ ($z(M)$, $D(M)$,
> $\rho_{z(M)}$).

**Lo que (HI) sí controla a nivel $N'=N/p$:** vía los docs 197–198
aplicados a nivel $N'$ [T-cond a los mismos insumos],
$R_\rho(N')=\frac{N'\mathfrak S(N')}3+\Delta_{\mathrm{sym}}(N')
+O_A(N'L'^{-A})$, es decir

$$\sum_{u\in J'}\rho_{z'}(u)\rho_{z'}(v)\Lambda(u)\Lambda(v)
\ \ge\ \frac{N'\mathfrak S(N')}6-O_A(N'L'^{-A}),
\qquad z'=z(N'),$$

la suma de pares primos a nivel $N'$ **con la rugosidad de $N'$ y como
suma completa**. Pero §3.3 muestra que la expansión alineada no contiene
esa suma (coeficiente total $0$), contiene en su lugar correlaciones con
umbrales $D$, $D/p$ y rugosidad $z(N)\ne z'$, y contiene además los
términos $\mathrm{MM}$, $\mathrm{MW}$ que no son correlaciones de ningún
operador $U_{\tilde D}$. La hipótesis que haría falta es la familia
uniforme:

> **(HI\*)** La cota de (HI) vale, a nivel $M$, simultáneamente para todos
> los productos $U_{\tilde D_1}(u)U_{\tilde D_2}(v)$ con
> $\tilde D_1,\tilde D_2$ en el rango que la expansión exige
> ($\tilde D/D(M)\in\{p^{\pm1/2-o(1)}\}$ para los $p$ en juego), para la
> rugosidad $z(N)$ del nivel superior, y para las correlaciones
> $\mathrm{MM}$, $\mathrm{MW}$ de la masa $M_D$ — con errores
> $o(M\mathfrak S(M))$.

(HI\*) no es (HI): es una familia a dos parámetros cuyo miembro extremo
($\tilde D\to1$, donde $U_{\tilde D}\to\Lambda$) *es* la correlación de
pares primos a nivel $M$ en forma cuantitativa. (HI\*) no supone
Hardy–Littlewood a nivel $N$ — sus instancias son a niveles $<N$ — pero
supone a cada nivel menor un enunciado estrictamente más fuerte que el
blanco de la campaña a ese nivel, e incluye como caso particular el
contenido que toda la campaña intenta *derivar* de
$\Delta_{\mathrm{sym}}(M)\ge-M\mathfrak S(M)/6$. Y aun concediendo (HI\*),
el esquema fracasa por §5.

---

## 5. La desigualdad suficiente resultante y la cuenta de la reserva

Ensamblando lo mejor posible (concediendo el control inductivo perfecto
del sector alineado, que §3 muestra inalcanzable y §2 muestra innecesario):

$$\Delta_{\mathrm{sym}}(N)
=\Delta^{0}(N)+\underbrace{\sum_{p\mid N,\,p>z}\Delta_{[p]}(N)
+\text{(alineaciones múltiples)}}_{=\,O_A(NL^{-A})\ \text{[T, §2]}}.$$

La desigualdad suficiente que la inducción entregaría es por tanto

$$\Delta^{0}(N)\ \ge\ -\frac{N\mathfrak S(N)}6-O_A(NL^{-A})
\qquad(\star)$$

— un enunciado **al mismo nivel $N$**, sobre la suma restringida a pares
coprimos con $R_N$, del que ninguna instancia de (HI) o (HI\*) habla:
$\Delta^{0}(N)$ no es $\Delta_{\mathrm{sym}}(M)$ para ningún $M<N$.

**La reserva, en números.** El margen total a cubrir es
$\frac{N\mathfrak S(N)}6=\Theta(N\mathfrak S)$ con constante $1/6$. Lo que
el descenso puede ver: los pares alineados en algún $p\mid N$, $p>z$, son
una fracción

$$\frac{\#\{n\in J:\exists p\mid N,\,p>z,\,p\mid n\}}{|J|}
\ \le\ \sum_{\substack{p\mid N\\ p>z}}\frac1p\,(1+o(1))
\ \le\ \frac{\ell^{2}}{z}\ \longrightarrow\ 0$$

de todos los pares, y su contribución firmada total es $O_A(NL^{-A})$
(§2). Es decir: **la aportación máxima concebible del mecanismo a la
reserva es $o(N\mathfrak S)$, mientras el déficit a cubrir es
$\Theta(N\mathfrak S)$ con constante $1/6$** (en el régimen finito el peor
déficit medido fue $\approx0{,}05\,N\mathfrak S$, doc 218 [N]; a
parámetros reales el déficit es desconocido, pero la cobertura exigida es
la constante completa $1/6$). El factor de cortocircuito es
$\ge \frac{z}{L^{5}\ell^{2}}\to\infty$: la reserva no «casi alcanza»; el
mecanismo opera en una escala distinta de la del problema.

**Chequeo de no-circularidad (el pedido por Dal).**
(i) *Descenso estricto:* $N'=N/p\le N/z<N$ ✓. Ningún paso usa HL a nivel
$N$ ni la conclusión a nivel $N$: los insumos son la identidad del kernel
[T], momentos de $\tau$ [T clásicos], la clasificación del doc 199 [T] y,
donde se invocan, las evaluaciones de los docs 197–198 a niveles $<N$
[T-cond]. En ese sentido estrecho **no hay circularidad dentro de ningún
paso**.
(ii) *Pero el esquema no es una inducción que pruebe el blanco:* su clase
base es $\{N:R_N=1\}=\{N:\text{todo primo }p\mid N\text{ cumple }p\le z\}$,
infinita y cofinal (contiene $2^k$ para todo $k$, y $N\to\infty$ de esa
forma), y sobre esa clase $(\star)$ *es* el blanco original con la misma
constante $1/6$ y el mismo tipo de operador. El descenso reduce $P(N)$ a
$P$ restringido a la clase base: **una reducción del problema a sí mismo,
no una demostración**. La no-circularidad local de los pasos no rescata
el esquema: lo que falla es la completitud de la inducción, cuantificada
en §6.

---

## 6. Veredicto: la inducción no cierra

**(i) Primer término no controlado.** En el desarrollo completo de
$\Delta_{\mathrm{sym}}(N)$ el primer término que ninguna hipótesis a nivel
$<N$ controla es el término cero, $\Delta^{0}(N)$: aparece antes que
cualquier término alineado, y para $N=2^k$ es la totalidad de la suma
(abajo). *Dentro* de la expansión alineada — el único sector que el
descenso toca — el primer término cruzado no controlado es

$$S_{11}=(\log p)^{2}\!\!\sum_{u+v=N'}\rho(u)\rho(v)\,M_D(u)M_D(v):$$

la correlación de la masa de Möbius a nivel $N'$. Su tamaño trivial es
$\ll(\log p)^{2}N'L^{5}=NL^{7}/p$: está controlado **solo por la pequeñez
del estrato** ($1/p$), nunca por su estructura; su expansión CRT tiene
$\asymp(N')^{2}$ tuplas $(d,e)$ con $d,e>D(N)$ y errores de conteo $O(1)$
por tupla, inasumibles — el contraste exacto con el $M_2$ del doc 197,
donde las variables de Möbius son $\le D$ y el conteo total de tuplas es
$\le N/Y^{2}$, que es lo que hace funcionar aquella evaluación. Ninguna
hipótesis de tipo (HI) (que trata de kernels $U$ con peso $\log$) acota
$S_{11}$. Y el primer término que porta contenido de pares primos,
$S_{33}$, es inagarrable por la cancelación exacta de §3.3: el
coeficiente de $\sum\rho\rho\Lambda\Lambda$ en la expansión completa es
$1-2+1=0$ [T].

**(ii) Obstrucción cuantitativa, con el caso $N=2^k$.** Para $N=2^k$ el
único primo divisor es $2\le z$ (pues $z=e^{L/\ell^{2}}>2$ para $k\ge3$),
luego $R_N=1$ y el sector alineado es **exactamente cero** — también
directamente: $T(2u)=0$ porque $\rho(2u)=0$. Así
$\Delta^{0}(2^k)=\Delta_{\mathrm{sym}}(2^k)$, y

$$\mathfrak S(2^k)=2C_2=1.3203236316937392\ldots
\quad(\text{el mínimo de }\mathfrak S\text{ sobre }N\text{ par}),\qquad
\frac{N\mathfrak S(2^k)}6=0.2200539386\ldots\cdot N.$$

Fracción del margen que el mecanismo puede aportar: $0$ de
$0.2201\,N$. Fracción de pares alineados: $0$. La inducción no tiene
ningún primo por el que descender: **no empieza**. Para $N$ general, la
fracción de pares alcanzable es $\le\ell^{2}/z\to0$ y la masa firmada
alcanzable es $O_A(NL^{-A})$: el alcance máximo de este mecanismo es

$$\Bigl[\Delta_{\mathrm{sym}}(N)\ge-\tfrac{N\mathfrak S(N)}6
\ \forall N\Bigr]
\ \Longleftarrow\
\Bigl[\text{el mismo enunciado para }N\ z\text{-suaves}\Bigr]
\ +\ o(N\mathfrak S),$$

es decir, el mecanismo no gana reserva alguna: tras gastar la inducción
entera, queda por demostrar el enunciado completo, con la misma
constante, sobre una clase infinita y cofinal de niveles.

**Qué no se afirma.** Esto no demuestra que ninguna inducción por
divisores pueda funcionar: demuestra que *este* descenso (sub-sumas
alineadas vía la identidad del doc 220, hipótesis (HI) a niveles menores)
no cierra, por las tres razones cuantificadas: $\Delta^{0}$ intacto
(fatal, con $2^k$ como caso extremo), sector alineado $o(N\mathfrak S)$
a parámetros reales (vacuidad), y cancelación $\Lambda\Lambda$ +
desajuste de parámetros dentro de la expansión (falta de agarre). Una
inducción sobre otro parámetro (el corte $D$, o con sumas restringidas
tipo $\Delta^{0}$ como hipótesis) sería un mecanismo distinto, no evaluado
aquí. $\Delta_{\mathrm{sym}}(N)\ge-\frac{N\mathfrak S(N)}6$ sigue abierta
[H], exactamente donde estaba; Goldbach sigue abierta; la gráfica no se
mueve (38 %). Nada de esto se publica ni se envía.

**Resumen de etiquetas.** [T]: la errata E1 en su forma general y su
no-aplicación al diseño (con chequeo [N]); la descomposición y la cota de
§2; las identidades de §3.1 y el colapso de §3.2 (con chequeos [N]); la
clasificación de §3.3 y la cancelación $\Lambda\Lambda$; la equivalencia
$(\star)$ y la cuenta de la reserva de §5; el caso $2^k$. [P]: la
degradación de la conclusión del doc 225 (E2) y el techo del dip bajo
extrapolación favorable (§2). [N]: los chequeos puntuales de §7 y las
cifras heredadas de los docs 218–225 citadas como tales.

---

## 7. Cobertura y reproducibilidad [N]

Sin barridos (prohibidos por la orden): solo chequeos puntuales de las
identidades que el desarrollo usa, con el instrumento de los docs
219–220 (`g220/core.py` sin modificar) y enumeración directa de divisores:

- **(A) Errata E1:** 15 filas muestreadas de `g225/225_pairs.csv` (tres
  celdas $(5,7),(5,13),(11,13)$): conteos crudos
  $\#\{(A,A)\wedge\neg C_L\}$ y $\#\{(A,A)\wedge\neg C_R\}$ recalculados
  por fila: **iguales entre sí y a `aa_ncL` en 15/15**, al entero (y `aa`
  reproducido en 15/15).
- **(B) Identidad del estrato $p^{2}$** (§3.1): 400 tests aleatorios
  ($p\in\{7,\dots,37\}$, $w\le800$, $D\in\{22,40,55,80,111,200\}$), 0
  fallos, peor error $7.1\cdot10^{-15}$.
- **(C) Identidad de dos términos en forma de divisores** (§3.1):
  400 tests aleatorios (mismo diseño), 0 fallos, peor error
  $3.6\cdot10^{-15}$.

Script: `g227/check227.py`. Las cotas analíticas (momentos de $\tau$,
Cauchy–Schwarz, conteo de primos $>z$ dividiendo a $N$) se auditaron por
reconstrucción, no por computación. No verificado: ningún enunciado sobre
el operador asintótico más allá de lo derivado; la originalidad
bibliográfica (no establecida).
