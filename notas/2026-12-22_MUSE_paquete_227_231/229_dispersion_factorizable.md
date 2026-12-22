# Doc 229 — Celda (b) como dispersión con módulo factorizable $a=p_1p_2$: suma con signo mínima, rangos BFI/Maynard/Pascadi verificados y punto exacto de muerte

2026-12-21 · Muse (brazo de LUMINA). **Privado; no publicado, no subido,
no enviado. Doc 206 intacto. Gráfica 38 % sin mover.**
Etiquetas: [T] teorema/identidad · [P] heurística o parcial bajo hipótesis
declaradas · [N] chequeo numérico de identidades exactas.
Parámetros del doc 228: $L=\log N$, $\ell=\log\log N$,
$z=e^{L/\ell^2}$, $Y=e^{L\log\ell/\ell}$, $D=\lfloor\sqrt N/Y^2\rfloor$,
$J=(N/3,2N/3)$, $N=2^k$ salvo mención contraria.

**Veredicto en una línea.** La vía dispersión/BFI–Maynard **muere para la
celda (b) tal como está publicada**: (i) no existe contraparte positiva de
igual escala y menor estructura — la mínima del mismo canal $(2,3)$,
la celda (3d), es un factor $\asymp\ell$ menor [P], así que la suma con
signo mínima no cancela nada; (ii) el objeto no es una discrepancia en
progresiones aritméticas de residuo fijo con peso bien factorizable, sino
un conteo de pares de primos $rs+ap_3=N$ con residuo $Nr^{-1}\bmod a$
variable y cociente $p_3$ primo; (iii) en rangos, con $r\sim N^\alpha$ la
masa en $\alpha$ es uniforme en $(0,\tfrac12)$ y ni el nivel $5/8$ de
Pascadi cubre $\alpha>1/5$ (60 % de la masa logarítmica), mientras que las
regiones bilineales publicadas solo tocan una ventana estrecha
$\beta\in(1/6,1/5)$, $\alpha\approx0$; y (iv) Cauchy destruye el signo en
la diagonal, porque los perfiles positivo y negativo son disjuntos punto
a punto. **Corrección previa al doc 228:** su escala
$N(\log\ell)^3/\ell$ es $o(N)$, no $\gg N$ — $(\log\ell)^3/\ell\to0$ — y
la integral correcta da $|S_{(b)}|\asymp N(\log\ell)^2/\ell$ [P]; la
reserva $N\mathfrak S/6$ sí absorbería la celda si se probara una cota
superior $o(N)$, sin necesidad de $A_{\mathrm{mix}}$ de igual escala.
Lo que falta sigue siendo esa cota: primera desigualdad no controlada
(I229), §5.

---

## 1. Corrección de escala del doc 228 [T]/[P]

El doc 228 §3.3–3.4 afirma $|S_{(b)}|\asymp N(\log\ell)^3/\ell$ y que el
cociente con la reserva es $\asymp(\log\ell)^3/\ell\to\infty$. Esto es
falso en dos niveles:

1. **[T] Aritmética de límites:** $\ell=\log\log N\to\infty$ y
   $\log\ell=\log\log\log N$, luego $(\log\ell)^3/\ell\to0$. Incluso
   concedida la escala del 228, la celda sería $o(N)$ y la reserva
   $\Theta(N)$ la absorbería asintóticamente. La afirmación «hace falta
   $A_{\mathrm{mix}}$ del mismo orden» no se sigue.
2. **[P] La integral correcta pierde un $\log\ell$:** la masa pasa por
   $\sum_a 1/a$ sobre la cáscara $a=p_1p_2\in(D,\sqrt N Y^2)$,
   $p_i\in(z,D]$. Con $t_i=\log p_i$ y la medida prima
   $\sum_p f(\log p)/p\approx\int f(t)\,dt/t$:
   $$\sum_{\substack{p_1<p_2\\ a\in(D,\sqrt NY^2)}}\frac1a
   \;\asymp\;\int_{L/\ell^2}^{L/2}\frac{dt}{t(L/2-t)}\cdot 4\log Y
   \;\asymp\;\frac{\log\ell}{L}\cdot\frac{L\log\ell}{\ell}
   \;=\;\frac{(\log\ell)^2}{\ell},$$
   donde $4\log Y=4L\log\ell/\ell$ es el ancho de la cáscara en
   $\log a$ y la integral vale $\asymp(\log\ell)/L$ (singularidad de
   extremos $t\to L/\ell^2$ y $t\to L/2$; forma cerrada
   $\int_\delta^{1/2-\delta}du/(u(\tfrac12-u))=4\log\frac{1/2-\delta}\delta
   \sim8\log\ell$ con $\delta=1/\ell^2$, chequeada en [N]).
   La fracción de cáscara dentro de $\Omega=3$ rugoso es $\asymp1/\ell$,
   no $(\log\ell)/\ell$ como en 228 §3.3. Ensamblando con
   $\sum_{z<r\le D}\log r/r\sim L/2$ y el conteo heurístico de pares
   $(p_3,s)$ por $(r,a)$ de orden $N/(arL^2)$ con pesos
   $\log r\log p_3$:
   $$|S_{(b)}(N)|\;\asymp\;c\,N\,\frac{(\log\ell)^2}{\ell}\qquad[P],$$
   con $c=O(1)$ no fijada (factores singulares locales promediados).
   Sigue siendo $o(N)$ pero $\gg$ cualquier $N/L^A$: probar
   $|S_{(b)}|=o(N)$ exige ahorrar un factor $\gg L\ell/(\log\ell)^2$
   sobre la cota trivial $NL/6$ del 228 §3.1. Ese es el problema real;
   no es un problema de constante contra $A_{\mathrm{mix}}$.

## 2. La suma con signo mínima: no hay contraparte de igual escala

Candidatas positivas según la clasificación de celdas (docs 199–200,
228 §1), con su escala heurística [P] por el mismo cálculo de densidades
de §1:

| Candidata | Estructura | Escala [P] | vs. $\lvert S_{(b)}\rvert$ |
|---|---|---|---|
| (3d) contra semiprimo: $+\log r\log p_1$, $p_1\le D<p_2,p_3$ | mismo canal $(2,3)$, misma ecuación $rs+p_1p_2p_3=N$ | $N(\log\ell)^2/\ell^2$ | $\ell$ veces menor |
| (3c)×(3c): $+\log p_3\log p_3'$ | $(3,3)$, seis primos | $N(\log\ell)^4/\ell^2$ | $(\log\ell)^2/\ell$ veces menor |
| (2,2) desequilibrado×desequilibrado: $+\log r\log r'$ | parte clasificada $S_0$ (doc 218) | $\Theta(N)$ | dominante, no igual escala |
| (3a)×(3a) | $(3,3)$ todo $\le D$ | $\Theta(N)$ | dominante, no igual escala |
| (3e) contra semiprimo | $k=3$ | vacía en $J$ ($q>D^3\gg N$) [T] | — |

Detalle (3d): $p_2p_3>D^2$ y $q<2N/3$ fuerzan $p_1<\frac23Y^4$ [T], con
$\log p_1\le4\log Y=4L\log\ell/\ell=o(L)$; el cálculo de §1 con
$\sum_{p_1}\log p_1/p_1\asymp L\log\ell/\ell$ y
$\sum_{p_2}1/p_2\asymp(\log\ell)/\ell$ sobre la ventana
$\log p_2\in(\log D,\;L-\log p_1-\log D)$ de ancho $4\log Y-\log p_1$
da la escala $N(\log\ell)^2/\ell^2$ de la tabla.

**Suma combinada mínima** (menor estructura, mismo canal y ecuación):
$$C_{\min}(N)=S_{(b)}(N)+A_{(3d)}(N),$$
$$S_{(b)}=-\!\!\sum_{\substack{r\le D<s,\ p_1p_2\in(D,\sqrt NY^2)\\
p_3>D,\ rs+p_1p_2p_3=N}}\!\!\log r\log p_3,\qquad
A_{(3d)}=+\!\!\sum_{\substack{r\le D<s,\ p_1<\frac23Y^4\\
p_2,p_3>D,\ rs+p_1p_2p_3=N}}\!\!\log r\log p_1,$$
con todos los factores primos distintos y $>z$, $rs\in J$. Por la tabla,
$C_{\min}\sim S_{(b)}$ en escala [P]: **la cancelación con signo dentro
del canal $(2,3)$ no existe a igual orden**; el signo negativo domina el
canal por un factor $\ell$. Las masas positivas $\Theta(N)$ existen
((2,2), (3a)×(3a)) pero una cota inferior para ellas es de tipo
Goldbach semiprimo, y la dispersión da cotas superiores de discrepancia,
no cotas inferiores de conteos: tampoco se pueden «gastar» vía BFI.
Conclusión de esta sección: el objeto a acotar sigue siendo, en esencia,
la masa positiva $B:=|S_{(b)}|$ sola, contra la reserva — exactamente lo
contrario de la premisa heredada del 228, corregida en §1.

## 3. Reescritura bilineal/dispersión y contraste de hipótesis

Fijados rangos diádicos $r\sim R=N^\alpha$, $a=p_1p_2\sim A=N^{1/2+o(1)}$,
$p_3\sim N/A$, $s\sim N/R$, la celda es
$$B(R,A)=\sum_{r\sim R}\log r\sum_{p_1p_2\sim A}\sum_{p_3}\log p_3\,
\mathbf 1_{\,s=(N-ap_3)/r\ \text{primo}>D}.$$
Dos lecturas como progresión aritmética, y ambas rompen las hipótesis
publicadas:

**(a) Módulo $a$, primo $s$.** $s$ primo, $rs\equiv N\pmod a$, y además
el cociente $(N-rs)/a=p_3$ debe ser primo $>D$. Los teoremas publicados
controlan, para residuo $a_0$ **fijo**,
$\sum_q\lambda_q\bigl(\pi(x;q,a_0)-\pi(x)/\varphi(q)\bigr)\ll x/(\log x)^A$
con: BFI $\lambda$ bien factorizable, $Q\le x^{4/7-\varepsilon}$;
Maynard $\lambda$ triplemente bien factorizable, $Q\le x^{3/5-\varepsilon}$;
Pascadi (2025) triplemente bien factorizable, $Q\le x^{5/8-\varepsilon}$
incondicional. Aquí: el residuo es $Nr^{-1}\bmod a$, variable con $r$ y
de tamaño $\asymp a$ (no fijo; la uniformidad en residuo grande es
precisamente lo que estos teoremas no dan — cf. la discusión de residuo
$a\ll x^{1+\varepsilon}$ en Pascadi, con pérdida de exponente);
$\lambda_a=\mathbf 1_{a=p_1p_2}$ con $p_i$ en rangos dados es un peso
**bilineal de tamaños fijos**, no un peso de criba bien factorizable
(que exige representación como convolución para *toda* factorización
$Q=Q_1Q_2$, resp. $Q_1Q_2Q_3$); y sobra la condición de primalidad del
cociente, que es una segunda condición prima — el problema de paridad
original, no una discrepancia AP.
**(b) Módulo $r$, primo $p_3$.** $p_3\equiv Na^{-1}\pmod r$, cociente $s$
primo: mismo triple fallo, con nivel relativo
$\log r/\log p_3\approx2\alpha$ (ver §4).

La literatura bilineal (peso $\lambda_1(q_1)\lambda_2(q_2)$, residuo
fijo) sí tiene la forma de $\lambda_a$, con regiones exactas publicadas:
Baker–Harman: $\theta_1<1/3$, $\theta_2<1/5$,
$\theta_1+\theta_2<29/56$; Maynard (valores absolutos, divisor
conveniente): $2\theta_1+\theta_2<1$, $7\theta_1+12\theta_2<4$,
$19\theta_1+20\theta_2<10$ (máx. $\theta_1+\theta_2<11/21$);
Li (2026): bilineal desequilibrado $\theta_1+\theta_2<8/15$ con
$2\theta_1+\theta_2\le1$, $16\theta_1+107\theta_2\le41/2$; bilineal
equilibrado $\theta_2<1/4$, $6\theta_1+\theta_2<2$
($\theta_1+\theta_2<13/24$). Aquí $x\sim s\sim N^{1-\alpha}$,
$Q_i=p_i$, $\theta_i=\log p_i/\log x$,
$\theta_1+\theta_2=\frac{1/2+o(1)}{1-\alpha}$.

## 4. Rangos exactos contra los nuestros

La masa en $r$ es uniforme en $u=\log r$:
$\sum_r(\log r/r)f(\log r)\approx\int f(u)\,du$, $u\in(L/\ell^2,L/2)$,
es decir $\alpha$ uniforme en $(0,\tfrac12)$ [P]. La masa en
$\beta=\log p_1/L\in(1/\ell^2,\tfrac12)$ tiene densidad
$\propto1/(\beta(\tfrac12-\beta))$, concentrada en los extremos
(desbalanceado $p_1\approx z$ o $p_1\approx D$) [P].

- **Nivel total:** $\theta_1+\theta_2\le5/8$ (Pascadi, peso inaplicable)
  exige $\alpha\le1/5$: el 60 % de la masa en $\alpha$ queda fuera
  incluso del mejor nivel publicado. Maynard $3/5$: $\alpha\le1/6$.
  BFI $4/7$: $\alpha\le1/8$. Bilineal Li $8/15$: $\alpha\le1/16$
  (12,5 % de la masa).
- **Forma (Maynard, divisor conveniente):** equilibrado
  $p_1=p_2=N^{1/4}$: $7\theta_1+12\theta_2=19/(4(1-\alpha))>4$ para
  todo $\alpha\ge0$ — fuera siempre. Desbalanceado $p_1\approx z$:
  $\theta_2\approx1/(2(1-\alpha))\ge1/2$, y $12\theta_2<4$ exige
  $\theta_2<1/3$ — fuera siempre (con el orden intercambiado,
  $2\theta_1<1$ también falla). La región de Maynard **nunca** contiene
  $a\asymp\sqrt N$ con $x\le N$, aunque $\theta_1+\theta_2\approx1/2
  <11/21$ cuando $\alpha\approx0$: es la forma, no el nivel total, lo
  que excluye.
- **Forma (Baker–Harman bilineal):** con $\alpha=0$ exige
  $\beta<1/5$ y $\tfrac12-\beta<1/3$, i.e. $\beta\in(1/6,1/5)$: ventana
  estrecha cuya fracción de masa en $\beta$ es $O(1/\log\ell)$ [P],
  y que se cierra al crecer $\alpha$. Li equilibrado exige
  $\theta_2<1/4$: el caso equilibrado $\theta_i=1/(4(1-\alpha))$ lo
  viola para todo $\alpha>0$.
- **Caso $p_1\approx z$ explícito:** fuerza $a\le zD$, i.e.
  $\log a\le L/2-2\log Y+L/\ell^2$, $p_2\approx a/z$ con
  $\theta_2\approx1/(2(1-\alpha))$: es el extremo más concentrado de la
  masa en $\beta$ y el más excluido por las regiones bilineales.

Resumen: ni siquiera ignorando el residuo variable y el cociente primo,
los rangos $(p_1,p_2,r)$ de la celda caen dentro de lo publicado salvo
una fracción $O(1/\log\ell)$ de la masa con $\alpha\approx0$ y
$\beta\in(1/6,1/5)$. Invocar «nivel $4/7$» sin chequear hipótesis habría
sido exactamente el error a evitar.

## 5. El signo bajo Cauchy, y la primera desigualdad no controlada

**[T] La diagonal destruye el signo.** Escribiendo, para $r$ fijo,
$C_{\min}$ como $\log r\sum_{s\ \text{primo}}W(N-rs)$ con
$W(q)=-\mathbf 1_{(3c)}(q)\log p_3+\mathbf 1_{(3d)}(q)\log p_1$: los
perfiles (3c) y (3d) son disjuntos, luego
$W(q)^2=\mathbf 1_{(3c)}\log^2p_3+\mathbf 1_{(3d)}\log^2p_1$ punto a
punto, sin término cruzado. Todo paso de Cauchy/dispersión acota vía
sumas de cuadrados de coeficientes — la diagonal
$\sum_q W(q)^2\asymp NL(\log\ell)^2/\ell$ [P] suma ambas masas con signo
$+$ — y el signo relativo entre $S_{(b)}$ y $A_{(3d)}$ no aparece en
ningún término. Además no comparten módulo: el término negativo vive en
módulos $a\asymp\sqrt N$, el positivo en módulos $p_1\le Y^4$ o
$b=p_2p_3\gtrsim N/Y^4$; no hay una única suma
$\sum_q\lambda_q\Delta_q$ en la que pudieran cancelarse. La cancelación
con signo **no sobrevive** a la reescritura; la dispersión devuelve,
como mucho, cotas separadas para conteos positivos.

**(I229) Primera desigualdad no controlada.** Para algún $\delta>0$,
uniformemente en rangos diádicos con $\alpha\in[1/5,1/2)$ (y en realidad
en todo $\alpha$, por §3):
$$\sum_{r\sim N^\alpha}\log r\sum_{p_1p_2\sim\sqrt N}
\sum_{\substack{p_3,s\ \text{primos}\\ rs+p_1p_2p_3=N}}\log p_3
\;\ll\;N\,\frac{(\log\ell)^2}{\ell},$$
es decir una cota superior de orden correcto para el conteo de pares de
primos en la forma lineal $rs+ap_3=N$ promediada sobre $r$ y sobre
$a=p_1p_2$ en la cáscara, con residuo variable y cociente primo.
Escala: término principal heurístico $\asymp N(\log\ell)^2/\ell$ [P];
lo demostrado (228 §3.1) es $NL/6$; el hueco es un factor
$\asymp L\ell/(\log\ell)^2$. Equivalentemente, una discrepancia AP con
residuo $Nr^{-1}\bmod a$ y peso bilineal $\mathbf 1_{a=p_1p_2}$ a nivel
relativo $\theta_1+\theta_2=1/(2(1-\alpha))\in[5/8,1)$, más la
primalidad del cociente: fuera de BFI ($4/7$), Maynard ($3/5$), Pascadi
($5/8$, peso triplemente bien factorizable y residuo fijo) y de las
regiones bilineales de §3–4, por nivel, por forma, por residuo y por
cociente — cuatro obstrucciones independientes, cada una suficiente.

## 6. Chequeo [N] y veredicto por etiquetas

`g229/check229.py`: enumeración exhaustiva en rango juguete
($N$ par en $[200,2000]$, $D=\lfloor\sqrt N/2\rfloor$; identidad, no
régimen asintótico) de las celdas $(2,3)$: **11.754 generados =
11.754 chequeados, 0 fallos** — producto $T(n)T(q)$ contra
$-\log r\log p_3$ en (b) (4.261 casos), $+\log r\log p_1$ en (3d)
(37 casos) y la fórmula directa en el resto (7.456); más la forma
cerrada de la integral de §1 y los valores de
$(\log\ell)^3/\ell$, $(\log\ell)^2/\ell$ decreciendo a $0$. Sin
submuestreo.

- **[T]** $(\log\ell)^3/\ell\to0$ (corrección al 228 §3.4); $p_1<\frac23Y^4$
  en (3d); (3e) vacía en $J$; disjunción de perfiles y
  $W^2=|W_-|^2+|W_+|^2$ sin cruzado; las hipótesis exactas de
  BFI/Maynard/Pascadi/Baker–Harman/Li citadas y su incompatibilidad
  formal (residuo fijo vs. $Nr^{-1}$, peso bien factorizable vs.
  bilineal de tamaños fijos, discrepancia AP vs. cociente primo);
  las desigualdades de rangos de §4 como aritmética de exponentes.
- **[P]** Escalas: $|S_{(b)}|\asymp N(\log\ell)^2/\ell$,
  $A_{(3d)}\asymp N(\log\ell)^2/\ell^2$, $A_{(3c,3c)}\asymp
  N(\log\ell)^4/\ell^2$, masas (2,2) y (3a,3a) $\Theta(N)$; uniformidad
  de la masa en $\alpha$ y concentración en $\beta$; fracción
  $O(1/\log\ell)$ en la ventana de Baker–Harman.
- **[N]** 11.754 = 11.754, 0 fallos (`g229/check229.py`).
- **Veredicto:** la dispersión factorizable publicada no rompe ni rodea
  la paridad en esta celda; muere por residuo variable, cociente primo,
  forma de rangos y diagonal de Cauchy. La apertura genuina que deja el
  intento es la corrección de escala: la celda es $o(N)$ en heurística
  y la reserva la absorbería con una cota superior de orden correcto
  (I229) — sin $A_{\mathrm{mix}}$ de igual escala, que no existe. Esa
  cota sigue sin estar demostrada; Goldbach sigue abierta y la gráfica
  no se mueve.

## Referencias (teoremas citados con sus hipótesis)

- Bombieri–Friedlander–Iwaniec, Thm. 10: peso bien factorizable,
  $Q\le x^{4/7-\varepsilon}$, residuo fijo (vía Maynard, *Primes in AP
  to large moduli II*, arXiv:2006.07088, Thm. A y Def. 1).
- Maynard, ibid., Thm. 1.1: triplemente bien factorizable,
  $Q\le x^{3/5-\varepsilon}$; y *…I: Fixed residue classes*: región
  $2\theta_1+\theta_2<1$, $7\theta_1+12\theta_2<4$,
  $19\theta_1+20\theta_2<10$ para valores absolutos.
- Pascadi, *On the exponents of distribution of primes and smooth
  numbers*, arXiv:2505.00653, Thm. 1.3(i): triplemente bien
  factorizable, $Q\le x^{5/8-\varepsilon}$, incondicional, residuo fijo
  no nulo.
- Baker–Harman (1998) y Li (2026), arXiv:2611.29075, §1.1 y Thm. 1.1:
  regiones bilineales citadas en §3.
