# Doc 218 — Ataque directo a la desigualdad con signo dentro del soporte h ≤ ⌊42s⌋

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, por orden directa de Dal (04:41 EST:
«Entonces ataca ese lado. Encuentra la forma haz lo que sea necesario pero encuentrala»).
**Estado:** documento local. No publicado, no subido, no enviado.

**Objeto.** La única pieza abierta de la cadena del puente determinante (docs 194–205):
la desigualdad con signo

$$\Delta_{\mathrm{sym}}(N)=\sum_{n\in J} T(n)\,T(N-n)\ \ge\ -\frac{N\mathfrak S(N)}{6},
\qquad J=\left(\tfrac N3,\tfrac{2N}3\right),$$

que por la reducción de los docs 197+198 daría
$R(N)=\frac{N\mathfrak S(N)}3+\Delta_{\mathrm{sym}}+O_A(NL^{-A})>0$.
Los docs 204–205 reducen el blanco, salvo error $O(N\mathfrak S\ell^{-7})$ y restricción
de admisibilidad, a los pares con $h=\Omega(n)+\Omega(N-n)\le\lfloor 42s\rfloor$,
$s=\log\log\log N$. Este documento reconstruye el objeto, lo valida contra la
clasificación de signos de los docs 199–200, lo **mide por $N$ individual** en todo
$N$ par hasta $10^6$, disecciona su masa negativa y somete a prueba la hipótesis del
telescopio importada del doc 217.

---

## 1. Definiciones operativas y procedencia

Extraídas de las notas originales de la campaña (carpetas `*_recepcion/` y auditorías
197–205), sin añadir nada:

- $L=\log N$, $\ell=\log L$, $s=\log\ell$; $z=e^{L/\ell^2}$; $Y=e^{L\log\ell/\ell}$;
  $D=\lfloor \sqrt N/Y^2\rfloor$; $\rho(n)=1$ si y solo si $n$ no tiene ningún factor
  primo $\le z$.
- **Kernel (doc 197):** $\displaystyle T(n)=\rho(n)\sum_{\substack{d\mid n\\ d>D}}\mu(d)\log(n/d)$,
  con $I(n)=\rho(n)\sum_{d\mid n,\,d\le D}\mu(d)\log(n/d)$ e $I+T=\rho\Lambda$ punto a punto.
  Variante suavizada $T_F$ (doc 204): $F$ arbitraria con $|F|\le1$; el kernel agudo es
  $F=\mathbf 1_{x>\log D}$.
- **Serie singular:** $\mathfrak S(N)=2\prod_{p>2}\bigl(1-\frac1{(p-1)^2}\bigr)
  \prod_{p\mid N,\,p>2}\frac{p-1}{p-2}$, con $2C_2=1.3203236316937392\ldots$
- **Clasificación de signos (doc 199 §3) [T]:** para $n$ libre de cuadrados y rugoso,
  con $m(n)=\prod_{p\mid n,\,p\le D}p$: si $m\le D$, los divisores $\le D$ de $n$ son
  exactamente los de $m$, y $T(n)=\Lambda(n)-\log n\cdot\mathbf 1_{m=1}-\Lambda(m)$.
  Tabla: $n$ primo $\to T=0$; $m=1$, $n$ compuesto $\to T=-\log n$; $m$ primo $\to
  T=-\log m$; $m$ compuesto libre de cuadrados $\to T=0$ exactamente.
  $T(n)>0$ exige $m>D$, $\Omega(n)\ge3$, $\ge2$ primos $\le D$ y $\le1$ primo $>D$.
  Semiprimo $n=rs$: $T(n)=-\mathbf 1_{r>D}\log s-\mathbf 1_{s>D}\log r\le0$ siempre.
- **Clasificación $\Omega=4$ (doc 200) [T]:** bajo $D^2<n<D^3$, con
  $k=\#\{$primos $>D\}$: (a) $k=0$: $T=(b-1)\log n+\sum_{s\in S}\log s>0$ siempre;
  (b0) $k=1$, $m\le D$: $T=0$; **(b−) $k=1$, $m>D$, $E=\varnothing$: $T=-\log p$ — la
  única celda negativa de la capa**; (b+) $k=1$, $m>D$, $E\ne\varnothing$: $T>0$;
  (c) $k=2$: $T=0$.

### 1.1 El problema de escala finita, declarado

Los parámetros literales son **degenerados a toda escala computable**: a $N=10^6$,
$Y\approx159$, $Y^2\approx25\,300>\sqrt N=1000$, luego $D_{\text{lit}}=0$ y
$T=\rho\Lambda$ (objeto inútil); y el cap literal $\lfloor42s\rfloor\approx40$ no liga
nada (el máximo $h$ posible sobre el soporte es $\le12$, ver §5). Por tanto la medición
se hace en el **régimen finito propio de la campaña** (el de las pruebas de los docs 197
y 199): $z$ constante y $D_N=\lfloor\sqrt N/2\rfloor$, con barridos de sensibilidad
$D=\lfloor N^{0.40}\rfloor$, $D=\lfloor N^{0.35}\rfloor$ y $z\in\{5,11,31\}$. Todo lo
afirmado abajo es sobre ese régimen finito; la distancia al operador asintótico real
($z\to\infty$, $D=\sqrt N/Y^2$) se discute en el veredicto (§6). Nada de esto es una
prueba de la desigualdad asintótica.

Sumas medidas, para cada $N$ par, con $D=D_N$ y $T=T_{z,D_N}$:

$$S_J(N)=\sum_{n\in J}T(n)T(N-n),\qquad
S_{\mathrm{adm}}(N)=\sum_{\substack{n\in J,\ (n,N)=1\\ n,\,N-n\ \text{libres de cuadrados}}}T(n)T(N-n),$$

comparadas con $-N\mathfrak S(N)/6$. ($S_{\mathrm{adm}}$ vía inversión de Möbius sobre
$d\mid N$ aplicada a $T\cdot\mathbf 1_{\mathrm{sf}}$.)

---

## 2. Etapa 1 — Validación de la implementación contra los docs 199–200

Implementación independiente (coeficientes enteros exactos de $\log p_j$ en $T(n)$ por
enumeración de subconjuntos de divisores; el signo se decide por comparación entera de
productos, nunca por flotantes). Cobertura: **generados = chequeados en las cuatro
partes; 0 discrepancias en total.**

| Parte | Objeto validado | Generados = chequeados | Fallos |
|---|---|---:|---:|
| A | Clasificación $\Omega=4$ del doc 200, $n\le10^6$, $D\in\{10,20,40,86,158,273,499,799\}$, filtro $D^2<n<D^3$ | **349,522** | 0 |
| B | Fórmula $m\le D$ del doc 199 §3, $n\le3\cdot10^5$ libres de cuadrados, $D\in\{10,86,158\}$ | 439,010 | 0 |
| C | Fórmula del semiprimo, todos los semiprimos libres de cuadrados $\le10^6$, $D\in\{10,86\}$ | 419,734 | 0 |
| D | Capa $\Omega=3$ completamente pequeña ($T\ge0$, $>0$ sii algún producto de pareja $>D$), $n\le2\cdot10^5$ | 6,267 | 0 |

Parte A, conteos por celda — **idénticos a los de la auditoría del doc 200**:
$k{=}0,b{=}0$: 36,627; $k{=}0,b{=}1$: 33,964; $k{=}0,b{=}2$: 17,489; $k{=}0,b{=}3$: 3,997;
$k{=}1,m{\le}D$: 96,548; $k{=}1,|E|{=}0$: 51,923; $k{=}1,|E|{=}1$: 59,150;
$k{=}1,|E|{=}2$: 35,991; $k{=}1,|E|{=}3$: 1,495; $k{=}2$: 12,338. Total 349,522.
Además: instancias con $k\ge3$ sin filtro de tamaño: 41,240 generadas, **todas** con
$n>D^3$ (la hipótesis $D^2<n<D^3$ es esencial, como declara la nota).

**Conclusión de la Etapa 1:** las notas determinan el kernel de forma única y mi
implementación lo reproduce exactamente, celda a celda, en aritmética exacta.

---

## 3. Etapa 2 — Medición de la desigualdad por $N$ individual

Método: por bloques de $D$ constante, $U_D(n)=\sum_{d\mid n,\,d>D}\mu(d)\log(n/d)$ por
criba ($U_D=\Lambda-\sum_{d\mid n,\,d\le D}\mu(d)\log(n/d)$), $T=\rho_z\cdot U_D$,
productos punto sobre $J$. Verificaciones cruzadas: $T$ por criba vs fuerza bruta en
2,400 muestras aleatorias $(n,D)$: 0 discrepancias; $S_J$ vs fuerza bruta directa en
$N\in\{3000,5000,12346,30000,54322\}$: acuerdo a $\le2.3\cdot10^{-12}$; convolución FFT
completa $=$ $S_J+2\cdot(\text{esquina})$ a $\le3\cdot10^{-11}$;
$\mathfrak S(30030)=5.12126$ (doc 197: 5.12131, su redondeo);
$2C_2=1.3203237$ calculado vs $1.3203236317$ teórico.

**Incidencia registrada (transparencia):** la primera pasada de $z=5$ reutilizó un
$U_D$ construido solo con divisores 11-rugosos — válido únicamente en puntos
11-rugosos — y produjo valores híbridos incorrectos para $z=5$. La inconsistencia fue
detectada al contrastar con la Etapa 3, diagnosticada, y **toda la columna $z=5$ fue
recomputada** con el $U_D$ independiente de $z$ y verificada contra fuerza bruta
($N=3000$: 199.302215 por ambas vías). Todas las cifras de $z=5$ de este documento son
las corregidas. Las de $z=11$ no estaban afectadas (verificadas por fuerza bruta).

### 3.1 Régimen principal: $D=\lfloor\sqrt N/2\rfloor$, TODOS los $N$ pares

| Suma | Rango exacto | $N$ valores | ¿$S\ge-N\mathfrak S/6$ en todo el rango? | Peor cociente $S/(N\mathfrak S)$ | Mediana |
|---|---|---:|---|---:|---:|
| $S_J$, $z=11$ | $[30,\,2\cdot10^5]$ | 99,986 | **Sí** | $-0.000732$ ($N=155224$, único $S<0$) | $+0.031$ |
| $S_J$, $z=11$ | $(2\cdot10^5,\,10^6]$ | 400,000 | **Sí** | $-0.005558$ ($N=344824$) | $+0.019$ |
| $S_J$, $z=5$ | $[30,\,2\cdot10^5]$ | 99,986 | **Sí** | $-0.049366$ ($N=12484$); $S<0$ en 14,714 (14.7%) | $+0.015$ |
| $S_J$, $z=5$ | $(2\cdot10^5,\,10^6]$ | 400,000 | **Sí** | $-0.033200$ ($N=321478$) | $+0.0045$ |
| $S_{\mathrm{adm}}$, $z=11$ | $[2000,\,2\cdot10^5]$ | 99,001 | **Sí** ($S<0$ solo en 2 casos con $S\approx-10^{-18}$, cero numérico) | $-3.7\cdot10^{-18}$ | $\ge0$ |
| $S_{\mathrm{adm}}$, $z=5$ | $[2000,\,2\cdot10^5]$ | 99,001 | **Sí** | $-0.050242$ ($N=8006$); $S<0$ en 6,255 (6.3%) | $+0.016$ |

Escalado del peor cociente por ventanas ($z=5$, $S_J$): $[30,5\cdot10^4)$: $-0.0494$;
$[5\cdot10^4,10^5)$: $-0.0383$; $[10^5,1.5\cdot10^5)$: $-0.0319$;
$[1.5\cdot10^5,2\cdot10^5)$: $-0.0353$; $[2\cdot10^5,4\cdot10^5)$: $-0.0332$;
$[4\cdot10^5,6\cdot10^5)$: $-0.0298$; $[6\cdot10^5,8\cdot10^5)$: $-0.0240$;
$[8\cdot10^5,10^6]$: $-0.0255$. **El peor cociente no decae hacia 0**: se mantiene en
la banda $-0.024\ldots-0.049$ en dos décadas y media — compatible con una constante
peor-caso límite estrictamente negativa, pero siempre $\ge3.3\times$ por encima del
umbral $-1/6\approx-0.16667$. En $z=11$ el fenómeno es mucho más débil (peor
$-0.0056$ en todo $[30,10^6]$).

### 3.2 Sensibilidad en el corte ($N$ pares en $[2000,\,2\cdot10^5]$, salvo indicación)

| Régimen | $S<0$ en | Peor cociente | Mediana |
|---|---:|---:|---:|
| $z=11$, $D=\lfloor N^{0.40}\rfloor$ | 2 (ambos $\approx-0.00$) | $-0.000000$ ($N=2374$) | $+0.056$ |
| $z=11$, $D=\lfloor N^{0.35}\rfloor$ | 2 (ambos $\approx-0.00$) | $-0.000000$ ($N=2374$) | $+0.112$ |
| $z=31$, $D=\lfloor\sqrt N/2\rfloor$ | 931 (todos $<5\cdot10^4$, $\approx-0.00$) | $-0.000000$ ($N=7036$) | $+0.035$ |
| $z=5$, $D=\lfloor N^{0.40}\rfloor$ | 3,073 | $-0.037531$ ($N=12484$) | $+0.030$ |

Lectura: con $z=11$ o $31$, achicar $D$ (acercarse a la dirección asintótica) hace la
suma **más** positiva — al achicarse $D$, $T\to\rho\Lambda$ y la suma tiende a la de
pares de primos rugosos. El régimen con excursiones negativas reales y persistentes es
$z=5$ (soporte rugoso denso, capas ricas), en ambos cortes.

---

## 4. Etapa 3 — Anatomía de la masa negativa

Disección completa (celdas $(\Omega(n),\Omega(N-n))$, clases de signo, categorías de
lado según docs 199–200) de 17 valores de $N$: los peores de cada régimen. Escribo
$S=A-B$ con $A$ = masa de pares del mismo signo ($\ge0$) y $B$ = masa cruzada ($\ge0$),
como en el doc 199 §4.

### 4.1 Una identidad candidata — y es un teorema [T]

**Proposición (rigidez de signo de la parte clasificada).** Sea
$S_0(N)$ la suma sobre los pares $(n,N-n)$ en los que **ambos** lados son clasificados
(libres de cuadrados con $m\le D$) o tienen $T=0$. Entonces $S_0(N)\ge0$ para todo $N$.

*Razón:* por el doc 199 §3 [T] (validado en la Etapa 1, Parte B: 439,010 instancias,
0 fallos), un lado clasificado cumple $T\in\{0,-\log n,-\log m\}\le0$. El producto de
dos factores $\le0$ es $\ge0$, término a término. ∎

Verificación numérica: $S_0>0$ en los 17 $N$ disecados, y **$S-S_0<0$ en todos los
casos con $S<0$**: el 100% del déficit lo generan pares con al menos un lado no
clasificado ($m>D$). La desigualdad objetivo se reduce así, sin pérdida, a controlar
la parte mixta: basta probar $S-S_0\ge-N\mathfrak S(N)/6$.

### 4.2 Dónde vive la masa negativa (uniforme en los 17 $N$)

- **Celdas $(\Omega,\Omega')$:** la masa cruzada vive en $(2,3)$ y $(3,2)$ primero, y
  $(2,4)$, $(4,2)$ después. La masa positiva vive en $(2,2)$ (la parte clasificada) y
  $(3,3)$.
- **Canal dominante, por categorías:** lado positivo = perfil $\Omega=3$ con $m>D$
  (categoría E, la única fuente positiva abundante fuera de la capa (a) del doc 200);
  lado negativo = lados clasificados $T=-\log m$ ($m$ primo, categoría C — incluye el
  cruce semiprimo no balanceado del doc 201) y $T=-\log n$ ($m=1$, categoría B).
  Secundarios: lados no libres de cuadrados (H) contra B/C, y la celda (b−) contra C.

Ejemplos (cocientes sobre $N\mathfrak S(N)$):

| $N$ (régimen) | $S$ | $A$ | $B$ | $S_0$ | Canal principal (+ × −) |
|---|---:|---:|---:|---:|---|
| 12484 ($z{=}5$, $\sqrt{\phantom N}/2$) | $-0.0494$ | $0.0502$ | $0.0995$ | $+0.0467$ | E×B: $-911$; E×C: $-610$ (abs.) |
| 8006 ($z{=}5$, adm., peor $-0.0502$) | $-0.0493$ | $0.0325$ | $0.0818$ | $+0.0290$ | E×B, E×C |
| 56554 ($z{=}5$) | $-0.0383$ | $0.0829$ | $0.1211$ | $+0.0660$ | E×C: $-5302$; E×B: $-1988$ (abs.) |
| 172934 ($z{=}5$) | $-0.0325$ | $0.1131$ | $0.1456$ | $+0.0823$ | E×C: $-20247$; E×B: $-6187$ (abs.) |
| 137168 ($z{=}5$, $N^{0.40}$) | $-0.0268$ | $0.1358$ | $0.1626$ | $+0.1038$ | E×C, E×B |
| 155224 ($z{=}11$, único $S<0$) | $-0.0007$ | $0.0667$ | $0.0675$ | $+0.0633$ | E×C: $-8374$; E×B: $-4548$ (abs.) |

**Compensación por $N$, no en promedio:** en los peores $N$, $B$ llega a
$0.10$–$0.16\,N\mathfrak S$ (cerca de la escala del umbral $1/6$), pero $A$ crece a la
par en el **mismo** $N$ ($0.03$–$0.14\,N\mathfrak S$), y $B-A\le0.05\,N\mathfrak S$ en
todos los casos disecados. No es un efecto de promediado entre $N$ distintos: la
compensación ocurre dentro de cada $N$.

### 4.3 Chequeo de la identidad de la reducción

$R_\rho=2P_1-M_2+\Delta_{\mathrm{sym}}$ verificado numéricamente en los 17 $N$
(error $\le4\cdot10^{-10}$). Valores finitos: $R_\rho/(N\mathfrak S)\approx0.27$–$0.38$
(asintótico $1/3$), pero $P_1/(N\mathfrak S)\approx0.39$–$0.50$ y
$M_2/(N\mathfrak S)\approx0.42$–$0.59$: a escala de juguete $P_1$ y $M_2$ **no** han
convergido a su límite común — la positividad finita de $\Delta_{\mathrm{sym}}$ no es
la sombra del balance asintótico de términos principales, y no debe leerse como tal.

---

## 5. Etapa 4 — La hipótesis del telescopio

La hipótesis (del doc 217): en $E^+$ la cancelación vivía en el perfil completo
$H_f$ y la truncación a capas $\{2,3\}$ la rompía; quizá aquí la cola fuera del
soporte $\lfloor42s\rfloor$ aporta sistemáticamente a favor y el blanco truncado es
más duro que el objeto completo.

**Hecho literal [T por tamaño]:** a $N\le10^6$, $\lfloor42s\rfloor\in[29,40]$,
mientras que sobre el soporte rugoso $h\le8$ ($z=11$) y $h\le12$ ($z=5$). **La cola
literal está vacía en todo el rango computable** — no hay cancelación que medir: el
régimen del teorema de cola de los docs 204–205 es inalcanzable a escala finita.

**Versión de juguete** (caps artificiales $H_0$; $V[h]$ = contribución con signo de la
capa $h$; todos los $N$ pares en $[2000,2\cdot10^4]$, 9,001 valores por régimen):

- Perfil por capas ($z=5$, $N$ grandes): $V[4]/(N\mathfrak S)\approx+0.084$,
  $V[5]\approx-0.11$, $V[6]\approx-0.007$, $V[7]\approx+0.005$.
  ($V[3]=0$ exactamente [T]: un lado primo tiene $T=0$.)
  **Toda la batalla es la capa $h=4$ (clasificada, positiva) contra la capa $h=5$
  (el canal E×(B,C), negativa).**
- Cola $h>4$ ($z=5$): media $-0.0313\,N\mathfrak S$, **negativa en 8,696 de 9,001
  $N$ (96.6%)**. Capar en $H_0=4$ sube el mínimo del rango de $-0.0494$ a $+0.0132$:
  sin las capas $h\ge5$ la suma capada es positiva en **todo** el rango.
- Cola $h>4$ ($z=11$): media $-0.0051\,N\mathfrak S$, negativa en 6,533 de 9,001 $N$ —
  mismo signo, menor tamaño.

**Veredicto sobre la hipótesis: refutada en la dirección esperada.** En el régimen
finito, las capas altas no esconden un aliado positivo: son sistemáticamente el
enemigo (contienen el canal negativo de la §4.2), y la truncación a $h\le4$ haría el
problema más fácil, no más duro. Es el fenómeno opuesto al de $E^+$ (doc 217), donde
la truncación destruía una cancelación del perfil completo. Aquí no aparece ninguna
cancelación telescópica: la estructura es rigidez de signo en la parte clasificada
(§4.1) más compensación por $N$ entre dos masas del mismo orden (§4.2).

---

## 6. Veredicto honesto

**Lo que muestran los datos.**
1. La desigualdad $S(N)\ge-N\mathfrak S(N)/6$ se cumple **puntualmente** en todo el
   rango medido: 499,986 $N$ pares $\times$ dos valores de $z$ en el régimen
   principal (hasta $10^6$), 99,001 $N$ en la versión admisible, y cuatro regímenes
   de sensibilidad. Peor cociente observado en cualquier parte: $-0.0502$
   (admisible, $z=5$, $N=8006$) — margen $\ge3.3\times$ sobre el umbral.
2. La forma de cancelación que exhiben los datos **no** es cancelación de cola ni
   cancelación en promedio: es (i) rigidez de signo probada [T] en la parte
   clasificada ($S_0\ge0$ siempre), y (ii) compensación dentro de cada $N$ entre la
   masa del mismo signo y la masa cruzada, ambas de orden $0.1\,N\mathfrak S$, con la
   masa cruzada concentrada en un único canal identificable: perfiles positivos
   $\Omega=3$ con $m>D$ contra lados clasificados negativos ($m$ primo o $m=1$).
3. El peor cociente ($z=5$) no muestra decaimiento hacia 0 entre $N=30$ y $N=10^6$:
   se mantiene en $\approx-0.03\ldots-0.05$. Los datos son compatibles con un
   peor-caso límite estrictamente negativo y acotado muy por encima de $-1/6$ — y
   también con que el régimen asintótico verdadero se comporte de otro modo (ver 4).

**Lo que esto NO es.**
4. No es evidencia directa sobre el operador asintótico: el régimen medido usa $z$
   constante y $D=\sqrt N/2$ o $N^\alpha$, mientras el operador real tiene
   $z=e^{L/\ell^2}\to\infty$ y $D=\sqrt N/Y^2$ con $Y^2$ creciendo (a $N\le10^6$ el
   $D$ literal es 0: el operador asintótico no existe aún a estas escalas). Los dos
   límites ($z$ fijo vs $z\to\infty$) no se pueden intercambiar con estos datos.
   Tampoco se ha medido el kernel suavizado $T_F$ de los docs 203–205, solo el agudo.
5. Goldbach sigue abierta; la gráfica de progreso no se mueve (38%): nada de lo
   anterior cierra territorio asintótico.

**Qué quedaría por demostrar** (el blanco, ahora localizado con precisión):
una cota del tipo $B_{\mathrm{mix}}(N)\le A_{\mathrm{mix}}(N)+\frac{N\mathfrak S(N)}6$
para la parte mixta de §4.1, o equivalentemente controlar el canal
$\sum (\text{positivos }\Omega{=}3,\,m{>}D)\times(\text{clasificados negativos})$
contra la masa $(2,2)+(3,3)$ del mismo $N$. Por la §4.1, la parte
clasificada-clasificada ya no puede hacer daño nunca [T]; todo el peligro restante
vive en pares con un lado $m>D$, y dentro de ellos, mediblemente, en la capa $h=5$.

---

## 7. Cobertura y reproducibilidad

- Etapa 1: 349,522 + 439,010 + 419,734 + 6,267 = **1,214,533 instancias generadas =
  chequeadas**, aritmética entera exacta, 0 fallos.
- Etapa 2: $S_J$ para **todos** los $N$ pares de $[30,10^6]$ en el régimen principal
  (499,986 por cada $z$); $S_{\mathrm{adm}}$ para todos los de $[2000,2\cdot10^5]$
  (99,001 por cada $z$); sensibilidad: todos los de $[2000,2\cdot10^5]$ en 4
  regímenes (99,001 c/u). Sin submuestreo en ninguna suma principal.
- Etapa 3: 17 $N$ disecados por completo (todos sus pares $n\in J$).
- Etapa 4: 9,001 $N$ por régimen con descomposición completa por capas, más la
  descomposición por capas de los $N$ grandes de la Etapa 3.
- Scripts: `etapa1.py`, `etapa2.py`, `etapa2_ext.py`, `sens.py`, `fix5.py`,
  `etapa34.py`, `etapa4.py`, `checks.py` (directorio de trabajo `g218`), con las
  verificaciones cruzadas de la §3 ejecutadas y registradas arriba.
