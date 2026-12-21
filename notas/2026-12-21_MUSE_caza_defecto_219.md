# Doc 219 — Caza de estructura en el defecto de compensación del canal mixto

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, por orden directa de Dal (11:13 EST:
«Eso es lo que quiero y deseo que puedas crear ese objeto nuevo… Solamente así
podremos romper la paridad»).
**Estado:** documento local. No publicado, no subido, no enviado.

**Pregunta.** El doc 218 localizó todo el déficit de la desigualdad con signo en el
canal mixto y lo midió como compensación por $N$ entre dos masas,
$B_{\mathrm{mix}}$ (cruzada) y $A_{\mathrm{mix}}$ (mismo signo). Este documento caza
la **forma cerrada del defecto**

$$D(N)=B_{\mathrm{mix}}(N)-A_{\mathrm{mix}}(N)=S_0(N)-S_J(N),
\qquad d(N)=\frac{D(N)}{N\mathfrak S(N)},$$

en el régimen finito del doc 218 ($z$ constante, $D=\lfloor\sqrt N/2\rfloor$,
$J=(N/3,\,2N/3)$, $T=\rho_z U_D$ con las definiciones exactas de los docs 197–200):
si $D(N)$ se factoriza a través de un objeto aritmético de $N$, ese objeto es un
candidato a «objeto nuevo» y la compensación gana una posible ruta algebraica; si
no, la compensación es genuinamente analítica y también eso es conocimiento.

---

## 1. Reconstrucción y validación (el código del doc 218 no sobrevivió)

El directorio de trabajo `g218` del doc 218 no existe ya en el workspace. La
implementación se reconstruyó desde las definiciones del propio doc 218
($U_D=\Lambda-\sum_{d\mid n,\,d\le D}\mu(d)\log(n/d)$ por criba en bloques de
$D$ constante; clasificación por $m(n)\le D$; $S_0$ vía el kernel clasificado
$T_{\mathrm{cl}}$) y se validó reproduciendo **cinco** cifras publicadas del
doc 218 antes de seguir:

| Cifra del doc 218 | Publicado | Reproducido |
|---|---:|---:|
| $\mathfrak S(30030)$ | $5.12126$ | $5.12126$ |
| $S_J(3000)$, $z=5$, fuerza bruta por dos vías | $199.302215$ | $199.302215$ |
| Peor cociente $z=5$, $[30,2\cdot10^5]$ | $-0.049366$ en $N=12484$ | $-0.049367$ en $N=12484$ |
| Peor cociente $z=11$; único $S<0$ (salvo cero numérico) | $-0.000732$ en $N=155224$ | $-0.000732$ en $N=155224$ |
| Disección $N=12484$, $z=5$: $S$, $S_0$, $A$, $B$ sobre $N\mathfrak S$ | $-0.0494$, $+0.0467$, $0.0502$, $0.0995$ | $-0.0494$, $+0.0467$, $0.0502$, $0.0995$ |

Además: $T$ por criba vs fuerza bruta en 2,000 muestras $(n,D,z)$: 0 discrepancias;
$2C_2=1.32032372$ calculado (cola $p>10^6$ omitida, $\sim10^{-7}$) vs
$1.3203236317$ teórico. **Validación superada: la reconstrucción es el mismo objeto
que el del doc 218.**

*Definiciones operativas del defecto.* Lado clasificado: libre de cuadrados con
$m(n)=\prod_{p\mid n,\,p\le D}p\le D$ (doc 199). $S_0$ = suma sobre pares con
ambos lados clasificados o de $T=0$; pares mixtos = el resto. $A_{\mathrm{mix}}$ =
masa de productos $>0$ sobre pares mixtos; $B_{\mathrm{mix}}$ = $-$masa de
productos $<0$. Entonces $D(N)=S_0(N)-S_J(N)$ exactamente, y por la rigidez del
doc 218 §4.1 [T] la parte clasificada nunca resta: todo $D(N)$ es arrastre del
canal mixto.

## 2. La serie del defecto — cobertura

Calculada para **todos** los $N$ pares de $[30,2\cdot10^5]$ (99,986 valores por
$z$; generados = chequeados, sin submuestreo) y analizada en $[2000,2\cdot10^5]$
(**99,001 valores por $z$**). Serie completa en `219_defecto_serie.csv`
($N$, $\mathfrak S(N)$, y por $z\in\{5,11\}$: $S_J$, $S_0$, $A_{\mathrm{mix}}$,
$B_{\mathrm{mix}}$, $D$, $d$).

Estadística de $d(N)$ en $[2000,2\cdot10^5]$:

| | media | mediana | mín | máx | std | $D(N)<0$ | $D(N)\approx0$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $z=5$ | $+0.06298$ | $+0.06589$ | $-0.03178$ ($N=3038$) | $+0.11997$ ($N=169306$) | $0.02152$ | 486 (0.5%) | 31 |
| $z=11$ | $+0.02955$ | $+0.03146$ | $-0.02062$ ($N=4982$) | $+0.06404$ ($N=155224$) | $0.01371$ | 1,929 (1.9%) | 1,456 |

El defecto es abrumadoramente positivo ($D(N)>0$: el canal mixto resta en casi
todo $N$), con media creciente por rangos — deriva de régimen, no de $N$
individual: media de $d$ por rango ($z=5$): $0.029$ en $[2000,2\cdot10^4]$,
$0.051$, $0.063$, $0.073$ en $[10^5,2\cdot10^5]$; ($z=11$): $0.003$, $0.017$,
$0.028$, $0.039$. $B_{\mathrm{mix}}$ y $A_{\mathrm{mix}}$ crecen ambos con el
rango; $B$ más rápido. Esta deriva es la primera advertencia: cualquier «ley»
del defecto en este régimen lleva constantes que dependen de la escala
(vía $D=\lfloor\sqrt N/2\rfloor$), y los ajustes globales no transfieren entre
rangos (ver §4).

## 3. Batería de candidatos — descartados

Para cada candidato: contraste sobre los 99,001 valores (salvo $h$, submuestra).
Ninguno da identidad exacta (residual 0); se reporta la fuerza estadística real.

| Candidato | Resultado | Veredicto |
|---|---|---|
| $\lambda(N)$ | medias por clase difieren en $0.0003$ ($z=5$), $0.0001$ ($z=11$), vs std $0.0215$/$0.0137$ | **descartado** |
| $\mu(N)$ | spread de medias $0.0018$ / $0.0003$ | **descartado** |
| Caracteres cuadráticos $(N/p)$, $p\le47$ | clases $\pm1$ idénticas; la clase $0$ es el evento $p\mid N$ (ver §4) | **descartado** como carácter; el evento $p\mid N$ no |
| $N\bmod m$, $m\in\{3,5,8,16,25,32\}$ | spreads $\le0.0018$ | **descartado** |
| $N\bmod m$, $m\in\{7,11,13\}$ | solo difiere la clase $0$ ($=p\mid N$) | se reduce a §4 |
| $v_2(N)$ | spread $0.0018$ / $0.0007$ | **descartado** |
| $\mathfrak S(N)$ (y $\log\mathfrak S$) | corr $-0.135$ / $-0.141$ ($z=5$); $-0.030$ ($z=11$) — eco débil de los factores locales de §4 vía $\prod_{p\mid N}\frac{p-1}{p-2}$ | no es el objeto |
| $r_2(N)$ (repr. suma de dos cuadrados) | corr $+0.088$ ($z=5$), $-0.026$ ($z=11$); signo inestable entre regímenes | **descartado** |
| $h(-4N)$ (formas reducidas, submuestra de 951 $N$ en $[2000,40000]$, paso 40) | corr$(d,h)=+0.37$, corr$(d,\log h)=+0.42$, pero corr$(d,h/\sqrt N)=-0.03$: la correlación es el crecimiento $\sim\sqrt N$ de $h$ cruzado con la deriva de régimen de $d$ | **artefacto de escala; descartado** |
| $\mathrm{rad}(N)$ como determinante | razón var. intra-clase / var. total: $0.686$ ($z=5$), $0.963$ ($z=11$); 4,242 clases con $\ge5$ miembros, 37,434 $N$ | no determina $d$; la parte que explica en $z=5$ es exactamente §4 |
| $\Omega(N)$ | dependencia real pero derivada: más factores primos $>z$ ⇒ más eventos §4 acumulados | consecuencia de §4, no objeto |

## 4. La única estructura: el evento $p\mid N$ para $p>z$

**Hallazgo [E, estadístico, consistente entre regímenes].** Para todo primo
$p>z$, el evento $p\mid N$ **deprime** $d(N)$ en una cantidad
$\mathrm{dip}(p)>0$; para $p\le z$ no hay efecto (medias idénticas en ambos
regímenes: $p\in\{3,5\}$ con $z=5$; $p\in\{7,11\}$ con $z=11$). La huella es
exactamente «$p$ puede dividir un lado rugoso»: los primos $\le z$ nunca dividen
un lado del soporte y no dejan huella en $N$; los $>z$, sí.

Magnitudes (rango completo $[2000,2\cdot10^5]$, medias de $d$ con $p\nmid N$
menos con $p\mid N$):

| $p$ | dip ($z=5$) | dip$\cdot\frac{p-1}{\log p}$ | dip ($z=11$) | dip$\cdot\frac{p-1}{\log p}$ |
|---:|---:|---:|---:|---:|
| 7 | $0.0276$ | $0.085$ | — (sin efecto) | — |
| 11 | $0.0205$ | $0.085$ | — (sin efecto) | — |
| 13 | $0.0181$ | $0.085$ | $0.0117$ | $0.055$ |
| 17 | $0.0150$ | $0.085$ | $0.0087$ | $0.049$ |
| 19 | $0.0142$ | $0.087$ | $0.0077$ | $0.047$ |
| 23 | $0.0128$ | $0.090$ | $0.0062$ | $0.043$ |
| 29 | $0.0108$ | $0.090$ | $0.0044$ | $0.037$ |
| 31 | $0.0103$ | $0.090$ | $0.0039$ | $0.034$ |
| 37 | $0.0084$ | $0.084$ | $0.0029$ | $0.029$ |
| 41 | $0.0074$ | — | $0.0025$ | $0.027$ |
| 43 | $0.0069$ | — | $0.0022$ | $0.025$ |
| 47 | $0.0060$ | $0.071$ | $0.0017$ | $0.020$ |

**Ley empírica ($z=5$):** $\mathrm{dip}(p)\approx\kappa\,\dfrac{\log p}{p-1}$ con
$\kappa\approx0.085$–$0.090$ constante en $p\in[7,37]$ (desviación $\lesssim6\%$).
Para $z=11$ la forma $\log p/(p-1)$ sobreestima sistemáticamente al crecer $p$
($\kappa$ efectivo decrece de $0.055$ a $0.020$): la ley es exacta de forma solo
como familia; su constante — y en $z=11$ hasta su cola — depende del régimen.

Propiedades verificadas del efecto:

- **Es un evento, no una valuación:** $v_p(N)=1$ y $v_p(N)\ge2$ dan la misma
  media (p. ej. $p=13$, $z=5$: $0.0462$ vs $0.0465$, contra $0.0644$ si $13\nmid N$).
- **No es artefacto de la normalización** $\mathfrak S(N)$: el dip persiste en
  $D(N)/N$ sin normalizar ($p=13$, $z=5$: $0.1258\to0.0982$, $-22\%$; el factor
  local de $\mathfrak S$ solo explicaría un $-8\%$ relativo).
- **Se reparte entre las dos masas:** $p\mid N$ encoge $B_{\mathrm{mix}}$ y
  agranda $A_{\mathrm{mix}}$ (p. ej. $z=5$, $p=13$: dip en $B$ $=+0.0126$, dip
  en $A$ $=-0.0055$; total $0.0181$). Cuando $p\mid N$, los pares con $p\mid n$
  tienen también $p\mid N-n$: el canal gana pares «alineados» en $p$, y eso
  mueve ambas masas en la dirección de la compensación.
- **Crece con la escala:** por rangos, $\kappa$ ($z=5$, $p=13$) vale $0.044$,
  $0.077$, $0.083$, $0.095$; el dip acompaña a la deriva de §2. Dentro de un
  rango estrecho, el modelo lineal $d\sim\alpha+\sum_{p>z,\,p\le47}\beta_p
  \mathbf 1_{p\mid N}$ alcanza $R^2=0.76$ ($z=5$, rango $[10^5,2\cdot10^5]$) y
  $0.51$ ($z=11$); pero ajustado en $[2000,10^5]$ y probado en $[10^5,2\cdot10^5]$
  da $R^2=-0.58$ ($z=5$) y $-4.85$ ($z=11$): **no hay forma cerrada con
  constantes fijas**; la estructura es real pero su parametrización es de
  régimen.
- La correlación corr$(d(N),d(2N))=0.80$ ($z=5$), $0.64$ tras quitar medias por
  rango, es en gran parte esta misma estructura: $N$ y $2N$ comparten los
  divisores primos impares, luego comparten los dips.

**Objeto candidato $X(N)$ (forma que sugieren los datos).**

$$d(N)\;\approx\;\bar d(\text{escala})\;-\;\kappa(z,\text{escala})
\sum_{\substack{p\mid N\\ p>z}}\frac{\log p}{p-1}\;+\;\varepsilon(N),
\qquad \mathrm{std}(\varepsilon)\approx\tfrac12\,\mathrm{std}(d)\ \text{dentro de rango}.$$

Es decir: el defecto admite una **corrección local multiplicativa en espíritu**
— una suma sobre los primos $>z$ que dividen a $N$, con peso local
$\log p/(p-1)$ — pero solo como ley estadística con constantes de régimen y un
residuo del mismo orden que la mitad de la señal. **No es una identidad** [no es
[T]]: el residuo no es cero en ningún subconjunto de densidad positiva, y
$\varepsilon(N)$ no se reduce con ningún candidato de §3.

*Sumabilidad y relevancia para la cancelación.* Como función de $N$,
$\sum_{p\mid N,\,p>z}\frac{\log p}{p-1}$ es una suma de factores locales
acotada típicamente por $O(1)$ (y por $\log N$ en el peor caso): es del tipo de
los factores locales de $\mathfrak S(N)$, no un objeto con cancelación propia.
Si una identidad exacta con esta forma existiera para el operador asintótico,
su papel sería el de un **factor local explícito del término principal del
defecto** — útil para *calcular* $D(N)$, no para *acotarlo*: la cancelación que
Goldbach necesita vive entre $n$ y $N-n$ dentro de la suma, y $X(N)$ no toca
esa suma; solo modula, primo a primo de $N$, cuánto resta el canal. Además la
ley se midió en el régimen finito ($z$ fijo, $D=\sqrt N/2$); nada garantiza un
análogo con $z\to\infty$, donde el conjunto de primos «que dejan huella»
crecería con $N$ y la suma $\sum_{p\mid N}\log p/(p-1)$ cambiaría de naturaleza.

*Mecanismo conjetural [H], no verificado:* cuando $p\mid N$ ($p>z$), la sub-suma
sobre pares con $p\mid n$ (luego $p\mid N-n$) debería reescalarse a una suma de
nivel $N/p$ con el kernel modificado por los divisores en $p$; el peso
$\log p/(p-1)$ es la forma que una identidad local así imprimiría en las medias
(el $\log p$ de los valores del kernel en lados divisibles por $p$; el
$1/(p-1)$ de la densidad de esos pares entre los rugosos). Verificarlo exige
descomponer los pares por $p\mid n$, cosa que la serie de totales no guarda:
queda como el siguiente experimento identificado, no como resultado.

## 5. Veredicto honesto

1. **No apareció ninguna identidad exacta.** El defecto no se factoriza a
   través de $\lambda$, $\mu$, caracteres cuadráticos, $r_2$, $h(-4N)$,
   $\mathfrak S(N)$, $\mathrm{rad}(N)$ ni clases residuales: batería completa
   en §3, con residuos. La compensación del canal mixto **no es algebraica**
   a través de ningún objeto clásico de $N$.
2. **Apareció una ley estadística local genuina** (§4): el defecto depende de
   $N$, en parte sustancial (hasta $R^2\approx0.76$ intra-rango en $z=5$), a
   través del conjunto $\{p\mid N: p>z\}$ con pesos $\log p/(p-1)$. Es el
   primer rasgo de «forma» del defecto más allá de su tamaño — pero es forma
   del *término modulador*, con constantes de régimen, no la forma cerrada del
   defecto, y no suministra cancelación sumable sobre $p$ en el sentido que la
   demostración necesitaría.
3. El residuo $\varepsilon(N)$ — la mitad de la varianza intra-rango — no
   correlaciona con nada de la batería: es donde vive la parte genuinamente
   analítica (aditiva, de la interacción $n\leftrightarrow N-n$) del defecto.
4. Alcance: todo esto es el régimen finito del doc 218. El operador asintótico
   ($z\to\infty$, $D=\sqrt N/Y^2$, kernel suavizado $T_F$) sigue sin medirse;
   Goldbach sigue abierta; la gráfica no se mueve (38%).

## 6. Cobertura y reproducibilidad

- Reconstrucción validada: 5 cifras del doc 218 reproducidas (§1) + 2,000
  muestras de $T$ contra fuerza bruta, 0 fallos.
- Serie: **todos** los $N$ pares de $[30,2\cdot10^5]$ generados = chequeados
  (99,986 por $z$); análisis sobre $[2000,2\cdot10^5]$ (99,001 por $z$).
  Archivo: `219_defecto_serie.csv` (99,001 filas).
- $h(-4N)$: 951 $N$ de $[2000,40000]$ (paso 40), conteo exacto de formas
  reducidas de discriminante $-4N$.
- Scripts: `g219/build.py` (reconstrucción + serie), `g219/hunt.py`,
  `g219/hunt2.py` (batería y anatomía del dip); salidas `g219/hunt_report.txt`.
