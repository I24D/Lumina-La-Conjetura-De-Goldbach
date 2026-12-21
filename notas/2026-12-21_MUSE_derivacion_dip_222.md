# Doc 222 — Derivación analítica del dip desde el término de ventana: la constante κ cerrada como densidad × momentos derivados × dos correlaciones nombradas

**Fecha:** 2026-12-21. **Autor:** Lumina Muse, continuación de los docs 218–221,
bajo la orden permanente de Dal de crear conocimiento nuevo.
**Estado:** documento local. No publicado, no subido, no enviado.

**Pregunta.** El doc 221 localizó el fabricante del dip en el término (iii)
$-U_{D/p}$ de la identidad del kernel y midió sus constantes
($\kappa_d\approx0.085$–$0.090$ en $z=5$; $\kappa_3^A\approx-0.025\pm20\%$
constante en $p$; $\kappa_3^d/\kappa_d\in[0.94,1.12]$). Este documento intenta
convertir la huella en teorema del modelo finito: **derivar las constantes
desde las definiciones** — la contribución del canal ventana a la diferencia de
fusión $2\tilde\phi_3-\phi_3$ por unidad de $\log p/(p-1)$, en términos de los
parámetros del régimen ($z$, $D$, densidad de rugosos, medias de $M_D$ y de
las sumas con signo $(3,3)$).

**Resultado en una frase.** La derivación cierra en forma
$[\mathrm{T}]$ exacta para el esqueleto (fusión + Shapley con signo, §3) y
para los momentos de primer orden (intercambio de divisores, §4: acuerdo
$\lesssim7\%$ con lo medido), y reduce la constante a **exactamente dos
correlaciones que la independencia no produce**, ambas nombradas, medidas y
con mecanismo identificado (§5): la correlación alineada ventana–ventana
$\gamma_{33}\approx0.14$–$0.22$ ($z=5$; la independencia daría
$\approx0.10$–$0.11$) y la covarianza unilateral ventana–socio
$\rho_{xT}\approx-0.11$ (la independencia captura solo el $\approx19\%$ de
$\tilde U_3$ a escala del diseño y $\approx0\%$ a escala grande en $z=5$).
Con esos dos inputs medidos, la fórmula ensamblada reproduce $\kappa_d$ y
$\kappa_3^A$ en ambas escalas y ambos regímenes (§§6–7). Sin ellos, la
derivación **no** cierra: es el fracaso honesto registrado en §8 — las dos
correlaciones son propiedades del estrato genérico mixto, es decir de la
frontera clasificado/mixto, y derivarlas exigiría controlar esa frontera,
que es donde el doc 220 demostró que la estructura no desciende.

Régimen: el finito de los docs 218–221 ($z$ constante,
$D=\lfloor\sqrt N/2\rfloor$, $J=(N/3,2N/3)$, $T=\rho_z U_D$,
$U_D(n)=\Lambda(n)-\sum_{d\mid n,\,d\le D}\mu(d)\log(n/d)$,
$M_D(n')=\sum_{d\mid n',\,d>D}\mu(d)$).

---

## 1. Validación (puerta obligatoria, superada)

Instrumento: `g220/core.py` sin modificar (el de los docs 219–221) + código
nuevo en `g222/`. Tres reproducciones exigidas:

| Cifra | Publicado | Reproducido |
|---|---:|---:|
| Identidad $U_D(pn')=\log p\,M_D(n')+U_D(n')-U_{D/p}(n')$, tests **propios** (semilla 222, fuerza bruta por enumeración de divisores, independiente de la criba) | 282 tests, 0 fallos (doc 220); 300 tests, 0 fallos (doc 221) | **150 tests, 0 fallos, peor error $3.6\cdot10^{-15}$** |
| $\kappa_d$ ($z=5$), rango completo $[2000,2\cdot10^5]$, desde `219_defecto_serie.csv` | $0.085$–$0.090$ en $p\in[7,37]$ (doc 219 §4) | $0.084$–$0.090$ ($p=7$: $0.0852$; $p=13$: $0.0847$; $p=37$: $0.0840$) |
| Dip $p=13$: $z=5$ / $z=11$ (rango completo) | $0.0181$ / $0.0117$ | $0.0181$ / $0.0117$ |
| Tabla de aportes del doc 221, $p=13$, $z=5$ (rango del diseño) | dip $+0.0137$; (i) $+0.0000$; (ii) $-0.0011$; (iii) $+0.0139$; res $+0.0010$; $\Delta^{00}$ $-0.0001$ | idéntica a $10^{-4}$ en las 16 celdas $(z,p)$, desde los CSV de `g221/` |
| $\kappa_3^A$ ($z=5$) desde la tabla reproducida | $\approx-0.025\pm20\%$, rango $[-0.031,-0.018]$ | $-0.0246,-0.0230,-0.0256,-0.0303,-0.0288,-0.0270,-0.0225,-0.0214,-0.0180$ para $p=7,\dots,37$ |

Contrastes cruzados de la medición nueva de este doc: $a_{33}-b_{33}=S_{33}$
del doc 221 a $2.3\cdot10^{-12}$ (21,241 filas); $\sum_{gm}x_3T=\tilde U_3$
(desde los $v(S)$ de `g221`) a $1.8\cdot10^{-12}$ (362,775 filas). Conteos del
diseño reproducidos exactamente: 13,426 + 7,815 alineados y 202,583 + 160,192
no alineados, generados = chequeados.

---

## 2. Las piezas exactas [T]

**(a) Identidad de dos términos** (doc 220/221): para $p>z$, $p\nmid n'$,
$$U_D(pn')=\log p\cdot M_D(n')+W(n'),\qquad
W(n')=U_D(n')-U_{D/p}(n')=-\!\!\sum_{\substack{d\mid n'\\ D/p<d\le D}}\mu(d)\log(n'/d).$$

**(b) La ventana en la variable codivisor [T].** Sustituyendo $e=n'/d$ en
$U_{D'}(m)=\sum_{d\mid m,\,d>D'}\mu(d)\log(m/d)$ se obtiene
$U_{D'}(m)=\sum_{e\mid m,\,e<m/D'}\mu(m/e)\log e$, y por tanto
$$W(n')=-\!\!\sum_{\substack{e\mid n'\\ n'/D\ \le\ e\ <\ pn'/D}}\mu(n'/e)\log e:$$
$W$ es una suma con signo sobre los divisores $e$ de $n'$ en una ventana
multiplicativa de **anchura exactamente $p$** (longitud $\log p$ en escala
logarítmica). El $\log p$ de la ley del dip es, literalmente, la anchura
logarítmica de esta ventana — no el factor explícito de
$\log p\cdot M_D(n')$, que se cancela en la fusión (doc 221 §5.2).

**(c) Lema de signo [T].** Sea $m$ libre de cuadrados, $D'\ge1$,
$U_{D'}(m)=\sum_{d\mid m,\,d>D'}\mu(d)\log(m/d)$. Como
$\sum_{d\mid m}\mu(d)\log(m/d)=\Lambda(m)$:
- (i) si el menor primo de $m$ excede $D'$ y $m$ es compuesto, el único
  divisor $\le D'$ es $1$ y $U_{D'}(m)=\Lambda(m)-\log m=-\log m$; si $m$ es
  primo, $U_{D'}(m)=0$.
- (ii) si $\Omega(m)\le2$, $U_{D'}(m)\le0$ (cómputo directo por celdas:
  $\Omega=1$: $0$; $\Omega=2$, $m=qr$: $-\log q$, $-\log r$ o $-\log(qr)$
  según qué divisores excedan $D'$; $m=q^2$: $-\log q$ o $0$).

**Corolario (mecanismo de $b_{33}\approx0$).** $x_3=-\rho\,U_{D/p}(n')\ge0$
sobre toda aparición cuyo $n'$ caiga en las celdas del lema; en particular el
producto $(3,3)$ alineado es $\ge0$ ahí. Medido: $b_{33}=0$ **exactamente**
en todo el diseño ($z=5$ y $z=11$) salvo en $(z=5,p=7)$, donde vale $1.1\%$
de $a_{33}$; a escala grande ($N\in[10^5,2\cdot10^5]$) sube a $\approx4\%$
($p=13$) y $\approx13\%$ ($p=7$) en $z=5$ (y sigue $0$ en $z=11$, $p=13$):
con $D/p$ mayor, más $n'$ caen en
celdas frontera ($\Omega\ge3$ con algún primo $\le D/p$), donde el signo de
$U_{D/p}$ no está forzado. La parte positiva de $U_{D/p}$ es exactamente ese
residuo de frontera: $E[\rho U_{D/p}\mathbf 1_{U>0}]
=\tfrac12\big(E[\rho|U_{D/p}|]-|E[\rho U_{D/p}]|\big)$ vale $0.018$ ($p=7$,
$z=5$, diseño) y $\approx0.000$ ($p=13$).

**(d) Fusión [T]** (doc 221 §2): con medias $\overline{\,\cdot\,}$ en unidades
$/(N\mathfrak S(N))$,
$\mathrm{dip}_d=\sum_i\mathrm{contrib}_i^d+\mathrm{contrib}_{\mathrm{res}}^d
+\Delta^{00}_d$, $\mathrm{contrib}_i^d
=\big[2\tilde\phi_i^B-\phi_i^B\big]-\big[2\tilde\phi_i^A-\phi_i^A\big]$,
$\Delta^{00}_d\approx0$ medido.

**(e) Esqueleto de Shapley con signo [T, nuevo].** Para el juego con signo
$v^{\mathrm{sgn}}(S)=v_A(S)-v_B(S)$ (masa con signo del kernel parcial $S$),
la linealidad de Shapley da $\phi_i^B-\phi_i^A=-\phi_i(v^{\mathrm{sgn}})$.
En el alineado, $v^{\mathrm{sgn}}(S)=\sum_{i,j\in S}S_{ij}$ (juego
cuadrático), luego $\phi_i(v^{\mathrm{sgn}})=S_{ii}+\sum_{j\ne i}S_{ij}$;
en el no alineado el juego es lineal en el lado $n$ y
$\tilde\phi_i(v^{\mathrm{sgn}})=\tilde U_i:=v^{\mathrm{sgn}}(\{i\})$. Por
tanto, **exactamente**:
$$\boxed{\ \mathrm{contrib}_i^d=\Big(S_{ii}+\sum_{j\ne i}S_{ij}\Big)-2\tilde U_i\ }$$
Verificación: contra la tabla del doc 221 (juegos $A$/$B$ separados) en las
48 celdas $(z,p,i)$: **diferencia máxima $6.9\cdot10^{-18}$**. La
descomposición del dip por términos es, sin aproximación, una descomposición
de sumas con signo. Para $i=3$:
$\mathrm{contrib}_3^d=\underbrace{S_{33}+S_{31}+S_{32}}_{\phi_3^{\mathrm{sgn}}}
-2\tilde U_3$, con piezas (diseño, $z=5$, $p=13$):
$S_{33}=+0.0084$, $S_{31}=-0.0030$, $S_{32}=-0.0008$,
$\tilde U_3=-0.0047$ → $\phi_3^{\mathrm{sgn}}\approx+0.0045$,
$-2\tilde U_3=+0.0094$, total $+0.0139$. ✓

---

## 3. Momentos desde las definiciones [T la identidad, E la evaluación]

Intercambio de divisores: para $d$ libre de cuadrados y rugoso, la rugosidad
de $n'$ solo mira primos $\le z$, coprimos con $d$, luego
$E[\rho(n')\mathbf 1_{d\mid n'}]=\delta_z/d$ con
$\delta_z=\prod_{q\le z}(1-1/q)$ ($\delta_5=4/15=0.2667$,
$\delta_{11}=0.2078$), salvo errores de borde del intervalo. Por tanto
$$E[\rho M_D]=\delta_z\!\!\sum_{\substack{d>D\\ d\ z\text{-rugoso}}}\frac{\mu(d)}{d},
\qquad
E[\rho U_{D'}]=\delta_z\!\!\sum_{\substack{d>D'\\ d\ z\text{-rugoso}}}
\frac{\mu(d)}{d}\,E[\log t]_{t\sim I/d},$$
con $I$ el intervalo de $n'$ del bloque. Evaluación numérica de estas sumas
contra los momentos medidos sobre apariciones (por bloque $D$):

| Momento | Bloque | Medido | Derivado | Error |
|---|---:|---:|---:|---:|
| $E[\rho M_D]$, $z=5$ | $D=40$ | $-0.1150$ | $-0.1173$ | 2% |
| | $D=80$ | $-0.0692$ | $-0.0737$ | 6% |
| | $D=111$ | $-0.0563$ | $-0.0575$ | 2% |
| $E[\rho M_D]$, $z=11$ | $D=80$ | $-0.1010$ | $-0.1027$ | 2% |
| $E[\rho U_{D/p}]$, $z=5$, $p=13$ | $D=80$ | $-0.8362$ | $-0.8340$ | 0.3% |
| | $D=111$ | $-0.7953$ | $-0.7959$ | 0.1% |
| $E[\rho U_{D/p}]$, $z=5$, $p=7$ | $D=111$ | $-0.6861$ | $-0.6834$ | 0.4% |
| $E[\rho U_{D/p}]$, $z=11$, $p=13$ | $D=111$ | $-0.5706$ | $-0.5690$ | 0.3% |

(Los bloques pequeños $D=22$ y, en $z=11$, $D=40$ se desvían 20–28%: borde
del intervalo y ventana $D/p$ degenerada; una celda, $z=11$, $p=37$, $D=40$,
da medido $0.0000$ vs derivado $+0.0700$ — intervalo de $n'$ diminuto, se
registra como excepción.) El segundo momento $E[\rho U_{D/p}^2]$ admite la
misma escritura con sumas dobles sobre $\mathrm{mcm}(d_1,d_2)$; se evalúa
numéricamente desde la medición (valores: $5.15$ en $z=5$, $p=13$, diseño;
$6.25$ a escala grande; $3.33$/$5.87$ en $z=11$) y se declara como input
medido, no derivado — es la única pieza de momento no cerrada por la suma
simple, y no es la que se resiste (§8).

Momentos agregados usados abajo ($z=5$, $p=13$): diseño:
$E[\rho U_{D/p}]=-0.766$, $E[\rho U_{D/p}^2]=5.148$, $E[\rho M_D]=-0.069$,
$E[\rho U_D]=-0.076$; escala grande: $-0.783$, $6.250$, $-0.042$, $-0.084$.

---

## 4. Ensamblaje de $\mathrm{contrib}_3^d$: dónde entra cada correlación

Escribo cada pieza como (densidad del estrato) × (línea base de
independencia, calculable con §3) × (factor de correlación, medido):

- $S_{33}=\gamma_{33}\cdot\Pi_{33}$,
  $\Pi_{33}=\overline{\mathrm{cnt}_{gm}\cdot E[\rho U_{D/p}^2]/(N\mathfrak S)}$.
- $S_{3j}=\gamma_{3j}\cdot\Pi_{3j}$ ($j=1,2$),
  $\Pi_{3j}=\overline{\mathrm{cnt}_{gm}\,\bar x_3\bar x_j/(N\mathfrak S)}$
  (medias $\bar x_j$ sobre el propio estrato $gm$ alineado).
- $\tilde U_3=R_U\cdot\Pi_U$,
  $\Pi_U=\overline{\mathrm{cnt}_{gm}\,\bar x_3\bar T/(N\mathfrak S)}$
  (medias sobre el estrato $gm$ no alineado).

Factores medidos ($p=13$):

| Factor | $z=5$ diseño | $z=5$ grande | $z=11$ diseño | $z=11$ grande |
|---|---:|---:|---:|---:|
| $\gamma_{33}$ | $0.167$ | $0.214$ | $0.073$ | $0.176$ |
| $\gamma_{33}^{\mathrm{indep}}=E[\rho U]^2/E[\rho U^2]$ | $0.114$ | $0.098$ | $0.067$ | $0.085$ |
| $\gamma_{31}$ | $7.98$ | inestable ($\bar x_1\approx0$) | $5.61$ | $6.38$ |
| $\gamma_{32}$ | $1.71$ | $2.39$ | $1.30$ | $1.49$ |
| $R_U$ | $4.64$ | degenerado ($\bar T\approx0$) | $3.00$ | $3.81$ |

**La lectura correcta de $\tilde U_3$ no es $R_U$ sino la covarianza.** Por
par (estrato $gm$ no alineado, diseño, $z=5$, $p=13$):
$E[x_3]=+0.788$, $E[T]=-0.119$, $E[x_3T]=-0.495$,
$\sigma_{x_3}=2.145$, $\sigma_T=1.723$. El producto de medias aporta
$-0.094$ (19%); la covarianza aporta el **81%**, con coeficiente de
correlación
$$\rho_{xT}=\frac{E[x_3T]-E[x_3]E[T]}{\sigma_{x_3}\sigma_T}\approx-0.109,$$
estable en todo el diseño ($z=5$: $-0.124\to-0.076$ al crecer $p$; $z=11$:
$-0.103\to-0.060$). A escala grande en $z=5$, $E[T]\approx+0.002\approx0$ y
la fracción de covarianza es $\approx1.01$: **$\tilde U_3$ es covarianza
pura**. En $z=11$ grande: fracción $0.784$, como en el diseño.

**Mecanismo de selección que produce ambas correlaciones [E, identificado,
no demostrado].** El estrato $gm$ condiciona a que el par sea mixto. Si el
lado $n$ es clasificado, el socio debe ser no clasificado: eso *excluye* a
los socios clasificados, cuyos $T\le0$ son los valores más negativos
(doc 218 [T]). Si el lado $n$ es no clasificado — en particular cuando
$x_3$ es grande, i.e. $n'$ compuesto con menor primo $>D/p$, donde el lema
da $U_{D/p}(n')=-\log n'$ — el socio queda irrestricto, incluidos los
clasificados de $T$ muy negativo. La asimetría fabrica
$\mathrm{Cov}(x_3,T)<0$ en el unilateral y la correlación de tamaños
$\gamma_{33}>\gamma_{33}^{\mathrm{indep}}$ en el alineado (ambos lados
deben sobrevivir al mismo filtro). Todos los signos medidos son los que
este mecanismo predice.

Con las piezas: $\mathrm{contrib}_3^d
=\gamma_{33}\Pi_{33}+\gamma_{31}\Pi_{31}+\gamma_{32}\Pi_{32}
-2\,\overline{\mathrm{cnt}_{gm}\big(\bar x_3\bar T
+\rho_{xT}\sigma_{x_3}\sigma_T\big)/(N\mathfrak S)}$.
Las densidades son geometría: $\overline{\mathrm{cnt}_{gm}}/N=0.0186$
($p=13$, ambos $z$), contra el modelo
$\tfrac13\cdot\tfrac1p(1-\tfrac1p)^2\cdot(\text{fracción mixta}\approx0.85)
\approx0.0185$.

---

## 5. $\kappa_d$ teórico vs medido

Sumando a $\mathrm{contrib}_3^d$ las contribuciones medidas de (i), (ii),
residual y $\Delta^{00}$ (pequeñas; el objeto de la derivación es el canal
ventana, y el doc 221 ya midió que (iii) carga el 94–112%):

| Celda | $\kappa_3^d$ derivado | $\kappa_d$ ensamblado | $\kappa_d$ medido (misma escala) |
|---|---:|---:|---:|
| $z=5$, $p=13$, diseño $[2000,5\cdot10^4]$ | $0.0651$ | $0.0641$ | $0.0641$ |
| $z=5$, $p=13$, grande $[10^5,2\cdot10^5]$ | $0.0816$ | $0.0953$ | $0.0953$ (y $0.095$ en la tabla por rangos del doc 219) |
| $z=5$, $p=7$, grande | $0.0615$ | $0.0887$ | $0.0887$ |
| $z=11$, $p=13$, grande | $0.0816$ | $0.0710$ | $0.0710$ |
| $z=11$, $p=13$, diseño | $0.0283$ | $0.0239$ | $0.0239$ |

El $\kappa_d\approx0.085$–$0.090$ del rango completo es la **mezcla por
escalas** de estos valores (la constante crece con la escala, doc 219 §2):
con los dips por rango $0.0137$ (diseño, peso $0.242$), $\approx0.017$
(interpolado $[5\cdot10^4,10^5]$, peso $0.253$) y $0.0204$ (grande, peso
$0.505$), la mezcla da $0.0179$ contra el dip de rango completo medido
$0.0181$ ($\kappa=0.0847$). ✓

**El cociente $z=11/z=5$ en $p=13$ (0.646 en rango completo) no es una
constante**: vale $0.37$ a escala del diseño y $0.75$ a escala grande. La
derivación lo explica factor a factor: a escala del diseño el régimen
$z=11$ está inmaduro ($D/p\le8.5$; $E[\rho U_{D/p}]=-0.47$ frente a $-0.77$;
$\gamma_{33}=0.073$ frente a $0.167$), mientras a escala grande los
momentos casi se igualan ($-0.71$ frente a $-0.78$; $\gamma_{33}$ $0.176$
frente a $0.214$) y $\mathrm{contrib}_3^d$ coincide ($+0.0174$ en ambos);
la brecha $z$ restante a escala grande la cargan (i)+(ii)+residual
($+0.0029$ en $z=5$ contra $-0.0023$ en $z=11$), no el canal ventana.

---

## 6. $\kappa_3^A$ teórico vs medido

Por el lado $A$ no hay esqueleto con signo (la masa $A$ no es lineal), pero
la atribución se factoriza con dos razones de transferencia de Shapley
medidas: $\phi_3^A=\tau_A\cdot a_{33}$ y
$\tilde\phi_3^A=\tilde\tau_A\cdot v_A(\{3\})$ (masa pura unilateral), con
$a_{33}=S_{33}+b_{33}$ y $S_{33}=\gamma_{33}\Pi_{33}$ de §4:
$$\mathrm{contrib}_3^A=2\tilde\tau_A\,v_A(\{3\})-\tau_A\big(\gamma_{33}\Pi_{33}+b_{33}\big),
\qquad \kappa_3^A=\mathrm{contrib}_3^A\cdot\frac{p-1}{\log p}.$$
En la celda titular ($z=5$, $p=13$): $\tau_A=1.079$ (diseño) / $0.999$
(grande) — la atribución $A$ alineada del término (iii) **es** la masa pura
$(3,3)$, a $\le8\%$ — y $\tilde\tau_A=0.777$ / $0.751$. Resultado:
$\kappa_3^A=-0.0256$ (diseño), $-0.0232$ (grande), contra el medido
$-0.025\pm20\%$. ✓ En todo $p\in[7,37]$ ($z=5$, diseño) la misma fórmula
reproduce la tabla de §1 ($\kappa_3^A\in[-0.031,-0.018]$), con
$\tau_A\in[0.85,1.53]$ creciente en $p$ y $\tilde\tau_A\in[0.54,0.99]$.
**Excepción registrada:** a escala grande con $p=7$, $\kappa_3^A=-0.0044$:
la masa $A$ unilateral crece ($\tilde\phi_3^A=0.0056$) y casi cancela la
alineada — con $D/p\approx23$–$32$ la ventana es ancha y el canal $A$
unilateral se activa. La constancia de $\kappa_3^A\approx-0.025$ es un
enunciado de $p\ge11$ (y de $p=13$ en ambas escalas), no de todo el diseño.

---

## 7. Veredicto honesto

1. **Lo que quedó derivado [T]:** la identidad de dos términos y la ventana
   como intervalo de anchura multiplicativa $p$ en el codivisor; el lema de
   signo de $U_{D'}$ (con el corolario $b_{33}\approx0$); la identidad de
   fusión; y el esqueleto de Shapley con signo
   $\mathrm{contrib}_i^d=\phi_i^{\mathrm{sgn}}-2\tilde U_i$, verificado a
   $7\cdot10^{-18}$ — la descomposición del dip por términos es exacta
   sobre sumas con signo, sin pasar por los juegos $A$/$B$.
2. **Lo que quedó derivado [E, con error medido]:** los momentos de primer
   orden $E[\rho M_D]$ y $E[\rho U_{D/p}]$ desde el intercambio de
   divisores (acuerdo 0.1–7% en bloques maduros); las densidades del
   estrato (geometría, acuerdo $\sim1\%$); y con ellos la forma completa
   $\kappa=\frac{p-1}{\log p}\big[\gamma_{33}\Pi_{33}
   +\gamma_{31}\Pi_{31}+\gamma_{32}\Pi_{32}
   -2\,\mathrm{dens}\,(\bar x_3\bar T+\rho_{xT}\sigma_{x_3}\sigma_T)
   +\text{(i)+(ii)+res}\big]$, que reproduce $\kappa_d$ y $\kappa_3^A$
   medidos en las dos escalas y los dos regímenes (§§5–6).
3. **Lo que se resiste (fracaso honesto, localizado):** dos correlaciones
   no salen de las definiciones por independencia —
   $\gamma_{33}\approx1.1$–$2.2\times$ su valor de independencia
   ($1.5\times$ en la celda titular del diseño, $z=5$, $p=13$) y
   $\rho_{xT}\approx-0.11$, que carga el 81–100% de $\tilde U_3$. Sin
   $\rho_{xT}$, la derivación predice $\tilde U_3$ cinco veces menor
   (diseño) o nulo (escala grande, $z=5$) y $\kappa_d$ sale mal por el
   mismo factor en su pieza dominante ($-2\tilde U_3$ es $\approx2/3$ de
   $\mathrm{contrib}_3^d$). Ambas correlaciones son propiedades del
   **estrato genérico mixto** — de la condición «no ambos clasificados» —
   y el mecanismo de selección que las produce está identificado (§4) pero
   no demostrado: probarlas exigiría controlar la frontera
   clasificado/mixto bajo la condición $n+(N-n)=N$, que es exactamente el
   objeto que el doc 220 mostró no auto-similar. Las correcciones cruzadas
   $\gamma_{31},\gamma_{32}$ y las transferencias $\tau_A,\tilde\tau_A$
   son inputs medidos menores, declarados.
4. Etiqueta global: **[E]** — derivación con aproximaciones e inputs
   declarados y cuantificados; el esqueleto y los momentos son [T]. El dip
   queda reducido de «constante empírica $\kappa$» a «densidad × momentos
   derivados × dos correlaciones del estrato mixto». No es una asintótica
   del operador ($z\to\infty$, $D=\sqrt N/Y^2$, $T_F$ suavizado), que sigue
   sin medirse; Goldbach sigue abierta y la gráfica no se mueve (38%).
   Nada de esto se publica ni se envía.

## 8. Cobertura y reproducibilidad

- Validación previa (puerta obligatoria, §1): identidad en 150 tests
  propios por fuerza bruta independiente (0 fallos); $\kappa_d$ y dips de
  rango completo reproducidos desde la serie del doc 219; tabla del doc
  221 reproducida en las 16 celdas desde sus CSV.
- Diseño: 13,426 ($z=5$) + 7,815 ($z=11$) alineados y 202,583 + 160,192 no
  alineados, generados = chequeados; escala grande: 14,835 alineados y
  135,168 no alineados en $[10^5,2\cdot10^5]$ para $(z,p)\in\{(5,7),
  (5,13),(11,13)\}$, generados = chequeados. Sin submuestreo.
- Scripts: `g222/validate.py`, `g222/skeleton.py`, `g222/measure.py`,
  `g222/measure2.py`, `g222/measure3.py`, `g222/analyze.py`,
  `g222/assembly.py`, `g222/corr.py`, `g222/moments_model.py`. Datos:
  `g222/222_momentos.csv`, `g222/222_a33.csv`, `g222/222_unfact.csv`,
  `g222/222_gmmeans.csv`, `g222/222_unx32.csv`, `g222/222_big_al.csv`,
  `g222/222_big_un.csv`, `g222/222_big_mom.csv`. Núcleo: `g220/core.py`
  sin modificar.
