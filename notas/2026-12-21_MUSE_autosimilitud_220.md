# Doc 220 — Test de auto-similitud del canal mixto: la sub-suma con $p\mid n$ NO se reescala a nivel $N/p$

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, continuación del doc 219 (hipótesis [H]
de su §4), bajo la orden permanente de Dal de crear el objeto nuevo.
**Estado:** documento local. No publicado, no subido, no enviado.

**Pregunta.** El doc 219 encontró que el evento $p\mid N$ ($p>z$) deprime el defecto
$D(N)=B_{\mathrm{mix}}-A_{\mathrm{mix}}$ con peso $\approx\kappa\log p/(p-1)$, y dejó
como mecanismo conjetural [H] que la sub-suma sobre pares con $p\mid n$ «debería
reescalarse a una suma de nivel $N/p$». Este documento formula ese reescalado con
precisión desde la definición del kernel, lo somete a test numérico exhaustivo en el
régimen finito de los docs 218–219 ($z$ constante, $D=\lfloor\sqrt N/2\rfloor$,
$J=(N/3,2N/3)$, $T=\rho_z U_D$), y lo decide: **falla, en ambos regímenes, y la
propia identidad exacta del kernel explica por qué tenía que fallar.**

---

## 1. Formulación

Para $N$ par, $p>z$ primo con $p\mid N$, y la descomposición de pares de $J$ en
clasificados / mixtos de los docs 218–219:

$$B_{\mathrm{mix}}^{(p)}(N)=-\!\!\sum_{\substack{n\in J,\ p\mid n\\ \text{par mixto}}}
\min(T(n)T(N-n),0),\qquad
A_{\mathrm{mix}}^{(p)}(N)=\!\!\sum_{\substack{n\in J,\ p\mid n\\ \text{par mixto}}}
\max(T(n)T(N-n),0).$$

Como $p\mid N$, $p\mid n\Rightarrow p\mid N-n$ automáticamente: es la sub-suma sobre
pares «alineados en $p$». Escribiendo $n=pn'$, $N-n=p(N'-n')$ con $N'=N/p$, la
hipótesis [H] afirma que $B_{\mathrm{mix}}^{(p)}(N)$ (y análogamente $A$) es,
exacta o asintóticamente, un factor cerrado por la masa del canal a nivel $N'$.

## 2. Qué dice la definición del kernel (derivación exacta)

**Identidad [T, algebraica].** Sea $p>z$ primo, $p\nmid n'$, $n=pn'$. Los divisores
de $n$ son $d'$ y $pd'$ con $d'\mid n'$, y $\mu(pd')=-\mu(d')$. Entonces, con
$M_D(n')=\sum_{d'\mid n',\,d'>D}\mu(d')$:

$$\boxed{\;U_D(pn')=\log p\cdot M_D(n')+U_D(n')-U_{D/p}(n')\;}$$

(umbral $D/p$ leído como $\lfloor D/p\rfloor$; $\rho_z(pn')=\rho_z(n')$ pues $p>z$).
Verificación numérica de la identidad: **282 tests** aleatorios
($p\in\{7,\dots,37\}$, $n'\le3000$, $D\in\{22,40,55,80,111\}$), **0 fallos**, peor
error $7.1\cdot10^{-15}$.

Tres consecuencias estructurales, visibles ya en la fórmula:

1. **No hay factor escalar.** $T(pn')$ no es un múltiplo de ningún kernel de un
   solo nivel: es la suma de tres términos — un término de masa-$\mu$ con peso
   $\log p$, el kernel al umbral $D$ y el kernel al umbral $D/p$ — todos a nivel
   $n'$, ninguno al umbral $D(N')=D/\sqrt p$ que el reescalado ingenuo necesitaría.
2. **La rugosidad desciende, la clasificación no.** $\rho_z$ pasa intacta
   ($p>z$), pero $m_D(pn')=p\cdot m_D(n')$ si $p\le D$: un lado clasificado a
   nivel $N'$ puede dejar de serlo a nivel $N$ y viceversa. La frontera
   clasificado/mixto — que es donde viven $A_{\mathrm{mix}}$ y $B_{\mathrm{mix}}$ —
   no desciende por $p$.
3. El caso $p\mid n'$ ($p^2\mid n$) tiene otra estructura de divisores
   ($\mu(pd')=0$ si $p\mid d'$); es una fracción $\sim1/p$ de la sub-suma y está
   incluido en la medición, pero la identidad de arriba ya basta para vetar el
   reescalado exacto en el caso genérico.

La derivación, por tanto, no sugiere un candidato con $D(N/p)$: sugiere, como
mucho, comparar contra el nivel $N'$ con umbrales $D/p$ (el umbral nuevo que la
identidad introduce) o $D$ (el que persiste). Los tres se miden.

## 3. Validación de la reconstrucción (código g218/g219 perdido; reconstruido)

Antes de medir, la implementación (`g220/core.py`, desde las definiciones de los
docs 218–219) reprodujo las cifras publicadas exigidas:

| Cifra | Publicado (docs 218–219) | Reproducido |
|---|---:|---:|
| $\mathfrak S(30030)$ | $5.12126$ | $5.12126$ |
| $S_J(3000)$, $z=5$ | $199.302215$ | $199.302215$ |
| Disección $N=12484$, $z=5$: $S$, $S_0$, $A$, $B$ sobre $N\mathfrak S$ | $-0.0494$, $+0.0467$, $0.0502$, $0.0995$ | $-0.0494$, $+0.0467$, $0.0502$, $0.0995$ |
| Dip de $13\mid N$ en $D(N)/N$, $z=5$, $[2000,2\cdot10^5]$ | $0.1258\to0.0982$ ($-22\%$) | $0.1258\to0.0983$ ($-21.9\%$) |
| Serie CSV del doc 219 ($S_J,S_0,A_{\mathrm{mix}},B_{\mathrm{mix}}$ en $N=2000,2002,5000$, $z=5,11$) | — | acuerdo $\le4.6\cdot10^{-7}$ |

Identidad $B_{\mathrm{mix}}-A_{\mathrm{mix}}=S_0-S_J$ verificada al punto flotante.
**Validación superada.**

## 4. Medición — cobertura

**Todos** los pares $(N,p)$ con $N$ par en $[2000,5\cdot10^4]$,
$p\in\{7,11,13,17,19,23,29,31,37\}$, $p\mid N$, $p>z$:
$z=5$: **13,426 generados = chequeados**; $z=11$: **7,815 generados = chequeados**.
Sin submuestreo. Para cada par: $A^{(p)},B^{(p)}$ a nivel $N$ y
$A_{\mathrm{mix}}(N'),B_{\mathrm{mix}}(N')$ a nivel $N'=N/p$ con tres umbrales:
$D_1=D(N')$ (ingenuo), $D_2=\lfloor D(N)/p\rfloor$ (guiado por la identidad),
$D_3=D(N)$ (congelado). Datos: `g220/220_datos.csv` (21,241 filas).

## 5. Resultados

### 5.1 Régimen $z=11$: fracaso total, por anulación del denominador

En los **7,815** pares, $B_{\mathrm{mix}}(N';D_i)=0$ para los tres umbrales
$i=1,2,3$ (en el subconjunto maduro $N'\ge2000$: 1,798 de 1,798), mientras
$B^{(p)}(N)>0$ en 6,852 pares (1,798 de 1,798 en el subconjunto maduro). A nivel
$N'$ el canal cruzado con $z=11$ está vacío a estas escalas (coherente con el
doc 218: con $z=11$ la suma casi nunca es negativa); a nivel $N$ la sub-suma
alineada es estrictamente positiva. **Ningún factor, finito o no, reescala una
masa positiva a una masa idénticamente cero.** Lo mismo, atenuado, para la masa
$A$ en $z=11$ (cocientes con relIQR $1.5$–$1.8$ donde el denominador no se anula).

### 5.2 Régimen $z=5$, masa $B$: el denominador se anula en el 41% y el cociente no concentra

- Con $D_1$: $B_{\mathrm{mix}}(N';D_1)=0<B^{(p)}(N)$ en **5,462 de 13,426** pares.
  Sobre los 7,774 restantes, el cociente crudo $R_1=B^{(p)}/B_{\mathrm{mix}}(N';D_1)$
  tiene mediana $14.5$ y dispersión relativa (IQR/mediana) $1.87$.
- Por $p$ (mediana de $R_1$): $6.7$ ($p=7$), $12.7$ ($11$), $16.6$ ($13$), $25.7$
  ($17$), $31.6$ ($19$), $44.2$ ($23$), $52.6$ ($29$), $56.2$ ($31$), $61.2$ ($37$):
  crece con $p$ más rápido que $p$ y sin estabilizarse; relIQR $0.93$–$1.39$ en
  cada $p$. Ningún candidato cerrado ($1$, $1/p$, $1/(p-1)$, $\log p/(p-1)$,
  $p/(p-1)$, $(p-1)/p$, $\log p/\log N'$) se acerca: el más próximo, la constante
  $1$, queda a $\ge475\%$ de la mediana en cada $p$.
- Por bandas de $N$ la mediana de $R_1$ **decrece** ($22.1\to21.1\to15.7\to11.2$)
  mientras su relIQR **crece** ($0.84\to1.29\to2.03\to1.90$): el error no decae
  con $N$; la dispersión aumenta. No hay convergencia asintótica a constante
  alguna.
- Los umbrales de la derivación lo hacen peor, no mejor: con $D_2=D(N)/p$ el
  denominador solo es no nulo en 1,652 pares (mediana del cociente $12.0$,
  relIQR $0.92$); con $D_3=D(N)$, en 4,901 (mediana $22.0$, relIQR $1.75$).

### 5.3 El candidato más cercano: la escala trivial de tamaño, solo en mediana

Normalizando por densidad, $B^{(p)}(N)\big/\big[p\cdot\frac{\mathfrak S(N)}
{\mathfrak S(N')}\cdot B_{\mathrm{mix}}(N';D_1)\big]$, y restringiendo al régimen
maduro $N'\ge2000$ (5,643 pares; denominador cero solo en 337), las medianas por
$p$ son $0.71$–$0.97$ para $p\le13$ (mejor: $p=13$, $v_p=1$: $0.972$; $p=7$,
$v_p\ge2$: $0.950$) y derivan a $1.11$–$1.29$ para $p\ge17$. Es decir: **en
mediana**, la sub-suma alineada transporta aproximadamente su «cuota justa» de
tamaño — la masa que el nivel $N'$ tiene, multiplicada por el factor de escala
$p$ y el cociente de series singulares. Pero la dispersión relativa es
$0.67$–$1.60$ en cada celda $(p,v_p)$: el cociente individual se dispersa en un
orden de magnitud alrededor de la mediana. Una coincidencia de medianas con
dispersión del 100% que no decae no es una ley de auto-similitud [no es [E]]: es
la ausencia de estructura fina, compatible con que $B^{(p)}$ y $B_{\mathrm{mix}}(N')$
sean masas de canales distintos que solo comparten la escala.

### 5.4 Masa $A$: ni siquiera la mediana coopera

El cociente en densidad para $A^{(p)}$ (régimen maduro) tiene medianas
$2.49$–$3.01$ según $p$, con relIQR $\approx1.2$: la sub-suma alineada de la masa
del mismo signo es sistemáticamente $\sim3$ veces la predicción de escala del
nivel $N'$, con otro factor que el de $B$ ($\sim1$). Las dos masas del canal no
comparten ningún reescalado común — condición necesaria de cualquier
auto-similitud del canal — y por separado tampoco concentran.

### 5.5 Nota sobre el share (descartado como artefacto)

Sin normalizar por nivel, el share $B^{(p)}(N)/B_{\mathrm{mix}}(N)$ tiene medianas
$0.34\to0.13$ al crecer $p$ ($z=5$), muy por encima de $1/(p-1)$; un ajuste
$\sim0.88/\sqrt p$ sobre las medianas agrupadas se **deshace al separar por
bandas de $N$** (el producto share$\cdot\sqrt p$ recorre $1.79\to0.73$ para $p=7$
entre bandas): es la deriva de régimen del doc 219 §2 cruzada con la distribución
de múltiplos de $p$, no una ley. Se registra para que no se persiga.

## 6. Veredicto honesto

1. **La hipótesis [H] del doc 219 §4 queda refutada en el régimen finito.** No
   existe reescalado exacto ni asintótico de $B_{\mathrm{mix}}^{(p)}(N)$ ni de
   $A_{\mathrm{mix}}^{(p)}(N)$ a las masas del canal a nivel $N/p$: ni con el
   umbral ingenuo $D(N/p)$, ni con los umbrales que la derivación del kernel
   sugiere ($D(N)/p$, $D(N)$), ni en forma de densidad con el factor
   $p\,\mathfrak S(N)/\mathfrak S(N/p)$. En $z=11$ el fracaso es por anulación
   idéntica del objeto de nivel $N'$; en $z=5$, por no-concentración del
   cociente (dispersión $\sim100\%$, creciente con $N$) en todos los candidatos.
2. **La obstrucción es estructural, no numérica** [T a nivel de la identidad]:
   la identidad exacta de §2 descompone $T(pn')$ en tres términos de umbrales
   distintos más un término $\log p\cdot M_D(n')$, y la frontera
   clasificado/mixto no desciende por $p$ ($m_D(pn')=p\,m_D(n')$). El canal
   mixto no es auto-similar porque su propia definición (kernel con umbral +
   clasificación con umbral) no lo es.
3. **Consecuencia para el mecanismo del dip (doc 219 §4):** el dip de
   $p\mid N$ no es la sombra de una suma de nivel $N/p$ escondida dentro de la
   de nivel $N$. Tiene que producirse *dentro* del nivel $N$, por los términos
   locales de la identidad de §2 — el peso $\log p$ del término
   $\log p\cdot M_D(n')$ y la ventana de divisores $(D/p,D]$ del término
   $U_D-U_{D/p}$ — que es exactamente la forma que el peso empírico
   $\log p/(p-1)$ sugería (un $\log p$ de kernel y un $1/(p-1)$ de densidad
   local). El siguiente experimento, si se quiere perseguir el dip, es
   descomponer $B^{(p)}$ y $A^{(p)}$ según esos tres términos de la identidad,
   no buscar niveles escondidos.
4. Alcance: régimen finito de los docs 218–219 ($z$ fijo, $D=\sqrt N/2$,
   $N\le5\cdot10^4$ para las sub-sumas; validación hasta $2\cdot10^5$). El
   operador asintótico sigue sin medirse; Goldbach sigue abierta; la gráfica
   no se mueve (38%). Nada de esto se publica ni se envía.

## 7. Cobertura y reproducibilidad

- Validación previa (puerta obligatoria): 5 cifras de los docs 218–219
  reproducidas (§3) + acuerdo con la serie CSV del doc 219 $\le4.6\cdot10^{-7}$.
- Identidad del kernel: 282 tests, 0 fallos, peor error $7.1\cdot10^{-15}$.
- Sub-sumas: 13,426 ($z=5$) + 7,815 ($z=11$) pares $(N,p)$ generados =
  chequeados, cada uno con las tres comparaciones de nivel $N'$.
- Scripts: `g220/core.py`, `g220/validate_fast.py`, `g220/validate_dip.py`,
  `g220/main.py`, `g220/analyze.py`, `g220/analyze2.py`; datos:
  `g220/220_datos.csv`.
