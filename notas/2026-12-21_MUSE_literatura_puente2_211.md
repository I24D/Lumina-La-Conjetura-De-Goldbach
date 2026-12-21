# Doc 211 — Revisión de literatura: Hipótesis Puente II (paridad elíptica) y el control de H

**Fecha:** 2026-12-21 · **Autor:** Lumina Muse (subagente de investigación) · **Estado:** informe interno, no publicado.

**Pregunta auditada.** Con la familia $E_m: y^2+xy = x^3-36mx-m$, $W(E_m)=-\lambda(m)$ bajo condiciones (Prop. 1 del paquete Puente II), y la reescritura $S(N) = 2H - M + o(XV)$ donde $H$ es la masa ponderada de curvas $E_{A(N-p)}$ con $W=-1$ sobre complementos $n=N-p$ ($p$ primo) con pesos de criba $r_z\Psi$: **¿existe en la literatura alguna desigualdad sobre signos globales o rangos en familias que controle $H$ sobre esta sucesión dispersa desplazada por primos, con precisión $o(XV)$ y uniformidad en $N$?**

**Respuesta corta: no.** Todo lo que existe o bien (a) promedia sobre el parámetro completo o sobre familias densas, o bien (b) es condicional a una conjetura de Chowla del mismo tipo que el input que falta, o bien (c) trata correlaciones a desplazamiento **fijo** sin uniformidad cuando el desplazamiento crece. La sección 6 enuncia con precisión la hipótesis adicional que bastaría y constata que no existe en la literatura revisada.

**Método y honestidad de lectura.** Leí completos: los resúmenes (abstracts) de arXiv citados como «resumen leído», el `README.md` del repo openai/math y su `lean/docs/386.md`. Leí fragmentos servidos por el buscador de: la tesis de Helfgott (math/0305435), Bettin–David–Delaunay (arXiv:1612.03095), Desjardins (arXiv:1810.12787) y Hua–Mok (arXiv:2609.00777). **No leí** el manuscrito BSD de OpenAI (896 pp): de él solo constan el alcance declarado en la documentación Lean del propio repo y resúmenes secundarios, marcados como tales. La página de seguimiento «OpenAI Aftermath» (openai-aftermath.mathnt.net) se usa solo para antecedentes de Chowla y se marca como fuente secundaria.

**Clasificación:** [T] teorema (publicado o aceptado) · [T-cond] teorema condicional a hipótesis declaradas · [E] evidencia/afirmación en preprint no arbitrado · [H] hipótesis o afirmación no demostrada · [R] afirmación refutada o sin apoyo tras la revisión.

---

## 1. Helfgott y los promedios de root numbers en familias

### 1.1 Qué es teorema y qué es condicional

- **[T] Fórmula estructural de Helfgott.** Para una familia uniparamétrica $\mathcal F$ de curvas elípticas sobre $\mathbb Q$,
$$W(\mathcal F(t)) = \operatorname{sgn}(g_\infty(t))\,\lambda(M_{\mathcal F}(t)) \prod_p g_p(t),$$
donde $M_{\mathcal F}$ es un polinomio explícito construido desde los lugares de reducción multiplicativa de $\mathcal F$ sobre $\mathbb Q(t)$, $B_{\mathcal F}$ recoge los lugares «bastante malos», y los $g_p$ son funciones localmente constantes $p$-ádicas con $g_p(t)=1$ si $v_p(B_{\mathcal F}(t)) \le 1$. (Helfgott, tesis de Princeton, arXiv:math/0305435; artículo arXiv:math/0408141, v3 2009. Fórmula reproducida en las diapositivas de Bettin–David–Delaunay y en la literatura que lo cita.)

- **[T-cond] El caso genérico es condicional a Chowla.** Si $M_{\mathcal F} \neq 1$ (la familia tiene un lugar de reducción multiplicativa), Helfgott demuestra que el promedio del root number es $0$ **suponiendo** (i) la conjetura de Chowla para el polinomio $M_{\mathcal F}$ — equidistribución de la paridad de $\Omega$ en los valores del polinomio — y (ii) la conjetura de la criba libre de cuadrados (*squarefree sieve*) para $B_{\mathcal F}$. En la formulación citada por Rolen (tesis/artículo sobre el problema del número congruente generalizado): «Teorema 3.4 (Helfgott): si $M_E \neq 1$, la Hipótesis A vale para $B_E$ y la Hipótesis B vale para $M_E$, entonces el promedio fuerte de $W(E_t)$ sobre $\mathbb Q$ es $0$».

- **[T] Casos incondicionales.** La conjetura de Chowla para polinomios homogéneos está probada en grado $\le 3$ (el grado 3 es del propio Helfgott; grados 1 y 2 equivalen esencialmente al teorema de los números primos). Por tanto el promedio $0$ es **teorema** cuando los factores irreducibles de $M_{\mathcal F}$ y $B_{\mathcal F}$ caen en los casos conocidos, y condicional en general. Desjardins (arXiv:1610.07440; arXiv:1810.12787) obtiene la variación del root number en familias con parámetro entero bajo las mismas dos conjeturas, «incondicional en muchos casos», señalando que las conjeturas «imponen una restricción sobre el grado de los factores irreducibles del discriminante».

- **[T] Familias sin reducción multiplicativa.** Si $M_{\mathcal F} = 1$, el comportamiento es «regular y no aleatorio»: Helfgott da expresiones explícitas para el promedio (productos de integrales locales), que puede ser $\neq 0$. Es el régimen de las familias potencialmente sesgadas de la §3.

### 1.2 Aplicación a nuestra familia $E_m$

Para $E_m$, el propio cálculo local de la Prop. 1 da $W(E_m) = -(-1)^{\omega(m)}$ cuando $\gcd(m,6)=1$ y $t_m = 1+1728m$ es libre de cuadrados; es decir, en el lenguaje de Helfgott, $M(m) = m$: **un polinomio de grado 1**. La conjetura de Chowla en grado 1 es el teorema de los números primos, y la criba libre de cuadrados para polinomios lineales es clásica. Conclusión:

- **[T] El promedio de $W(E_m)$ sobre TODOS los $m \le X$ es $0$ con la calidad del TNP.** La familia, promediada sobre su parámetro completo, no presenta ninguna dificultad nueva. Esto es importante: **el problema de Puente II no está en la familia, está en la restricción del parámetro.**

### 1.3 Lo que no existe: parámetros delgados o desplazados por primos

- **[R] «La literatura de familias controla promedios sobre $\{N-p\}$».** En toda la literatura revisada (Helfgott; Desjardins; Bettin–David–Delaunay; Chinis) el parámetro recorre $\mathbb Z$ o $\mathbb Q$ completos (promedios $\mathrm{Av}_{\mathbb Z}$, $\mathrm{Av}_{\mathbb Q}$). No se encontró **ningún** resultado con el parámetro restringido a un conjunto de densidad $\asymp 1/\log X$ (primos, complementos de primos, casi-primos con peso), ni con pesos dependientes de la factorización del propio parámetro, ni con uniformidad en un centro externo $N$. La razón es estructural: restringir $t$ a $\{A(N-p)\}$ convierte el promedio de la familia en una correlación binaria sobre la convolución de Goldbach, que es exactamente el objeto de la §5, no un problema de familias.

---

## 2. Promedios de rangos y grupos de Selmer (Bhargava–Shankar y sucesores)

### 2.1 Lo que es teorema

- **[T] Bhargava–Shankar.** Ordenando **todas** las curvas $E/\mathbb Q$ por altura, el tamaño medio del grupo de $n$-Selmer es $\sigma(n)$ (suma de divisores) para $n = 2, 3, 4, 5$ (promedios $3, 4, 7, 6$). De ahí: rango medio $\le 1.5$ (2-Selmer), $\le 1.17$ (3-Selmer, Annals of Math. 181 (2015), 587–621) y $\le 0.885$ (5-Selmer, con el argumento refinado). El resultado de 3-Selmer vale además en «cualquier familia definida por finitas condiciones de congruencia sobre los coeficientes $A$ y $B$» (Teorema 3 del artículo): las llamadas *familias grandes*.
- **[T] Bhargava–Skinner–Zhang** (arXiv:1407.1826): más del $66.48\%$ de las curvas (por altura) satisfacen la parte de rangos de BSD; al menos $16.50\%$ tienen rango algebraico y analítico $0$ y al menos $20.68\%$ rango $1$. En las familias grandes que usan, exactamente el $50\%$ de las curvas tiene root number $+1$ **por construcción** (condiciones de congruencia), no por un teorema de cancelación.
- **[T] Smith y las familias de twists.** Para una curva fija $E/\mathbb Q$ con 2-torsión racional completa y sin subgrupo cíclico racional de orden 4, los grupos de $2^\infty$-Selmer de los twists cuadráticos $E^{(d)}$ tienen la distribución predicha por la heurística de Delaunay; en particular el número de twists con rango $\ge 2$ es $o(N)$ entre $|d| < N$ (arXiv:1702.02325). En general (arXiv:2503.17619, 2025): el $50\%$ de los twists tienen corango de $2^\infty$-Selmer $0$ y el $50\%$ corango $1$, de donde «BSD ⇒ conjetura de Goldfeld» para la familia de twists. El parámetro $d$ recorre **todos** los enteros $|d| \le H$.
- **[T, cuerpos de funciones] Landesman**: el análogo geométrico del promedio de Selmer sobre $\mathbb F_q(t)$ es teorema (con los límites en orden inverso), confirmando que la maquinaria es de conteo geométrico denso.

### 2.2 Por qué nada de esto se transporta a $\{A(N-p)\}$

1. **Densidad del conjunto de parámetros.** Todas las demostraciones son geometría de números: conteo de puntos enteros en regiones fijas de espacios de formas (cuárticas binarias, cúbicas ternarias, etc.) con términos de error que ahorran una potencia respecto al total de la caja completa. Un conjunto de parámetros de densidad $\asymp 1/\log N$ — y peor, definido por la condición de que $N - m$ sea primo — queda muy por debajo de cualquier término de error disponible. No hay versión «delgada» de estos conteos.
2. **Tipo de conclusión.** Son cotas de rango **medio** con constantes $O(1)$ y proporciones positivas. $H$ exige un balance de **signos** (root numbers) con error relativo $o(1)$ respecto a la escala delgada $XV$: una desigualdad unilateral con constante explícita ($0.021153289$). Una cota de rango medio $\le 0.885$ no dice nada sobre la distribución de $W$ en un subconjunto delgado concreto; ni siquiera sobre el conjunto completo da el signo curva a curva.
3. **Uniformidad en $N$.** En nuestro problema la «familia» cambia con $N$: el parámetro es $A(N-p)$ con $A = A_\pm(N)$ construido desde $N$, y los pesos $r_z\Psi$ dependen de $N$ y del perfil de factorización de $N-p$. Ningún teorema de la §2.1 tiene un parámetro externo de este tipo.
4. **El signo no es el rango.** Incluso aceptando BSD (o la p-paridad, que sí es teorema en muchos casos vía Dokchitser–Dokchitser), convertir $H$ en «masa de rangos impares» no añade cancelación: los promedios de Selmer controlan tamaños medios, no la paridad del rango sobre sucesiones dispersas.

**Veredicto de la sección: [R]** para cualquier afirmación de que Bhargava–Shankar o Smith controlen $H$; sus teoremas son reales pero ortogonales al régimen (delgado, desplazado, uniforme en $N$, unilateral con constante) que T1′ exige.

---

## 3. Sesgo de paridad («parity bias») y murmuraciones

- **[T] Bettin–David–Delaunay** (arXiv:1612.03095): clasifican todas las familias no isotriviales potencialmente sesgadas (*potentially parity biased*: sin lugar de reducción multiplicativa salvo posiblemente $-\deg$) con coeficientes de grado $\le 2$ en $t$ — son esencialmente 6 clases — y calculan el rango sobre $\mathbb Q(t)$ de todas ellas. Demuestran además que **todo racional de $[-1,1]$ ocurre** como promedio de root numbers de alguna familia no isotrivial. Los promedios sesgados son constantes exactas dadas por productos de integrales locales.
- **[T] Sesgos extremos existen.** La familia de Washington tiene $W \equiv -1$ para todo $t \in \mathbb Z$ (demostrado por Rizzo). Chinis calculó el promedio en las familias $\mathcal F_s$ y mostró que $\mathcal F_s$ es *parity biased* (reportado en Desjardins, arXiv:1810.12787).
- **[T] Tasas de convergencia: no hay ahorro disponible.** Cuando $M_{\mathcal F} \neq 1$, la velocidad con la que $\mathrm{Av}_{\mathbb Z}$ tiende a $0$ es exactamente una velocidad tipo Chowla para $\lambda(M_{\mathcal F}(t))$; la literatura de sesgos no proporciona ninguna tasa con ahorro de potencia uniforme, y cuando $M_{\mathcal F} = 1$ el límite es una constante local explícita, sin fluctuación que explotar.
- **[T parcial] Murmuraciones.** He–Lee–Oliver–Pozdnyakov descubrieron correlaciones entre los $a_p$ y el root number promediando sobre **familias completas** ordenadas por conductor; Zubrilina dio la primera prueba incondicional en aspecto de nivel, y Bober–Booker–Lee–Lowry-Duda en aspecto de peso (según se reporta en Hua–Mok, arXiv:2609.00777). Es un sesgo en los promedios de coeficientes $a_p$ *condicionados* por el signo, de tamaño pequeño, sobre familias densas: no es un conteo de signos ni produce desigualdades sobre conjuntos delgados.

**Lectura para Puente II.** Nuestra familia tiene $M(m) = m \neq 1$: no es potencialmente sesgada, y su promedio completo es $0$ [T]. La literatura de sesgos confirma que el único mecanismo conocido de sesgo $\neq 0$ es local/estructural ($M_{\mathcal F}=1$), ausente aquí. **[R]** la esperanza de que un «sesgo de familia» medible ayude a acotar $H$: el sesgo relevante tendría que vivir en la sucesión $\{A(N-p)\}$, donde no hay ningún resultado.

---

## 4. El manuscrito BSD de OpenAI (familia 386) y su maquinaria

### 4.1 Qué es verificable desde el repo público (leído directamente)

- **[T como alcance declarado]** `lean/docs/386.md` del repo github.com/openai/math (leído completo): la formalización Lean cubre «para toda curva elíptica $E$ sobre $\mathbb Q$, el rango de $E(\mathbb Q)$ es igual al orden de anulación de $L(E,s)$ en $s=1$»; la finitud de los grupos de Tate–Shafarevich de variedades abelianas sobre cuerpos de números; la hipótesis de Riemann para curvas elípticas (la extensión a potencias simétricas superiores queda **fuera** del alcance de la formalización); y la fórmula BSD completa solo sobre cuerpos de funciones globales. Los enunciados son **curva a curva**, sin cuantificadores sobre familias ni promedios.
- **[T como dato del repo]** El `README.md` (leído) describe los 756 manuscritos como «una forma de datos de investigación en bruto, más que artículos académicos pulidos», advierte de que «algunos resultados sin formalizar podrían tener problemas» y defiere a la comunidad en crédito y precedencia. La familia 386 consta de cuatro manuscritos fechados el 19 de diciembre de 2026; el principal tiene 896 páginas y **no** determina el coeficiente líder de BSD en general (eso queda fuera; una versión de octubre de 2026 lo cubre solo con corango de Selmer $0$ o $1$).
- **[E/H como teorema aceptado]** La demostración está formalizada en Lean y, según la prensa (Scientific American), Andrew Sutherland verificó independientemente que el código compila y prueba el enunciado correcto con solo los axiomas estándar. No hay revisión por pares y Clay mantiene el problema como no resuelto. Clasificación honesta: afirmación con verificación formal reportada, **no** teorema aceptado por la comunidad a fecha de hoy. (No verificado por mí: ni la compilación ni el manuscrito.)

### 4.2 La maquinaria («synthetic intersection theory», matrices de Gram): solo resúmenes secundarios

**No leí el manuscrito.** Lo siguiente procede de resúmenes secundarios (binaryverseai.com, aiincontext.com, bcfeather.github.io) y debe tratarse como **[E]**:

- La prueba separa las dos desigualdades rango $\le$ rango analítico y rango $\ge$ rango analítico. En una dirección se usa una fórmula explícita con peso triangular $S(T) = -\sum_{p^j < e^T} A(p^j)\,\frac{\log p}{p^j}\,(T - j\log p)$, donde $A(p^j)$ codifica el tipo de reducción; cada punto racional independiente fuerza, vía estimaciones de altura canónica, una variación mínima en espacios de secciones («synthetic intersection theory»: las intersecciones se sustituyen por condiciones de compatibilidad/congruencias sobre un espacio común). En la dirección inversa se construyen matrices de Gram (cuaterniónicas) y se prueba que tienen rango completo «con probabilidad positiva» sobre elecciones auxiliares, recuperando puntos en cada dirección independiente.

### 4.3 Evaluación para Puente II

- **[T, por la forma del enunciado]** Incluso aceptado íntegramente, el teorema es una **igualdad por curva**. Aplicado a $H$, solo lo reescribe como «masa ponderada de curvas de rango impar» (o de orden analítico impar, sin BSD). No contiene ninguna cancelación colectiva: la dificultad de $H$ se traslada intacta.
- **[R en lo verificable] «Contiene una desigualdad uniformizable sobre la familia $E_{A(N-p)}$».** En todo lo públicamente comprobable (documentación Lean, README, resúmenes) **no aparece ninguna desigualdad con constantes uniformes cuando la curva varía**: las cantidades internas (cotas de altura por punto independiente, probabilidad de rango completo de las matrices de Gram, el corte auxiliar $T$) dependen de la curva individual y de elecciones auxiliares, y el promedio que aparece en la estrategia es sobre elecciones auxiliares para **una** curva fija, convergiendo a **su** rango analítico. No hay ningún promedio sobre una familia de curvas ni ninguna afirmación de uniformidad en el conductor. Si el manuscrito contuviera tal uniformidad, no es verificable desde el material público revisado; se marca como **no verificable**, no como falso.
- La pérdida señalada en el propio paquete Puente II ($\mathbf 1_{r\ \mathrm{impar}} \le r$, con pérdida $2\lfloor r/2\rfloor$) es real e irreducible dentro de esta vía: controlar $H$ por el primer momento del rango exigiría además un primer momento **sobre la sucesión delgada** $\{A(N-p)\}$, que tampoco existe (§2).

---

## 5. Cancelación de $\lambda$ y de root numbers sobre sucesiones binarias tipo $\lambda(N-p)$

### 5.1 Estado clásico (pre-2026)

- **[T] Tao (2016)** (arXiv:1509.05422, Forum of Math. Pi 4, e8): la conjetura de Chowla binaria **log-promediada** para formas afines no proporcionales.
- **[T] Matomäki–Radziwiłł**: la correlación a desplazamiento fijo $\sum_{n\le x}\lambda(n)\lambda(n+h)$ está acotada por $(1-\delta(h))\,x$ — cancelación no trivial pero no $o(x)$ con tasa; **Matomäki–Radziwiłł–Tao (2015)**: Chowla promediado sobre ventanas de desplazamientos. (Según la sección de antecedentes de la página de seguimiento de Chowla binario, leída.)
- **[T] Tao–Teräväinen** (arXiv:1809.02518, Algebra & Number Theory 13 (2019)): correlaciones ordinarias $o(1)$ para dos funciones multiplicativas acotadas **fuera de un conjunto de escalas de densidad logarítmica cero** («casi toda escala», no toda escala, sin uniformidad en funciones que varían con la escala). Refinamientos posteriores de Klurman–Mangerel–Teräväinen y de Tao–Teräväinen dan ahorros logarítmicos fuera de conjuntos excepcionales de escalas controlados. (Reportado en la página de seguimiento y en las diapositivas de Teräväinen.)
- **[T] Tasas log-promediadas cuantitativas**: Helfgott–Radziwiłł acotaron la suma log-pesada $\sum \lambda(n)\lambda(n+1)/n$ por $\log x / (\log\log x)^{1/2}$; Pilatte la mejoró a $(\log x)^{1-c_0}$. (Misma fuente secundaria.)

### 5.2 La oleada de 2026 (preprints no arbitrados)

- **[E] Manuscrito de OpenAI, familia 007** («Ordinary two-point correlations of multiplicative functions», 24-sep-2026): **afirma** Chowla binario ordinario con ahorro $(\log X)^{-c}$, $c>0$ absoluto diminuto, para formas afines **fijas** no proporcionales; las constantes implícitas pueden no ser efectivas y **«no se afirma uniformidad para coeficientes que crecen con $X$»** (página de seguimiento, leída; el manuscrito incluye formalización Lean según el repo).
- **[E] Lichtman** (arXiv:2611.28392, resumen leído): $\sum_{n\le x}\mu(n)\mu(n+1) \ll_\epsilon x/(\log x)^{1-\epsilon}$, y sobre primos desplazados $\sum_{p\le x}\mu(p+2) \ll_\epsilon \pi(x)/(\log x)^{1/2-\epsilon}$, refinando el método determinante de Lü–Wang–Wu y trabajo previo de Teräväinen–Lichtman sobre Möbius en primos desplazados.
- **[E] Hughes** (arXiv:2612.15815, resumen leído): para formas afines **fijas**, $\sum_{n\le x}\mu(a_1n+b_1)f(a_2n+b_2) = O(xL^{-1/2+\eta})$ uniformemente sobre $f$ multiplicativa con $|f|\le 1$, y $O(xL^{-1+\eta})$ si ambos factores son $\mu$ o ambos $\lambda$. Para sumas sobre primos compara $\sum_{p\le x}(\log p) f(p+\nu)$ con un modelo de Cramér cribado con error $O(xL^{-1/2+\eta})$, **pero el supremo del error sobre todas las $f$ es al menos de orden $x\log\log x/\log x$**: la uniformidad sobre el peso $f$ falla en general incluso en ese marco.

### 5.3 Por qué nada de esto es nuestra suma

$S(N) = \sum_{p<N} r_z(N-p)\,\Psi(N-p)\,\lambda(N-p)$ difiere de todo lo anterior en cuatro puntos estructurales:

1. **El desplazamiento es la propia escala.** Todas las cotas citadas son para desplazamientos/formas **fijos** ($h$, $\nu$, $a_in+b_i$ independientes de $x$), con constantes que dependen de ellos y sin uniformidad declarada. Aquí el «desplazamiento» es $N$ mismo.
2. **Los papeles están intercambiados respecto a $\mu(p+2)$.** En Lichtman/Hughes la función de paridad se evalúa en el primo desplazado por una constante; aquí la paridad se evalúa en el **complemento** $N-p$ y la condición de primo cae sobre la otra variable: es la convolución binaria $\Lambda * \lambda$ evaluada en un $N$ individual, el corazón del problema de Goldbach, no una correlación a desplazamiento fijo.
3. **Los pesos están correlacionados con $\lambda$ por construcción.** $r_z\Psi$ no es una función multiplicativa fija: depende de $N$, de $z = N^{9/80}$ y del perfil de factorización de $N-p$ (el certificado cuenta factores en rangos). Es exactamente el régimen donde la uniformidad sobre $f$ es falsa en general (cf. la cota inferior de Hughes para el supremo sobre $f$).
4. **Se exige una desigualdad unilateral con constante explícita, para cada $N$.** T1′ pide $S(N) \le K\cdot XV$ con $K < 0.021153289$, uniformemente para todo $N$ par grande. Incluso la cancelación bilateral $o(XV)$ para el caso sin pesos ($\Psi \equiv 1$) sería un teorema tipo Chowla–Goldbach para $N$ individual que **no existe** en ninguna fuente revisada; las versiones «casi toda escala / casi todo $N$» son incompatibles con el «para cada $N$» del certificado.

- **[T, como principio]** Esto es la barrera de paridad clásica de la teoría de cribas (Selberg; Friedlander–Iwaniec): los datos de tipo I/divisibilidad no distinguen $\lambda$, y cualquier cota del tipo requerido es equivalente en dificultad al input que falta. La reformulación elíptica no la elude, porque vía Helfgott toda cancelación de $W$ en familias proviene de Chowla para $\lambda(M(t))$ sobre el parámetro **completo** (§1).

---

## 6. Qué hipótesis adicional bastaría — y si existe en la literatura

Cualquiera de las siguientes hipótesis cerraría el hueco. Ninguna existe hoy en la literatura revisada.

- **(H1) Chowla–Goldbach uniforme con pesos de criba.** Para la clase concreta de pesos $f_N = r_z\Psi$ del certificado: $\sum_{p<N} \lambda(N-p) f_N(N-p) = o(XV)$ uniformemente en $N$. — Es, disfrazada, la propia desigualdad buscada. **No existe [H].** Lo más cercano (Chowla binario a desplazamiento fijo, §5) carece de la uniformidad en el desplazamiento y de los pesos correlacionados, y la uniformidad sobre pesos es falsa en general (Hughes, §5.2).
- **(H2) Promedios de Helfgott sobre conjuntos delgados.** Una versión de §1 con el parámetro restringido a conjuntos de densidad $\asymp 1/\log X$ (o a progresiones con módulo creciente), con error relativo $o(1)$ y uniformidad en el centro. — Vía $W(E_m) = -\lambda(m)$ equivaldría a (H1). **No existe [H].**
- **(H3) Distribución de signos sobre la sucesión desplazada.** $\#\{p : W(E_{A(N-p)}) = -1\}$ ponderado $= M/2 + O((0.0212-\delta)XV)$ uniforme en $N$. — Es literalmente la conclusión deseada sobre $H$. **No existe [H].**
- **(H4) Momentos de rango sobre la sucesión delgada.** Un primer (o segundo) momento del rango analítico de $E_{A(N-p)}$ sobre $p$, con precisión $o(XV)$ y control de la pérdida $2\lfloor r/2\rfloor$. — Los momentos conocidos (§2) son sobre familias densas con constantes $O(1)$. **No existe [H].**

**Conclusión.** La Hipótesis Puente II es una reformulación **fiel** de la paridad — la identidad $W(E_m) = -\lambda(m)$ es teorema bajo condiciones explícitas, con pedigrí real (Helfgott) — pero **no importa cancelación nueva**: toda la cancelación demostrada para signos globales en familias vive sobre el parámetro completo y desciende, vía la fórmula de Helfgott, del teorema de los números primos o de Chowla polinómico. La hipótesis adicional que bastaría es un teorema de cancelación binaria **uniforme en el desplazamiento** (el propio $N$) **con pesos de criba correlacionados**, y ese teorema no está en Helfgott, ni en Bhargava–Shankar/Smith, ni en la literatura de sesgos, ni en el manuscrito BSD de OpenAI (en lo públicamente verificable), ni en la oleada Chowla de 2026. Si aparece, lo más probable es que aparezca primero como avance sobre la convolución $\Lambda * \lambda$ en $N$ individual — es decir, como un avance sobre Goldbach mismo, no como un corolario de la geometría de familias.

---

## Fuentes

**Leídas (resumen o documento completo, según se indica):**
- H. A. Helfgott, *On the behaviour of root numbers in families of elliptic curves*, arXiv:math/0408141 (resumen leído; v1 2004, v3 2009).
- H. A. Helfgott, *Root numbers and the parity problem*, tesis de Princeton, arXiv:math/0305435 (resumen y fragmentos).
- J. Desjardins, *On the variation of the root number in families of elliptic curves*, arXiv:1610.07440 (fragmentos); *Root number in integer parameter families of elliptic curves*, arXiv:1810.12787 (resumen y fragmentos).
- S. Bettin, C. David, C. Delaunay, *Non-isotrivial elliptic surfaces with non-zero average root number*, arXiv:1612.03095 (resumen y fragmentos).
- M. Bhargava, A. Shankar, *Ternary cubic forms having bounded invariants, and the existence of a positive proportion of elliptic curves having rank 0*, Annals of Math. 181 (2015), 587–621 (resumen y fragmentos; incluye el Teorema 3 sobre familias por congruencias).
- M. Bhargava, C. Skinner, W. Zhang, *A majority of elliptic curves over $\mathbb Q$ satisfy the Birch and Swinnerton-Dyer conjecture*, arXiv:1407.1826 (resumen y fragmentos).
- A. Smith, *$2^\infty$-Selmer groups, $2^\infty$-class groups, and Goldfeld's conjecture*, arXiv:1702.02325 (resumen y fragmentos); *The Birch and Swinnerton-Dyer conjecture implies Goldfeld's conjecture*, arXiv:2503.17619 (resumen y fragmentos).
- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*, arXiv:2611.28392 (resumen leído completo).
- S. D. Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815 (resumen leído completo).
- OpenAI, repo github.com/openai/math: `README.md` y `lean/docs/386.md` (leídos completos); página alphaXiv del manuscrito BSD (leída; solo contiene una presentación divulgativa).
- Página de seguimiento *The two-point Chowla conjecture*, openai-aftermath.mathnt.net (leída; fuente secundaria para antecedentes de Chowla y para el alcance declarado del manuscrito de la familia 007).

**Citadas de segunda mano (marcadas en el texto):** Tao, arXiv:1509.05422; Tao–Teräväinen, arXiv:1809.02518; Matomäki–Radziwiłł y Matomäki–Radziwiłł–Tao (vía antecedentes de la página de seguimiento); Helfgott–Radziwiłł y Pilatte (ídem); Rizzo y Chinis (vía Desjardins y Bettin–David–Delaunay); Zubrilina y Bober–Booker–Lee–Lowry-Duda (vía Hua–Mok, arXiv:2609.00777); Landesman, *The geometric average size of Selmer groups* (notas públicas, Harvard); resúmenes secundarios del manuscrito BSD (binaryverseai.com, aiincontext.com, bcfeather.github.io; y Scientific American para la verificación de Sutherland).
