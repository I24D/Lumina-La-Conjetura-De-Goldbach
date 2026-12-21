# Doc 223 — Las dos correlaciones del doc 222, decididas: ambas son composición de frontera, con residuos dentro de clase ≈ 0 (ρ_xT por la frontera clasificado/mixto en dos niveles; γ_33 por la frontera de celdas de ventana)

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, continuación de los docs 218–222,
bajo la orden permanente de Dal de crear conocimiento nuevo.
**Estado:** documento local. No publicado, no subido, no enviado.

**Pregunta.** El doc 222 derivó el dip salvo exactamente dos correlaciones que
la independencia no produce: $\gamma_{33}$ (alineada ventana–ventana,
$1{,}5$–$2{,}2\times$ el valor de independencia) y $\rho_{xT}\approx-0{,}11$
(unilateral ventana–socio, que carga el 81–100% de $\tilde U_3$). El mecanismo
conjeturado [E] en el doc 222 §4: la condición «par mixto» excluye socios
clasificados ($T$ muy negativo) cuando el lado $n$ es clasificado, pero no
cuando $x_3$ es grande. Este documento decide si ese mecanismo **explica** las
correlaciones: si son un efecto combinatorio de frontera, reconstruible desde
pesos y medias por clase con residuo dentro de clase $\approx0$, o covarianza
genuina residual.

**Resultado en una frase.** $\rho_{xT}$ queda **EXPLICADA** por la frontera
clasificado/mixto — el efecto de composición da el 137,5% de la covarianza
(sobrepasa: solo, daría $\rho=-0{,}149$ contra el medido $-0{,}109$) — y la
pieza compensadora, localizada en los socios mixtos de $\omega=3$, es a su vez
composición en una frontera más fina (rugoso × libre de cuadrados, 99% entre
subclases, 1% dentro): el residuo final dentro de clase es $-0{,}0055$
unidades de covarianza, el **1,4%** del total. $\gamma_{33}$ queda
**EXPLICADA, pero por otra frontera**: por clases de lado (clasificado/mixto)
la selección da $0{,}057$, *por debajo* de la independencia ($0{,}114$) — ese
mecanismo no la produce —; por **celdas de ventana** de los dos codivisores
(las celdas del lema de signo del doc 222) la reconstrucción por pesos y medias
da $0{,}166$ contra el medido $0{,}167$, con covarianza dentro de celda
$+0{,}001$ (0,6%): la correlación vive en la distribución conjunta de celdas
de la población alineada — el peso de la celda $(WL,WL)$ es $0{,}016$ contra
$0{,}0100$ bajo independencia de marginales ($\times1{,}60$) y esa celda carga
el 87% de $\gamma_{33}$.

Régimen: el finito de los docs 218–222 ($z$ constante,
$D=\lfloor\sqrt N/2\rfloor$, $J=(N/3,2N/3)$, diseño $N\in[2000,5\cdot10^4]$).
Instrumento: `g220/core.py` sin modificar; código nuevo en `g223/`.

---

## 1. Validación (puerta obligatoria, superada)

El instrumento se reconstruyó desde `g222/measure.py` añadiendo la clase del
socio a cada par. Antes de descomponer nada:

| Cifra | Publicado (doc 222) | Reproducido |
|---|---:|---:|
| Totales unilaterales por $(z,N,p)$: cnt, $\sum x_3$, $\sum T$, $\sum x_3T$ contra `222_unfact.csv` | — | **diferencia 0.0 exacta** en las 362.775 filas |
| $\sum x_3^2$ contra `222_unx32.csv` | — | diferencia 0.0 exacta |
| Alineado: $\sum_{gm} x_3y_3$ contra $a_{33}-b_{33}$ de `222_a33.csv` | — | máx $9{,}1\cdot10^{-13}$, 21.241 filas; conteos exactos |
| Estadística por par $(z{=}5,p{=}13)$: $E[x_3],E[T],E[x_3T],\sigma_{x_3},\sigma_T,\rho_{xT}$, fracción covarianza | $+0{,}788$, $-0{,}119$, $-0{,}495$, $2{,}145$, $1{,}723$, $-0{,}109$, $0{,}811$ | idénticos a 3 decimales |
| $\gamma_{33}$ ($z{=}5$, $p{=}13$, diseño) y $\gamma_{33}^{\mathrm{indep}}$ | $0{,}167$ / $0{,}114$ | $0{,}167$ / $0{,}114$ |
| Tabla del doc 218 para $T$ en socios clasificados **y rugosos** ($T=\rho\,U$: primo $\to0$; $m_D=1$ compuesto $\to-\log a$; $m_D$ primo $\to-\log m_D$; $m_D$ compuesto $\to0$) | [T] | **0 violaciones en 88.864.810 socios** chequeados por $(N,a)$ (47.946.050 en $z{=}5$ + 40.918.760 en $z{=}11$), tolerancia $10^{-2}$, peor error $1{,}5\cdot10^{-3}$ (aritmética flotante de la criba) |

**Incidencias del instrumento (registradas, corregidas, vueltas a correr).**
(i) La primera asignación de clases omitía el factor $\rho_z$ del socio: un
socio clasificado con un primo $\le z$ tiene $T=0$ y caía en la clase A; el
chequeo de la tabla lo cazó (las «violaciones» a tolerancia $10^{-9}$ eran
ese error más el error flotante de la criba, $\sim5\cdot10^{-4}$). (ii) La
primera pasada fina tenía un desplazamiento de índice en $\log n'$ que dejaba
la celda $WL$ vacía, en contradicción con el lema de signo; cazado y
corregido. Todas las cifras de abajo son de las corridas corregidas, y los
totales corregidos reproducen `g222` bit a bit (tabla de arriba).

**Clases del socio** (unilateral; $a=N-n$, $m_D(a)=\prod_{q\mid a,\,q\le D}q$):
**A**: clasificado, $\rho(a)=1$, $m_D$ primo $\Rightarrow T=-\log m_D$
(categoría C del doc 218). **B**: clasificado, $m_D=1$, $a$ compuesto
$\Rightarrow T=-\log a$ (categoría B). **C0**: clasificado con $T=0$ (primo,
$m_D$ compuesto, o $\rho(a)=0$). **M$\omega$**: no clasificado, por
$\omega(a)=1,\dots,5,\ge6$ (M1…M6).

---

## 2. $\rho_{xT}$: descomposición por clase del socio

Método: ley de covarianza total sobre la población unilateral $gm$ con el
peso por par $w=1/\mathrm{cnt}_{gm}(N,p)$ de `g222/corr.py` (cada $N$ pesa 1;
es exactamente la población cuyo cociente es $\rho_{xT}$):
$$\mathrm{Cov}(x_3,T)=\underbrace{\sum_c s_c\,( \bar x_c-\bar x)(\bar T_c-\bar T)}_{\text{between: pesos y medias por clase}}
+\underbrace{\sum_c s_c\,\mathrm{Cov}_c(x_3,T)}_{\text{within: residuo dentro de clase}}.$$

Celda titular ($z=5$, $p=13$; 10.696.923 pares, 22.154 valores de $N$;
$\bar x_3=+0{,}788$, $\bar T=-0{,}119$, $\mathrm{Cov}=-0{,}4013$):

| Clase | Peso (pares) | Peso $w$ | $\bar x_c$ | $\bar T_c$ | $\mathrm{Cov}_c$ | between | within |
|---|---:|---:|---:|---:|---:|---:|---:|
| A ($T=-\log m_D$) | 0,0673 | 0,0666 | $+2{,}541$ | $-3{,}042$ | $-0{,}096$ | $\mathbf{-0{,}3411}$ | $-0{,}0064$ |
| B ($T=-\log a$) | 0,0081 | 0,0090 | $+2{,}381$ | $-9{,}147$ | $-0{,}465$ | $\mathbf{-0{,}1288}$ | $-0{,}0042$ |
| C0 ($T=0$) | 0,2994 | 0,3055 | $+1{,}186$ | $0$ | $0$ | $+0{,}0144$ | $0$ |
| M1 | 0,0019 | 0,0025 | $+1{,}001$ | $-2{,}646$ | $-0{,}424$ | $-0{,}0014$ | $-0{,}0011$ |
| M2 | 0,1583 | 0,1680 | $+0{,}471$ | $+0{,}028$ | $+0{,}024$ | $-0{,}0078$ | $+0{,}0040$ |
| M3 | 0,3234 | 0,3210 | $+0{,}411$ | $+0{,}521$ | $+0{,}491$ | $-0{,}0776$ | $\mathbf{+0{,}1576}$ |
| M4 | 0,1320 | 0,1199 | $+0{,}184$ | $+0{,}004$ | $+0{,}005$ | $-0{,}0089$ | $+0{,}0006$ |
| M5 | 0,0096 | 0,0076 | $+0{,}018$ | $0$ | $0$ | $-0{,}0007$ | $0$ |
| **Total** | 1 | 1 | | | | $\mathbf{-0{,}5519}$ | $\mathbf{+0{,}1505}$ |

Suma: $-0{,}5519+0{,}1505=-0{,}4013=\mathrm{Cov}$ ✓. En unidades de $\rho$:
$\rho_{xT}=-0{,}109=\rho_{\mathrm{between}}\,(-0{,}149)+\rho_{\mathrm{within}}\,(+0{,}041)$.

**Lectura.**
- El efecto de composición (between) es el **137,5%** de la covarianza: las
  clases de socio muy negativo (A: $\bar T=-3{,}04$; B: $\bar T=-9{,}15$)
  tienen $\bar x_c\approx+2{,}4$–$2{,}5$, el triple de la media global: solo
  aparecen cuando el lado $n$ no es clasificado, y ahí $x_3$ es grande. Es el
  mecanismo del doc 222 §4, confirmado en signo y magnitud — y sobrepasa: sin
  ninguna covarianza dentro de clase, $\rho_{xT}$ sería $-0{,}149$, más
  negativo que el medido.
- Dentro de las clases clasificadas el residuo es $\approx0$ (A: $-0{,}006$;
  B: $-0{,}004$; C0: $0$ por construcción, $T\equiv0$), como predecía la
  hipótesis de exclusión pura.
- **El residuo within no es cero: es $+0{,}1505$ ($-37{,}5\%$), de signo
  contrario, y está concentrado en una sola clase**: M3 aporta $+0{,}1576$
  (el 105% del within total; las demás clases netean $-0{,}007$). El patrón
  se repite en las 16 celdas: M3 carga el 96–108% del within en $z=5$ y el
  119–153% en $z=11$ (donde el within total es ya pequeño: between
  105–116%, within $-5$…$-16\%$; en $z=5$ between 130–153%, within
  $-30$…$-53\%$ al crecer $p$).

**Confirmación directa del mecanismo (split por el estado del lado $n$,
$z{=}5$, $p{=}13$).** Si el lado $n$ es clasificado (2.050.907 pares), el
socio es mixto al 100%: las clases A, B y C0 tienen peso **exactamente 0**
(la exclusión, verificada en conteos, no solo en medias) y
$\bar x_3=+0{,}060$. Si el lado $n$ no es clasificado (8.646.016 pares), los
socios A∪B son el 9,3% de los pares con $\bar x_3=+2{,}716$, C0 el 37,0% con
$+1{,}277$ y los mixtos el 53,6% con $+0{,}572$.

**Segundo nivel: dentro de M3.** La covarianza dentro de M3
($\mathrm{Cov}_{M3}=+0{,}491$) se descompone por subclases
(rugoso $\rho(a)$) × (libre de cuadrados):

| Subclase | Peso en M3 | $\bar x$ | $\bar T$ | $\mathrm{Cov}_c$ | between | within |
|---|---:|---:|---:|---:|---:|---:|
| $\rho{=}0$, no l.c. | 0,762 | $+0{,}245$ | $0$ | $0$ | $+0{,}066$ | $0$ |
| $\rho{=}0$, l.c. | 0,173 | $+0{,}790$ | $0$ | $0$ | $-0{,}034$ | $0$ |
| $\rho{=}1$, no l.c. | 0,003 | $+1{,}389$ | $+8{,}402$ | $-0{,}111$ | $+0{,}023$ | $\approx0$ |
| $\rho{=}1$, l.c. | 0,062 | $+1{,}341$ | $+7{,}989$ | $+0{,}086$ | $\mathbf{+0{,}431}$ | $+0{,}005$ |
| **Total** | 1 | $+0{,}411$ | $+0{,}521$ | | $\mathbf{+0{,}486}$ (99,0%) | $\mathbf{+0{,}005}$ (1,0%) |

La pieza dominante es la subclase rugosa y libre de cuadrados (6,2% de M3):
socios $\Omega=3$ no clasificados con $T$ grande y positivo ($\bar T=+7{,}99$
— los perfiles (b+) del doc 218, $\Omega=3$ con $m>D$ y $E\ne\varnothing$) que
acompañan a $x_3$ sobre la media ($\bar x=+1{,}34$). En $z{=}11$, $p{=}13$:
$\mathrm{Cov}_{M3}=+0{,}050$, between entre subclases $+0{,}050$ (100%),
within $0{,}000$, con la misma subclase conductora ($\bar T=+9{,}82$).

**Residuo final de $\rho_{xT}$.** Sustituyendo la pieza M3 por su
descomposición de segundo nivel, el residuo dentro de clase de toda la
covarianza es $-0{,}0071$ (resto de clases) $+\ 0{,}3210\times0{,}005$
(dentro de subclases de M3) $=-0{,}0055$: el **1,4%** de $|\mathrm{Cov}|$
($\rho\approx-0{,}0015$).

**La misma contabilidad en unidades de $\tilde U_3$** (medias
$/(N\mathfrak S)$, $z{=}5$, $p{=}13$): A aporta $-0{,}00487$ y B $-0{,}00188$
— el 144% de $\tilde U_3=-0{,}00469$ —, M3 devuelve $+0{,}00207$ y el resto
$\approx0$ (M2 $+0{,}00006$, M1 $-0{,}00007$, M4 $+0{,}00001$, C0 $0$). La
suma por clases reproduce $\tilde U_3$ del doc 222.

> **Veredicto $\rho_{xT}$: EXPLICADA.** Es composición de frontera en dos
> niveles: (1) la frontera clasificado/mixto — los socios de $T$ muy
> negativo solo existen junto a lados $n$ no clasificados de $x_3$ grande —,
> que por sí sola daría $\rho=-0{,}149$; (2) dentro de los socios mixtos
> $\omega=3$, la subpoblación rugosa libre de cuadrados de $T$ grande
> positivo, que compensa $+0{,}041$ de $\rho$. Residuo dentro de las clases
> más finas: 1,4%. No queda covarianza genuina que derivar: quedan pesos y
> medias de clases deterministas.

---

## 3. $\gamma_{33}$: dos fronteras, solo una la explica

Población alineada $gm$ ($z{=}5$, $p{=}13$; 883.938 pares):
$x_3=-\rho(n')U_{D/p}(n')$, $y_3$ el análogo del socio, $n'+m'=N/p$.
$\gamma_{33}=\sum u\,x_3y_3/(E U_2\sum u)$ con $u=1/(N\mathfrak S)$ por par
(la definición del doc 222 vía $S_{33}/\Pi_{33}$).

**Por clases de lado (clasificado/mixto) — la frontera de la Parte 2 no
sirve.** La clase CC tiene 0 pares (la condición mixta, verificado); CM y MC
son espejo (219.115 pares cada una) y MM tiene 445.708. Descomposición:
$\gamma_{\mathrm{sel}}=0{,}057$ (medias por clase-par), $\gamma_{\mathrm{within}}
=+0{,}110$. La selección por esta frontera queda **por debajo de la
independencia** ($0{,}114$): no solo no explica el exceso
$\gamma_{33}-\gamma_{33}^{\mathrm{indep}}=+0{,}053$, es que aporta $-0{,}057$
en su contra. La covarianza dentro de clase-par vive en MM
($\mathrm{Cov}_{MM}=+1{,}081$, $E[x_3y_3]=1{,}594$ contra
$\bar x\bar y=0{,}513$; en CM/MC, $\mathrm{Cov}=+0{,}039$).

**Por celdas de ventana — la frontera que sí la explica.** Celda de un
codivisor según el lema de signo del doc 222 §2(c): **W0**: $x_3=0$;
**WL**: $x_3=\log n'$ exactamente ($U_{D/p}(n')=-\log n'$: $n'$ compuesto con
todo primo $>D/p$); **WO**: resto (celdas frontera, incluye $x_3<0$).
Descomposición de $\gamma_{33}$ por pares de celdas (pesos $u$):

| Celda | Peso | $\bar x$ | $\bar y$ | $E[xy]$ | $\mathrm{Cov}_c$ | aporte a $\gamma_{\mathrm{within}}$ |
|---|---:|---:|---:|---:|---:|---:|
| W0×W0 | 0,787 | 0 | 0 | 0 | 0 | 0 |
| W0×WL + WL×W0 | 0,164 | 0 / 6,74 | 6,74 / 0 | 0 | 0 | 0 |
| **WL×WL** | **0,016** | **6,80** | **6,80** | **46,50** | $+0{,}261$ | $+0{,}001$ |
| WL×WO + WO×WL | 0,006 | 7,12 / 2,44 | 2,44 / 7,12 | 17,19 | $-0{,}179$ | $\approx0$ |
| WO×WO | 0,001 | 2,47 | 2,47 | 6,09 | $-0{,}005$ | $\approx0$ |
| W0×WO + WO×W0 | 0,026 | 0 / 2,62 | 2,62 / 0 | 0 | 0 | 0 |
| **Total** | 1 | | | | | $\gamma_{\mathrm{within}}=+0{,}001$ |

$\gamma_{33}=0{,}167=\gamma_{\mathrm{sel,celdas}}\ (0{,}166)+\gamma_{\mathrm{within,celdas}}\ (+0{,}001)$.
Dentro de MM solo: $\gamma=0{,}310=0{,}308+0{,}002$. Mismo patrón en las
otras celdas titulares: $(z{=}5,p{=}7)$: $0{,}216=0{,}215+0{,}001$;
$(z{=}11,p{=}13)$: $0{,}073=0{,}073+0{,}000$.

**El enriquecimiento, medido contra las marginales de apariciones.** Sobre
todas las apariciones $n'$ (16.000.051 por $(z,p{=}13)$, momentos
reproducidos: $E[\rho U_{D/p}]=-0{,}766$, $E[(\rho U_{D/p})^2]=5{,}148$), las
celdas pesan W0 $0{,}8734$, WL $0{,}1002$ (media de $x_3$: $7{,}04$), WO
$0{,}0264$. Bajo independencia de marginales, la celda (WL,WL) pesaría
$0{,}1002^2=0{,}0100$; en la población alineada $gm$ pesa $0{,}016$
($\times1{,}60$), y con $E[x_3y_3\mid WL,WL]=46{,}50$ carga
$0{,}016\times46{,}50/5{,}148=0{,}145$ de $\gamma_{33}$: el **87%**. La
correlación ventana–ventana es, medida, la co-ocurrencia enriquecida de la
celda del lema en los dos codivisores ligados por $n'+m'=N/p$ bajo el filtro
$gm$ — composición de la población alineada, no covarianza dentro de celda
(la de (WL,WL) es $+0{,}261$ sobre medias de $6{,}80$: aporta $+0{,}001$ a
$\gamma$).

> **Veredicto $\gamma_{33}$: EXPLICADA como selección, pero NO por el
> mecanismo conjeturado.** La frontera clasificado/mixto aporta en contra
> ($-0{,}057$ frente a independencia); la frontera que la reconstruye es la
> de **celdas de ventana de los codivisores**: dados los pesos conjuntos de
> celdas y las medias por celda, $\gamma_{33}$ se reconstruye a $0{,}001$
> (0,6%). El residuo dentro de celda es $\approx0$ en todas las celdas
> titulares medidas.

---

## 4. Qué queda derivado y qué queda abierto (enunciado preciso)

1. **En el modelo finito, la derivación del dip del doc 222 se completa en
   su contabilidad**: las dos correlaciones que quedaban como inputs medidos
   no son covarianzas genuinas dentro de ninguna clase natural — son
   composición (pesos × medias) en fronteras deterministas explícitas:
   $\rho_{xT}$ en la frontera clasificado/mixto del socio (nivel 1) y en la
   frontera (rugoso × libre de cuadrados) dentro de los socios mixtos
   $\omega=3$ (nivel 2); $\gamma_{33}$ en la frontera de celdas de ventana
   de los codivisores. Residuos dentro de clase: 1,4% ($\rho_{xT}$) y 0,6%
   ($\gamma_{33}$). En ese sentido preciso, el único input combinatorio de
   la derivación es **la distribución conjunta de clases en la frontera** —
   para $\rho_{xT}$ es la frontera clasificado/mixto (con su refinamiento
   interno); para $\gamma_{33}$ es la distribución conjunta de celdas bajo
   $n'+m'=N/p$.
2. **Lo que NO se ha hecho**: derivar esos pesos y medias desde las
   definiciones. Los pesos de clase son densidades de conjuntos aritméticos
   explícitos (p. ej. $P(\text{socio}\in A)$, $P(n'\in WL \wedge m'\in WL)$)
   y las medias son momentos condicionados del mismo tipo que los que el
   doc 222 §3 derivó por intercambio de divisores para las apariciones sin
   condicionar. La pieza genuinamente aditiva es el enriquecimiento
   $\times1{,}60$ de (WL,WL): una probabilidad conjunta bajo la restricción
   $n'+m'=N/p$, no un momento de un solo lado. Derivarla es el siguiente
   paso finito natural, y es de naturaleza distinta a todo lo anterior:
   es una densidad conjunta de dos lados ligados por la suma.
3. **Análogo asintótico**: nada de esto mide el operador con
   $z\to\infty$, $D=\sqrt N/Y^2$ y $T_F$ suavizado. Las fronteras aquí son
   las del régimen finito ($z$ constante, $D=\lfloor\sqrt N/2\rfloor$); que
   las dos correlaciones sean composición de frontera en el modelo finito
   no deriva sus análogos asintóticos, donde la frontera clasificado/mixto
   es el estrato genérico mismo. Goldbach sigue abierta y la gráfica no se
   mueve (38%). Nada de esto se publica ni se envía.

Etiqueta global: **[E fuerte]** — descomposiciones exactas (ley de
covarianza total, identidad contable verificada al dígito en cada celda)
sobre el régimen finito medido; los veredictos «explicada» son sobre ese
régimen y esas clases, con residuos declarados.

## 5. Cobertura y reproducibilidad

- Validación previa (puerta, §1): totales contra `g222` bit a bit
  (362.775 filas unilaterales; 21.241 alineadas); estadística de corr.py y
  $\gamma_{33}$ reproducidos; tabla del doc 218 en 88.864.810 socios.
- Diseño completo sin submuestreo: pares unilaterales $gm$ generados =
  chequeados: 78.464.284 ($z{=}5$) + 49.686.125 ($z{=}11$); pares alineados
  $gm$: 6.472.287 + 2.739.899. Celda titular unilateral: 10.696.923 pares;
  alineada: 883.938 pares.
- Descomposiciones: las 16 celdas $(z,p)$ unilaterales y las alineadas se
  calcularon todas; el texto detalla $(5,13)$ y confirma patrón en
  $(5,7)$ y $(11,13)$ para $\gamma_{33}$ y en las 16 celdas para el
  dominio de M3 en el residuo de $\rho_{xT}$.
- Scripts: `g223/measure_decomp.py`, `g223/check_table.py`,
  `g223/measure_fine.py`, `g223/analyze.py`, `g223/analyze_fine.py`.
  Datos: `g223/223_un_class.csv`, `223_un_tot.csv`, `223_un_nstate.csv`,
  `223_al_class.csv`, `223_al_tot.csv`, `223_al_cell.csv`, `223_un_m3.csv`,
  `223_app_cell.csv`. Núcleo: `g220/core.py` sin modificar.
