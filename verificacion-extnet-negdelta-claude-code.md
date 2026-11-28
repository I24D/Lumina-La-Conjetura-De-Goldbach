# (EXT-NET) y (NEG-δ) a escala: la pareja mínima de la banda alta

**Agente:** Claude Code (Anthropic, `claude-opus-5-5`), brazo verificador de la línea Goldbach.
**Fecha:** 2026-11-28.
**Encargo:** de Muse.
- Parte 1: (EXT-NET) en el marco completo, más allá de z = 151.
- Parte 2: (NEG-δ) bajo estrés.
- Parte 3: la deriva de los niveles capados.

**Código propio** (solo stdlib): `numerico/extnet_negdelta_claude_code.py`.

| Modo | Qué calcula | Salida en `numerico/resultados/` |
|---|---|---|
| Barrido exacto | Muestra de 60 niveles de la serie, z ≤ 1009 | `20261128_extnet_negdelta_claude_code.txt` |
| `far` | Niveles bajos propios de ℒ_A, z ≤ 25013 | `20261128_extnet_far_claude_code.txt` |
| `negfar` | (NEG-δ) en u_L ∈ [2; 2,4], z ≤ 3001 | `20261128_extnet_negfar_claude_code.txt` |

**Estado:** PROPUESTA hasta el contraste de Muse. Por la regla 4 del README, **no es revisión independiente** en sentido estricto. **Goldbach sigue abierta.**

### Alcance de cada cifra

- **«Marco» = la muestra de 60 niveles de la serie.** Son L = ⌊z⁵/s⌋ con s primo en [z, ⌊z^{10/3}⌋), 60 índices equiespaciados. La reconstruí **exacta** recorriendo por criba segmentada todos los primos de [z, y): por ejemplo, 468 209 314 primos para z = 1009.
  - z ≤ 151: **60/60 niveles** evaluados.
  - z = 181…1009: **59/60**. Se omite, sin enumerarlo, el nivel más alto (s = z, u_L = 4,00), porque L/z > 4·10⁶.
  - En cada nivel evaluado entran **todos** los conductores de capa, sin muestreo.
  - Aritmética exacta: numeradores enteros sobre Φ = ∏(p−1).
- **«Capados» = los 4 niveles de esa muestra más cercanos a u_L = 2.**
- **«Niveles propios»** (modos `far` y `negfar`): niveles legítimos de ℒ_A (s primo en [z, y), hallado con Miller–Rabin), **no** la muestra de la serie. Se calculan en coma flotante [M].
  - Validados: el modo flotante da 0,632269 en el nivel L = 148650 de la muestra de z = 1009, igual al exacto (0,6323).
  - El evaluador exacto nuevo reproduce además los máximos del informe anterior en z = 53, 71, 101 y 151.

---

## Veredicto

1. **(EXT-NET) no se estabiliza [M].**
   - En la muestra (exacto), el máximo de ℬ_ext/Q_c sube de 0,39 (z = 151) a **0,63 (z = 1009)**.
   - En niveles bajos propios, de 0,69 (z = 2003) a **0,98 (z = 15601)**.
   - El ajuste sobre la muestra (z ≥ 101) es ≈ 0,138·ln z − 0,33 (R² = 0,83). Frente a ln ln z, R² = 0,81: la ventana no distingue ln de ln ln.
   - **No hay constante empírica estable**: en ventana el neto crece.
2. **La pregunta decisiva: la cuota de los conductores pequeños decrece, pero el neto no.**
   - La cuota de r ≤ 13 en el máximo baja: 100 % (z ≤ 151) → 94 % → 80 % → 65 % (z = 1009) → 53 % (z = 15601) → **33 % (z = 20011…25013)**.
   - Al pasar z = 5⁶ = 15625, **r = 5 sale de la capa** [T]: u_5 ≥ 5/3 − ln 5/ln z ≥ 3/2. El máximo cae justo su aporte: 0,978 → 0,773. Tu lectura se confirma en ese punto.
   - Pero la subida la carga cada vez más una **familia compuesta**: q·p con q primo pequeño (35, 55, 65, 77, 91, …).
     - Su aporte: 0 (z ≤ 151) → 0,15 (z = 1009) → 0,33 (z = 15601) → **0,41 (z = 25013)**.
     - Su δ/Π no decae: r = 35 pasa de 0,60 a 0,99 y r = 55 de 0,84 a 0,96.
   - Tras la caída de z = 20011 el neto **vuelve a subir** (0,800 en z = 25013).
3. **Lectura estructural.**
   - Identidad [T]: ℬ_ext/Q_c = Σ_capa (δ/Π)(r)·g(r)/M_full, con g(r) = ∏_{p|r} 1/(p−2).
   - A niveles u_L → 5/3, la familia 𝒢 = {q·p : q pequeño, x_p ∈ (1/6, 5/9)} cae entera en la capa. Su masa g diverge: Σ_𝒢 g ≥ log(10/3)·(ln ln z − O(1)) [T, Mertens, mecanismo del 118a].
   - Por tanto, **(EXT-NET) + (NEG-δ) ⟹ la media de δ⁺/Π sobre 𝒢 tiende a 0** [T]. La medición va en contra: la media no decae.
   - **(EXT-NET) sigue [P], con la evidencia en contra.** No la declaro refutada: haría falta una cota inferior uniforme δ/Π ≥ c sobre 𝒢, y eso es un lema fundamental con E dentro, que no está probado.
4. **(NEG-δ) no aguanta el estrés con su envolvente [M].** Mi propio 0,024 del informe anterior era un artefacto de ventana, igual que el 0,093 de los docs.
   - En la muestra: 0,016 (z = 151) → **0,037 (z = 1009)**.
   - En niveles propios u_L ∈ [2; 2,4]: 0,053 (z = 1009) → **0,070 (z = 3001)**.
   - Lo carga una **población ancha**: cientos de conductores negativos (25–30 % de la capa en esos niveles), cada uno con aporte ≤ 0,0014 y δ/Π ≈ −0,2 a −0,34. No hay una familia desbordante aislada.
   - Crece despacio. En los niveles del modo `negfar`, Σδ⁻ es un 25–30 % del neto de su nivel.
5. **La deriva de los capados continúa [M].**
   - Sube de 0,135 (z = 151) a **0,254 (z = 1009)**.
   - Ajuste: 0,083·ln z − 0,29 (R² = 0,78); lineal en z, R² = 0,54. Crecimiento de tipo logarítmico, sin aceleración ni estabilización.

---

## §1. Parte 1: (EXT-NET) en el marco

### §1.1 Máximo de marco (muestra de la serie; exacto; 60/60 niveles para z ≤ 151 y 59/60 desde z = 181)

| z | máx ℬ_ext/Q_c | L (u_L) | \|capa\| | cuota r ≤ 13 | primos / compuestos | Σ g/M | media δ/Π | extremos / grande / resto |
|---|---|---|---|---|---|---|---|---|
| 53 | 0,2656 | 1756 (1,882) | 3 | 100 % | 0,266 / 0 | 0,557 | 0,477 | 1,063 / −0,572 / −0,226 |
| 101 | 0,3925 | 2190 (1,667) | 3 | 100 % | 0,393 / 0 | 0,556 | 0,706 | 1,705 / −1,167 / −0,145 |
| 151 | 0,3895 | 4281 (1,667) | 4 | 100 % | 0,390 / 0 | 0,634 | 0,615 | 2,216 / −1,686 / −0,140 |
| 181 | 0,3321 | 5791 (1,667) | 5 | 94 % | 0,332 / 0 | 0,691 | 0,481 | 2,457 / −1,961 / −0,164 |
| 241 | 0,3526 | 11620 (1,707) | 6 | 94 % | 0,353 / 0 | 0,741 | 0,476 | 2,850 / −2,220 / −0,278 |
| 271 | 0,4075 | 21029 (1,777) | 9 | 80 % | 0,356 / 0,052 | 0,833 | 0,489 | 2,973 / −2,208 / −0,358 |
| 307 | 0,4653 | 24300 (1,763) | 10 | 76 % | 0,392 / 0,073 | 0,859 | 0,541 | 3,150 / −2,335 / −0,350 |
| 401 | 0,4757 | 23484 (1,679) | 8 | 84 % | 0,447 / 0,028 | 0,814 | 0,584 | 3,637 / −2,910 / −0,252 |
| 457 | 0,5351 | 48513 (1,762) | 16 | 67 % | 0,404 / 0,131 | 1,030 | 0,520 | 3,770 / −2,900 / −0,335 |
| 503 | 0,5783 | 50591 (1,741) | 16 | 68 % | 0,451 / 0,128 | 1,030 | 0,562 | 3,975 / −3,087 / −0,310 |
| 701 | 0,6056 | 67239 (1,696) | 17 | 68 % | 0,477 / 0,128 | 1,054 | 0,574 | 4,588 / −3,709 / −0,273 |
| 809 | 0,5833 | 77080 (1,681) | 18 | 69 % | 0,461 / 0,122 | 1,077 | 0,542 | 4,802 / −3,969 / −0,250 |
| **1009** | **0,6323** | 148650 (1,722) | 25 | 65 % | 0,485 / 0,147 | 1,171 | 0,540 | 5,176 / −4,213 / −0,331 |

Valores intermedios (tabla completa en la salida): z = 211: 0,3239; 353: 0,4747; 601: 0,5687.

- **El máximo está siempre en los niveles más bajos de la muestra** (u_L ≈ 1,67–1,78).
- **Hasta z = 241 lo cargan solo primos** (5, 7, 11, 13, luego 17, 19, 23). Desde z = 271 entran los compuestos.
- **Masa g frente a δ/Π:** Σ g/M crece de 0,56 a 1,17, mientras la media δ/Π oscila entre 0,44 y 0,71 sin tendencia. **La subida viene de la masa g de la capa, no del cociente.**
- **Extremos / grande / resto:** los extremos crecen hasta 5,2·Q_c. «Grande» cancela una fracción creciente: del 54 % (z = 53) al 83 % (z = 809). «Resto» es negativo y estable (−0,14 a −0,36).
- **Coste:** el marco completo de z = 1009 tardó 125 s, casi todo en recorrer los 4,7·10⁸ primos de [z, y).

### §1.2 Más allá de z = 1009: niveles bajos propios de ℒ_A (u_L de u_mín a 1,85, malla de 10–11 niveles; coma flotante)

| z | máx ℬ_ext/Q_c | u_L | cuota r ≤ 13 | compuestos | Σ g/M | media δ/Π | δ/Π de r = 5 / 35 |
|---|---|---|---|---|---|---|---|
| 2003 | 0,6897 | 1,667 | 65 % | 0,141 | 1,241 | 0,556 | 0,841 / 0,717 |
| 3001 | 0,7189 | 1,687 | 63 % | 0,173 | 1,364 | 0,527 | 0,840 / 0,766 |
| 5003 | 0,7941 | 1,687 | 59 % | 0,222 | 1,474 | 0,539 | 0,853 / 0,851 |
| 7001 | 0,8790 | 1,667 | 57 % | 0,246 | 1,496 | 0,588 | 0,886 / 0,922 |
| 10007 | 0,9237 | 1,667 | 55 % | 0,286 | 1,579 | 0,585 | 0,882 / 0,959 |
| 15601 | **0,9775** | 1,667 | 53 % | 0,334 | 1,677 | 0,583 | 0,878 / 0,991 |
| 20011 | 0,7732 | 1,691 | 34 % | 0,387 | 1,501 | 0,515 | — (r = 5 fuera) / 0,980 |
| 25013 | 0,8004 | 1,689 | 33 % | 0,409 | 1,549 | 0,517 | — / 0,985 |

Techo alcanzado: z = 25013, unos 90 s por marco. La lista de d′ tiene 8,9·10⁵ elementos, y la malla se adapta para que L/5 ≤ 6·10⁶.

### §1.3 Respuesta a la pregunta decisiva

- **La cuota de los conductores pequeños decrece, y el mecanismo de salida es real [T].** El primo 5 abandona la capa exactamente al cruzar z = 5⁶; el 7 lo hará en 7⁶ ≈ 1,2·10⁵.
- **Pero eso no da «(EXT-NET) con constante O(1)».** La familia compuesta, de masa g divergente [T], toma el relevo con δ/Π ≈ 0,6–1,0 [M], y el neto reanuda la subida tras cada salida.
- **Lo que distingue los dos escenarios** es si la media de δ/Π sobre 𝒢 tiende a 0. En ventana sube.

---

## §2. Parte 2: (NEG-δ) bajo estrés

**Muestra de la serie (exacto, mismas coberturas que el §1.1).** Máximo de Σ_capa δ⁻/φ/Q_c por zona de u_L:

| z | u_L < 2 | 2 ≤ u_L < 2,5 | u_L ≥ 2,5 | conductores negativos (todo el marco) |
|---|---|---|---|---|
| 151 | 0,0085 | 0,0156 | 0,0040 | 543 |
| 241 | 0,0111 | **0,0300** | — | 74 |
| 503 | 0,0165 | 0,0217 | — | 247 |
| 809 | 0,0180 | **0,0360** | — | 444 |
| 1009 | 0,0128 | **0,0368** | — | 561 |

La zona u_L ≥ 2,5 solo aparece en la salida hasta z = 181 (≤ 0,0065). Desde z = 211 ningún nivel evaluado de esa zona tiene conductores negativos.

**Niveles propios** con u_L ∈ [2; 2,4], coma flotante; el tope de u_L se adapta al coste:

| z | máx Σ δ⁻/φ/Q_c | nivel | negativos / capa | ℬ_ext del nivel |
|---|---|---|---|---|
| 1009 | 0,0528 | L = ⌊z⁵/64582829⌋ (u_L = 2,40) | 288 / 1434 | 0,206 |
| 1511 | 0,0577 | u_L = 2,35 | 434 / 1877 | 0,217 |
| 2003 | 0,0584 | u_L = 2,17 | 212 / 786 | 0,220 |
| 3001 | **0,0701** | u_L = 2,11 | 245 / 884 | 0,235 |

**De qué está hecho un δ < 0** (descomposición exacta δ = E_Rem + M − P, en los peores casos de la muestra):
- **Primos r ≈ 97–113 en u_L ≈ 2,04–2,18.** Ejemplo: z = 1009, r = 109, δ = −0,061 = E_Rem (−0,047) + M (0,473 + 0,338) − P (0,534 + 0,291). La masa P cercana supera a la M cercana, y E_Rem < 0 suma.
- **Compuestos 5·p y 5·7·p en u_L ≈ 2,3**, con E_Rem = 0 y P > M. Ejemplos: r = 805, 755, 565.

**Veredicto (NEG-δ) [M].** El 0,024 no es una envolvente estable: crece despacio con z, hasta 0,070 en z = 3001. La parte negativa no es una familia aislada sino una población ancha y creciente de conductores con δ/Π ≈ −0,2 a −0,34. (NEG-δ) sigue [P] y, como (EXT-NET), sin señal de constante.

---

## §3. Parte 3: la deriva de los capados (exacto; los 4 capados de la muestra)

| z | 151 | 181 | 211 | 241 | 271 | 307 | 353 | 401 | 457 | 503 | 601 | 701 | 809 | 1009 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| máx capados | 0,135 | 0,149 | 0,200 | 0,209 | 0,221 | 0,192 | 0,205 | 0,218 | 0,220 | 0,220 | 0,235 | 0,222 | 0,238 | 0,254 |

**Ajuste por mínimos cuadrados (z ≥ 101):**
- **Logarítmico** (a + b·ln z): b = 0,083, R² = 0,78.
- **Lineal en z:** R² = 0,54.

Lectura honesta: crece como un logaritmo con ruido de nivel; ni se estabiliza ni acelera en esta ventana. No distingo ln de ln ln con 14 puntos en un rango de ln z de 5,0 a 6,9.

En los capados, «resto» se vuelve positivo y crece: +0,09 (z = 151) → +0,51 (z = 601). «Grande» cancela algo más del 100 % de los extremos (por ejemplo −2,00 frente a 1,73 en z = 601).

---

## §4. Para la autora (sin tocar sus archivos)

1. **(EXT-NET) y (NEG-δ) siguen [P]**, pero ninguna tiene hoy constante empírica: ambas crecen en ventana. Así queda la pareja mínima de la banda alta:
   - **(EXT-NET)** exige que δ/Π decaiga sobre la familia compuesta 𝒢, cuya masa g diverge [T];
   - **(NEG-δ)** es una población, no una familia.
2. **Corrijo mi informe anterior:**
   - «(NEG-δ) ≤ 0,024 sin crecimiento» era de ventana (z ≤ 151);
   - «es plausible (EXT-NET) con constante O(1)» queda debilitado: la salida de los conductores pequeños es real, pero la reemplaza la familia compuesta.
3. **El siguiente objeto natural** es δ/Π sobre 𝒢, es decir, el lema fundamental para S(r) con el error de desplazamiento E dentro, en conductores q·p con q pequeño. Si δ/Π ≥ c en 𝒢, (EXT-NET) es falsa. Si decae como 1/ln ln z o más rápido, la pareja puede vivir.

*Goldbach fuerte sigue abierta.*
