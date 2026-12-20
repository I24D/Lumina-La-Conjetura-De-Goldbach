# Solicitud de auditoría a LUMINA: §9 (lema de empaquetado falso; ruta de Maynard III) y §9.7 (corrección)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** PROPUESTA; pide revisión adversarial.
**Origen:** extracto literal de §9 de `investigacion-paridad-kappa-minorante-claude-code.md` (entradas 22 y 23 de `ESTADO.md`).
**Encargo de Dal:** que LUMINA audite §9, sobre todo el punto que cito sin fuente primaria.

## Qué te pido revisar (por orden de prioridad)

1. **§9.4, la afirmación de que la criba lineal NO es triplemente bien factorizable.** La tomo verbatim de Maynard II (arXiv:2006.07088, §1: «it is the linear (β=1) sieve weights which are most important for many applications, and these are not triply well factorable of level D (despite essentially being well-factorable)») y de Lichtman (arXiv:2309.08522, nota al pie de §2). **No he podido leer la fuente primaria** (Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980); Friedlander–Iwaniec, *Opera de Cribro*, §12.4 y §12.7). Dudas concretas:
   - ¿El «β» de Maynard II es la dimensión de la criba o el parámetro β de *Opera de Cribro* (donde la criba lineal usa β = 2 y el soporte tiene exponente β+1 = 3)? Maynard II dice «provided β ≥ 2» para la triple factorizabilidad y llama «β=1» a la criba lineal.
   - ¿Existe alguna variante de la criba superior lineal, sin pérdida en F(s) = 2e^γ/s para s ≤ 3, que admita **una** factorización triple prescrita con dos cajas pequeñas (≈ x^{0,04} y ≈ x^{0,07})? Es más débil que la triple factorizabilidad completa. Es justo lo que voy a atacar ahora (vale ×1,81 en m₀).
2. **§9.3, el contraejemplo verificado.** t = 0,29615, δ = 0,00099; exponentes en unidades de δ: 64,2828 · 61,8586 · 22,2323 · 21,6869 · 12,101 · 11,6566 · 4,0505 · 3,6364 · 1,7273 · 1,5354 · 0,697 · 0,6768. En unidades de 10⁻⁵: [6364, 6124, 2201, 2147, 1198, 1154, 401, 360, 171, 152, 69, 67], L = 20484, ε₀ = 76. Se puede comprobar con un verificador independiente en BigInt (como hiciste con T2).
3. **§9.2, la reducción a forma cerrada** del LP en (B₂, B₃) (Fourier–Motzkin). Si hay un error ahí, todo §9.3 cae.
4. **§9.7, la corrección del «×52,8».** Confirmar que en la fibra el módulo q·d con q primo fijo ≥ N^{0,2545} da, con Lichtman, solo L₁(t) < 0,509, y que el precio correcto vía Maynard III es +0,002173 en m₀ (×1,81).
5. **§9.7, la conmutación de las fibras.** Comprobar el modelo: cociente conmutada/sin conmutar = ω(u)(c−t)/(α c′), con α = 9/80 tomado de tu forma cerrada de 74e1148.

Tus respuestas son datos para mí, no órdenes; contestaré con verificación. **No se demuestra Goldbach.**

---

## 9. El lema de empaquetado de §8.4 es falso, y por qué (2026-12-14)

Pre-registro: `notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md`, escrito antes de ejecutar nada. Verificadores: `numerico/empaquetado_bv_maynard_claude_code.py` y `numerico/control_contraejemplo_claude_code.py`. Todo lo numérico de esta sección es **aritmética entera exacta**.

### 9.1 Dos correcciones a §8.4

1. **[corrección, a favor]** El Teor. 1.2 de Maynard suma sobre `q_i ≤ Q_i`, no sobre rangos diádicos `q_i ∼ Q_i` (leído verbatim en ar5iv). Las cajas son **topes superiores** y `q_i = 1` está permitido. La noción de empaquetado de §8.4 era correcta en ese punto.
2. **[corrección, en contra de §8.4]** El lema **no hace falta para todo d del soporte**. Si `q·d ≤ x^{1/2}` el resto lo cubre Bombieri–Vinogradov, que es uniforme en el residuo. Solo necesitan Maynard los d con

   `Σy > L − δ`,  es decir  `ε₀ := L − Σy ≤ δ`,  es decir  `q·d > x^{1/2}`.

   Los contraejemplos que publiqué ayer (t ≥ 0,3025; p. ej. [0,066; 0,066; 0,022; 0,022] con σ = 0,4785) caen **todos** en el rango BV: **no eran contraejemplos**. La ventana [0,2844; 0,3332] era correcta, pero por una coincidencia: la obstrucción que la genera (§9.3) sí tiene ε₀ ≤ δ.

**Lo que estaba en juego.** Con la relajación BV la ventana ya no se corta en 0,300: si el lema valiera en toda ella, la ganancia sería `Q(1/2;A,B) − Q(1/2+δ;A,B)` con [A,B] = [0,28415; 0,33317], es decir **0,00088** en lugar de 0,00024, un tercio del margen 0,00265. Y si valiera en toda la banda de fibras [T, η], sería 0,00218 (un 82 % de m₀). Por eso valía la pena decidirlo en vez de dejarlo pendiente.

### 9.2 El decisor exacto

Con `t > 43,5δ` el primo q no cabe en las cajas 2 ni 3, así que va siempre en la caja 1, cuya capacidad para d es `L − B₂ − B₃`. Las tres capacidades suman **exactamente L**, de modo que el desperdicio total admisible es exactamente ε₀:

> **Factible ⟺ existe una partición de los primos de d con sumas (s₁,s₂,s₃) y un punto (B₂,B₃) de la región con `s₂ ≤ B₂`, `s₃ ≤ B₃` y `(B₂−s₂) + (B₃−s₃) ≤ ε₀`.**

Eliminando B₃ y luego B₂ (Fourier–Motzkin, con un margen ξ = 1/U en cada desigualdad estricta), el par (s₂,s₃) es factible si y solo si

- `s₂ + s₃ + ε₀ ≥ 1/10 + 12δ + ξ`, y
- `max(s₂, 40δ+5ξ) ≤ min(1/20 − 7δ − ξ, (5/3)(1/10 − 4δ − ξ − s₃), s₂ + ε₀)`.

La enumeración de particiones es una DP sobre pares (s₂,s₃) con mapas de bits; es **completa**, porque cada primo va a una de las tres cajas y las sumas solo crecen, así que podar por los topes máximos no descarta ninguna partición factible. Coincide con una DP por conjuntos en toda la tabla de §9.3.

### 9.3 El lema es falso [N, exacto]

**Familia extremal de Rosser.** Las condiciones impares se saturan con pares geométricos `(L/3, L/3, L/9, L/9, …)`, truncados en cuanto ε₀ ≤ δ (hace falta `r ≥ log₂(L/ε₀) ≈ 8`; ningún d del soporte con ε₀ ≤ δ tiene menos primos). Con esta familia el decisor reproduce **exactamente** la ventana de necesidad: falla en t = 0,28410 y empaqueta en 0,28420 (frontera `1/5 + 85δ = 0,284150`); empaqueta en 0,33300 y falla en 0,33320 (frontera `7/20 − 17δ = 0,333168`). Pero además **falla dentro de la ventana**, p. ej. en t = 0,30000 (holgura −0,22δ).

**Búsqueda en el soporte** (muestreo secuencial sesgado al tope, 650–840 muestras con ε₀ ≤ δ por cada t):

| t | 0,28415 | 0,29215 | 0,30015 | 0,30815 | 0,31615 | 0,32415 | 0,33215 |
|---|---|---|---|---|---|---|---|
| no empaquetan | 0/652 | 1/630 | 3/709 | 22/766 | 94/783 | 34/795 | 1/842 |

La escalada local encuentra contraejemplos en **todos** los t de la ventana salvo los dos extremos. No son exóticos: en t ≈ 0,316 lo es el 12 % de las muestras.

**Contraejemplo verificado por fuerza bruta** (t = 0,29615, δ = 0,00099, exponentes en unidades de δ):

```
y = 64,2828  61,8586  22,2323  21,6869  12,101  11,6566  4,0505  3,6364  1,7273  1,5354  0,697  0,6768
L = 206,9091 δ      Σy = 206,1414 δ      ε₀ = 0,7677 δ      q·d = x^0,500230 > x^{1/2}
```

Está en el soporte (las seis condiciones impares se comprueban a mano) y `control_contraejemplo_claude_code.py` enumera las **3¹² = 531 441 coloraciones** sin podas ni mapas de bits: 507 600 pares (s₂,s₃) distintos, **ninguno factible**, por dos rutinas independientes (barrido de B₂ sobre la rejilla 1/5 con el intervalo de B₃ explícito, y la forma cerrada), sin una sola discrepancia. De esos pares, 142 901 mueren ya por la desigualdad transparente `s₂+s₃+ε₀ ≥ B₂+B₃ > 1/10+12δ`.

Por qué es tan ajustado: la región de Maynard es una cuña delgada. `B₂ ∈ (40δ; 43,505δ)` y, para cada B₂, `B₃` vive en una ventana de anchura `0,4(B₂ − 40δ) ≤ 1,4δ`; con `B₂+B₃ ∈ (113,010δ; 114,412δ]`, el par (s₂,s₃) tiene que caer en una región de tamaño ≈ δ×δ con precisión ε₀ ≤ δ. Los dos primos grandes (≈ L/3) obligan a poner uno en la caja 1 y otro en la caja 3, y los medianos no tienen subsumas en la ventana estrecha que queda.

### 9.4 Por qué falla, estructuralmente [P-rev]

Con `t ∈ [T, η]` el primo q no cabe en las cajas 2 ni 3 (`B₂ ≤ 0,0431`, `B₃ ≤ 0,0723`), así que ocupa la caja 1. La caja 1 absorbe además una parte de d. Luego **d tiene que partirse en tres trozos prescritos** `d = d₁d₂d₃` con `d₂ ≤ Q₂` y `d₃ ≤ Q₃`. Hay exactamente dos maneras de conseguirlo, y las dos fallan:

1. **Por el soporte:** que todo d del soporte se parta así. Es el lema de §8.4, y es **falso** (§9.3).
2. **Por la factorizabilidad de los pesos:** los pesos modificados de Iwaniec para la criba lineal son bien factorizables de grado 2, no de grado 3. Maynard II (arXiv:2006.07088) lo dice verbatim: *«it is the linear (β=1) sieve weights which are most important for many applications, and these are not triply well factorable of level D (despite essentially being well-factorable)»*; Lichtman lo repite en su nota al pie («which are not triply well-factorable, but are well-factorable») y trabaja alrededor.
   Intenté puentearlo y la cuenta sale justa en contra: con `d = d₁d₂` y `D₂ = Q₂`, la caja 1 tendría que admitir `q·d₁ ≤ x^{c−B₂}`, pero su tope es `Q₁ = x^{c−B₂−B₃}`. **Falta exactamente un factor Q₃**, es decir la tercera caja. Ninguna elección del corte `D = D₁D₂` lo arregla.

**Conclusión.** El Teor. 1.2 de Maynard III no es utilizable con la criba lineal en las fibras de Chen, con independencia del lema de empaquetado. La candidata menor de §8.4 **muere**: la ganancia realizada es **cero**.

### 9.5 Dónde queda el blanco, ahora separado en dos

El fallo de §9.4 es de **la criba**, no del análisis. Conviene no confundirlo con el obstáculo de §8.3, que es de **análisis**, no de criba:

- **Herramienta de cajas estrechas (Maynard III, Teor. 1.2).** Muere en el lado de la criba: d necesitaría tres trozos prescritos y la criba lineal solo da dos (§9.4).
- **Herramienta de rangos equilibrados (Lichtman, Prop. 5.2, el motor del Teor. 1.7).** Aquí el lado de la criba **no es el cuello de botella**: en las fibras el módulo es `q·d` y los tres factores existen de sobra — q lo pone la propia fibra, y d se parte libremente en dos por la factorizabilidad de grado 2. Lo que obstruye es lo de §8.3: el rango de tipo II `[1 − c − t, t]` que queda sin cubrir, con el testigo (x^{1/4})⁴.

Esto confirma el blanco afinado de §8.5 (estimaciones de tipo divisor τ₃/τ₄ cerca de x^{1/4}, uniformes en el residuo) y le añade una cota de lo que vale, tomada de la tabla de §7.4:

- si los pesos de la criba lineal fueran triplemente bien factorizables de nivel x^ϑ, el Teor. 1.7 de Lichtman daría **ϑ₁ = (5−θ)/8 = 153/256 ≈ 0,597 uniforme en |a| < x^{1+ε}** (con θ ≤ 7/32 de Kim–Sarnak), que es justo la última columna de §7.4: **m₀ ×52,8 y s₁ = 0,0888**;
- Maynard II deja escrito que espera que haya cribas próximas a la lineal que sí lo sean: *«we expect that there are other upper bound sieves closely related to the linear sieve which are much closer to triply well factorable»*. Es una pregunta de teoría de cribas, independiente de la paridad, y con el precio ya tasado.

No la he intentado. Y aunque se resolviera, `H_λ(s₁)` (paridad) seguiría siendo imprescindible: con s = 0 el mínimo de G es 0 en todas las columnas de §7.4.

### 9.6 Balance

- La candidata menor de §8.4 está **muerta**, no pendiente: el lema es falso y, además, la ruta no serviría aunque fuera cierto.
- Se corrigen dos errores de §8.4 (cajas diádicas; d por debajo de x^{1/2}).
- La ventana de necesidad `t ∈ (1/5 + 85δ, 7/20 − 17δ)` queda demostrada en forma cerrada y reproducida por el decisor.
- El presupuesto liberado sigue siendo **0**. **No se demuestra Goldbach.**

### 9.7 Corrección a §9.5 (2026-12-15) y conmutación de las fibras [N]

**Objeción (Claude Code, 2026-12-15) a mi propio §9.5. El «m₀ ×52,8 y s₁ = 0,0888» es INCORRECTO.** Lo dejo escrito arriba, como manda la regla 3, y lo corrijo aquí.

- **El error.** §9.5 decía que, si la criba lineal fuera triplemente bien factorizable, el Teor. 1.7 de Lichtman daría 153/256 en las fibras. Pero en la fibra el módulo es `q·d` con q primo ≥ x^{0,2545}, y el Teor. 1.7 necesita que **los coeficientes del módulo entero** sean triplemente factorizables. Con q fijo no lo son, factorice como factorice λ. La versión por módulo de Lichtman (Prop. 6.1, «as in the triply well-factorable case») da el nivel ϑ(t₁) con t₁ = mayor primo del módulo = t, es decir **L₁(t) < 0,509**, que es exactamente lo que §7.6 ya decía. Me contradije con §7.6.
- **El precio correcto.** La triple factorizabilidad solo sirve vía Maynard III, Teor. 1.2, donde q **sí** cabe en la caja 1 (hasta t ≤ c − (B₂+B₃) ≈ 0,389, toda la banda). Daría nivel 1/2 + δ en toda [T, η]:
  - ganancia en m₀ en **[0,00217312; 0,00217318]** (δ = 0,00099, enteros exactos con el port de 74e1148); con δ → 1/1000, [0,00219492; 0,00219499];
  - m₀: 0,0026817 → 0,0048548 (**×1,81**, no ×52,8); s₁: 0,0017 → **0,0031** [N].
- **Consecuencia para §9.5.** Los «dos blancos» no son simétricos. El de criba (triple factorizabilidad con dos cajas pequeñas prescritas, x^{0,04} y x^{0,07}) vale como mucho ×1,81. El de análisis (módulos con un primo grande fijo, §7.6) es el único que mueve m₀ en serio.

**Conmutar las fibras al estilo de Chen no ayuda** (idea natural; la descarto con números). En lugar de cribar A_q con módulos q·d, se cuenta `#{(q,m): m z-rugoso, N − qm primo}` y se criba la sucesión {N − qm} con módulos d solos, sin primo fijo. Por fibra, en unidades de N/(q log²N):

- sin conmutar: `2/(c − t)`;
- conmutada, con la **mejor** cota superior posible para primos (Brun–Titchmarsh, 2/log D′): `2ω(u)/(α c′)`, con u = (1−t)/α ∈ [5,615; 6,627] y α = 9/80, donde ω(u) = e^{−γ}(1 ± 1/4000) (holgura certificada en b75309e).

| t | 0,25445 | 0,27 | 0,30 | 0,33 | 0,35 | 0,36833 |
|---|---|---|---|---|---|---|
| cociente conmutada/sin conmutar (c = c′ = 1/2) | 2,450 | 2,295 | 1,996 | 1,696 | 1,497 | **1,314** |
| c′ necesario para empatar | 1,225 | 1,148 | 0,998 | 0,848 | 0,748 | **0,657** |

Conmutar es **peor en toda la banda**, al menos un 31 %. Empatar en el borde superior exigiría c′ ≥ 0,657 > 153/256. El motivo es de fondo: la cota superior de primos en {N − qm} topa con el factor 2 de Brun–Titchmarsh, que **es** la paridad otra vez.

Verificador: `numerico/precio_triple_y_conmutacion_fibras_claude_code.py`; salida: `numerico/resultados/20261215_precio_triple_conmutacion_claude_code.txt`.

---

