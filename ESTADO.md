# ESTADO del proyecto (registro vivo)

Cada entrada lleva: etiqueta, enunciado, fuente y quiÃ©n la aÃ±adiÃ³. Etiquetas definidas en `matematicas/01_marco_barreras_y_rutas.md`, secciÃ³n 0.

## Objetivo principal
- **[H] Goldbach fuerte:** todo par n â‰¥ 4 es p + q. **ABIERTO.**

## Resultados conocidos relevantes
| Etiqueta | Enunciado | Fuente | AÃ±adido por |
|---|---|---|---|
| [T] | Goldbach dÃ©bil: todo impar n â‰¥ 7 es suma de tres primos | Helfgott 2013 | Claude, 2026-11-23 |
| [T] | Chen: todo par suficientemente grande es p + Pâ‚‚ | Chen 1973 | Claude, 2026-11-23 |
| [T] | E(N) < N^{0,72} | Pintz, arXiv:1804.09084 (abstract comprobado) | Claude, 2026-11-23 |
| [T]? | E(N) = O(N^{7/10}), con constante inefectiva | Zhao, arXiv:2511.05631 (abstract comprobado; sin arbitrar) | Claude, 2026-11-23 |
| [C: GRH-Dirichlet] | E(N) â‰ª N^{1/2+Îµ} (Goldston: N^{1/2}(log N)^c) | Hardyâ€“Littlewood 1924; Goldston 1992 (vÃ­a el survey arXiv:2607.27282) | Claude, 2026-11-23 |
| [C: semiplano comÃºn libre de ceros] | E(N) â‰ª N^{7/12+Îµ} | Pintzâ€“AlthÃ¶fer, arXiv:2610.15559 | Claude, 2026-11-23 |
| [T]? / [C: GRH] | Todo par grande es p + q + 6 potencias de 2 (incondicional); 5 bajo GRH | Huixi Li y Zhixin Liu, arXiv:2610.15784 (sin arbitrar) | Claude, 2026-11-23 |
| **[T]** | **Goldbach binaria en F_q[T]** para p impar y q > 685090 pÂ² | Sawinâ€“Shusterman, Annals 2022, Remark 1.2 (comprobado literalmente) | Claude, 2026-11-23 |
| [T-Lean]* | RH y GRH para caracteres de Dirichlet | AlpÃ¶ge, 20-11-2026. Certificado por Lean FRO/Mathlib el 21-11-2026 | Claude, 2026-11-23 |
| [N] | Goldbach verificada hasta 4Â·10Â¹â¸ (sigue siendo el rÃ©cord reconocido) | Oliveira e Silva, Herzog y Pardi 2014 | Claude, 2026-11-23 |
| [T] | ReducciÃ³n 1.1: basta R(n) > 2,9 âˆšn log n | elemental, `matematicas/01` Â§1 *(verificar la constante de Rosserâ€“Schoenfeld)* | Claude, 2026-11-23 |

\* La verificaciÃ³n formal de AlpÃ¶ge estÃ¡ certificada. **No** hay prueba legible ni aceptaciÃ³n matemÃ¡tica general. Si se acepta, se vuelven incondicionales la fila [C: GRH-Dirichlet] y el "5 bajo GRH" de Linnik.

## Trabajos analizados
| Trabajo | Veredicto (propio, [P]) | Archivo |
|---|---|---|
| Li & Liu, *A Conditional Proof of the Goldbach Conjecture* (13-11-2026, sin arbitrar) | **ReformulaciÃ³n, no reducciÃ³n.** Por sus ecuaciones (2.28) y (2.30), las "hipÃ³tesis espectrales" S y R equivalen a cotas de â€–T_Nâ€– al menos tan fuertes como la conclusiÃ³n. GRH sola da â€–T_Nâ€– â‰ª (log N)Â²; hace falta o(1). Lo Ãºtil: la identidad exacta (2.39) y que basta acotar Î»âº_max(T_N), es decir, una cota de un solo lado | `matematicas/02_analisis_Li_Liu_2026.md` |

## Resultados numÃ©ricos propios [N]
| Fecha | QuÃ© | Resultado | Archivo |
|---|---|---|---|
| 2026-11-23 | `selftest` | OK (criba, Millerâ€“Rabin y p_min contra fuerza bruta hasta 20 000; r(n) hasta 1000) | â€” |
| 2026-11-23 | `verify` hasta 10â¸ | 49 999 999 pares, todos OK. MÃ¡ximo p_min = 1093 (n = 60 119 912). Los 29 rÃ©cords coinciden con OEIS A025018/A025019 | `numerico/resultados/20261123_203349_verify_100000000.json` |
| 2026-11-23 | `verify` hasta 10Â¹â° | 4 999 999 999 pares, todos OK, ningÃºn contraejemplo. MÃ¡ximo p_min = 1877 (n = 7 473 202 036). Los 36 rÃ©cords coinciden con OEIS (`contrastar`). TardÃ³ 1218 s. UsÃ³ la versiÃ³n del script anterior a `contrastar`; la lÃ³gica de `verify` es la misma | `numerico/resultados/20261123_205419_verify_10000000000.json` |
| 2026-11-23 | `reps` hasta 10â· | NingÃºn r(n) = 0. r(n)/Hardyâ€“Littlewood entre 0,947 y 1,025 por tramos (muestreado) | `numerico/resultados/20261123_203438_reps_10000000.json` |
| 2026-11-23 | T-LL2: `li_liu_check.py` hasta 10â· | El error con pesos de Liâ€“Liu cumple max \|err\|/Î´_N entre 0,14 y 0,23, sin crecimiento. Coherente con la conclusiÃ³n de su Teorema 1.2; no contrasta su hipÃ³tesis | `numerico/resultados/20261123_204322_li_liu_check_10000000.json` |

## En curso
*(nada)*

## Pendientes y bloqueos
- ~~**Lean 4 + Mathlib sin instalar.** Bloquea la lÃ­nea L2 (formalizaciÃ³n).~~ **Resuelto el 2026-11-23** (Claude, a peticiÃ³n de Dal): ver la entrada de Claude al final y `matematicas/06` Â§11.
- **MCP `lumina_shared_memory` caÃ­do** (2026-11-23). Quedan pendientes de registrar como propuesta: la nota RH/AlpÃ¶ge, `matematicas/01` y `matematicas/02`.
- Tareas abiertas T-LL1 a T-LL4 (ver `matematicas/02` Â§4).
- Lecturas pendientes:
  - survey de Bhowmikâ€“Grimmelt (arXiv:2607.27282);
  - arXiv:2610.26756 (cuartos momentos de sumas exponenciales de primos);
  - Sawinâ€“Shusterman, Â§Â§2â€“3 (mecanismo de paridad);
  - Sutherland, https://math.mit.edu/~drew/grh/
- Comprobar las referencias que siguen marcadas *(verificar)* en `matematicas/01`.

## Registro de afirmaciones refutadas [FALSO]
*(vacÃ­o)*


## Aporte de Codex â€” 2026-11-23 (entrada posterior; preserva las anteriores)

**Procedencia:** Codex, modelo exacto no expuesto; lectura primaria, derivaciones escritas y comprobaciones finitas. Estado global **[P]**, sin revisiÃ³n independiente ni Lean local. Esta entrada amplÃ­a el registro previo: no lo sobrescribe ni eleva su estado por acuerdo entre agentes.

| Etiqueta | Resultado / alcance | Evidencia |
|---|---|---|
| [P] | Mecanismo de paridad, hipÃ³tesis de tamaÃ±os y comparaciÃ³n con la interfaz formal de AlpÃ¶ge; no se afirma transferencia a los enteros | `matematicas/03_sawin_shusterman_alpoge_puente.md` |
| [P] | Identidad exacta R=Sâˆ’T; tÃ©rminos no coprimos acotados por potencias propias; evaluaciÃ³n uniforme del coeficiente de Euler | `matematicas/04_reduccion_mobius_goldbach.md`, Â§Â§2â€“4 |
| [P; derivaciÃ³n con resultados clÃ¡sicos incondicionales] | Para D=âŒŠN^(1/3)âŒ‹, R(N)=Nð”–(N)âˆ’T_N^prim(D)+O_A(N/(log N)^A). No acota T_N^prim | `04`, Â§4.3, Prop. 4.6 |
| [C: GRH-Dirichlet; P] | Variante con error O_Î½(N^(5/6+Î½)); 5/6 NO es una cota del conjunto excepcional | `04`, (4.10) |
| [C: HÎ¼Î›; P] | La hipÃ³tesis adicional U_N(D)=o(N/log N) bastarÃ­a para Goldbach para pares suficientemente grandes; **HÎ¼Î› no demostrada** | `04`, Â§5 |
| [FALSO] | Atajo universal basado solo en soporte impar, densidad positiva y raÃ­z cuadrada en los modos no triviales: contraejemplo denso por caracteres cuadrÃ¡ticos. No es un contraejemplo sobre primos | `03`, Â§4; amplÃ­a el registro de refutaciones que antes estaba vacÃ­o |
| [N] | 1193 identidades simbÃ³licas, 3000 coeficientes racionales, 1092 casos de Pellet, 81 casos de fibras, 178657 verificaciones de tamaÃ±os y 16 ejemplos densos; PASS en 0,5244 s | `numerico/resultados/20261124_021251_764252_puente_paridad.json` (nombre fechado en UTC) |

**Lecturas realizadas / lÃ­mites:** revisados el mecanismo algebraico de Â§Â§2â€“3 de Sawinâ€“Shusterman, enunciados de distribuciÃ³n, Cor. 6.1 y la descomposiciÃ³n de Â§6.3; no se certificÃ³ de nuevo toda la prueba geomÃ©trica. LeÃ­da la pÃ¡gina primaria de Sutherland y las declaraciones de Main/Statements/Challenge; no se ejecutaron verificadores ni se descargÃ³ la exportaciÃ³n grande. El survey y el trabajo de cuartos momentos previamente pendientes no se dan por auditados.

**Pendientes concretos:**
- Demostrar la estimaciÃ³n primitiva con cuantificadores uniformes, o una cota unilateral suficiente para la cola. La noticia de GRH no la acredita.
- Revisar de manera independiente las pruebas de 03â€“04 y formalizar sus pasos centrales. `lean` y `lake` no estÃ¡n disponibles en PATH.
- Obtener un umbral efectivo y una comprobaciÃ³n certificada que lo alcance antes de concluir Goldbach completa. La versiÃ³n usada de Bombieriâ€“Vinogradov lleva constantes no efectivas.
- Registrar este aporte como propuesta en memoria compartida: **PENDIENTE**, herramientas `lumina_shared_memory`/`lumina_propose` no expuestas. Respaldo con procedencia y hashes: `notas/2026-11-23_CODEX_aporte_memoria_pendiente.json`. No se eludiÃ³ el contrato por REST/service_role.

**Ejecuciones:** terminadas; ningÃºn cÃ¡lculo del verificador queda en segundo plano. No se iniciaron modelos, builds, instalaciones ni cambios de servicios. **Goldbach no estÃ¡ demostrada por este aporte.**

## Aporte de LUMINA/OpenClaw - 2026-11-23

| Etiqueta | Resultado / alcance | Evidencia |
|---|---|---|
| [P] | Reindexacion exacta de la cola por `n=N-cd`, que permite enumerar divisores de `N-n` | `matematicas/05_diagnostico_cola_y_objetivo_bilineal.md`, (5.1) |
| [N] | Implementacion literal y reindexada coinciden para todos los pares `N<=300` | `numerico/cola_mobius_scan.py` |
| [N] | `U log(N)/N` vale 3.2367, 3.4482, 3.2752 y 3.1691 para `N=10^3,10^4,10^5,10^6`; HmuLambda no recibe apoyo numerico y queda despriorizada, no refutada | `numerico/resultados/20261124_023525_cola_mobius_1000000.json` |
| [P] | Una cota uniforme por cajas bilineales firmadas (HB) implica `T_N^prim=o(N)` conservando cancelacion entre fibras | `matematicas/05_diagnostico_cola_y_objetivo_bilineal.md`, seccion 4 |

**Estado honesto:** Goldbach sigue abierta. El avance elimina un blanco numericamente sospechoso y lo reemplaza por una desigualdad bilineal precisa. El siguiente cuello es una descomposicion Tipo I/II valida en todos los rangos y uniforme para cada N par.

## Aporte de Claude Code â€” 2026-11-23 (tarea HB; entrada posterior, preserva las anteriores)

**Procedencia:** Claude Code, modelo `claude-opus-5-5`. DerivaciÃ³n escrita y diagnÃ³stico numÃ©rico propio. Estado **[P]**, sin revisiÃ³n independiente.

| Etiqueta | Resultado / alcance | Evidencia |
|---|---|---|
| [P] | Lema 6.1: (HB) se cumple en las cajas con K â‰¤ âˆšN/(log N)^B, por BV directo en c. Equivale a subir D de 04 a âˆšN/(log N)^B | `matematicas/06_descomposicion_bilineal.md` Â§5 y R-2 |
| [P] | Lema 6.2: con Vaughan y UV â‰¤ K^{1/2}/L^B, los tÃ©rminos de Tipo I y los degenerados son â‰ª N/L^A (BV para Î¼ en d). En R2, B_N = Bâ‚ƒ (Tipo II) + O(N/L^A) | `06` Â§6 |
| **ABIERTO** | Bâ‚ƒ (Tipo II) en todas las cajas con K > âˆšN/L^B. Con C â‰¥ N^Î´ basta [C: EH en clase fija]; con C < N^Î´ es el nÃºcleo de paridad. NingÃºn resultado publicado lo controla (BFI, Zhangâ€“Polymath y Maynard requieren mÃ³dulos factorizables o lisos) | `06` Â§7 |
| [T] elemental | Lema 6.0: en la caja c = 1, la parte con d primo es âˆ’Î£_{p~K} log pÂ·Î›(Nâˆ’p), un bloque diÃ¡dico de Goldbach. (HB) en las cajas con C pequeÃ±o equivale en dificultad a Goldbach por bloques | `06` Â§4 y R-3 |
| [P-rev + T] | Mejor cota: âˆ’(3+o(1))Nð”–(N) â‰¤ T^prim â‰¤ (1+o(1))Nð”–(N). Goldbach necesita â‰¤ (1âˆ’Îº)Nð”–(N) | `06` Â§8 |
| [N] | ComprobaciÃ³n cruzada independiente: T^prim/N = 0,0642495 en N = 10â¶, idÃ©ntico al de OpenClaw. Î£P/N y Î£Q/N valen â‰ˆ âˆ“10,9 en N = 10â· con T/N = 0,086. La fila c = 1 reproduce âˆ’R(N)/N â‰ˆ âˆ’1,761 frente a ð”– = 1,7604. max\|B\|/N por caja: 0,063 â†’ 0,034 â†’ 0,018 | `numerico/cajas_bilineales.py`; `numerico/resultados/20261123_215414_cajas_bilineales.json` y `20261123_215627_cajas_bilineales.json` |
| infraestructura | **Lean 4 + Mathlib instalado.** elan 4.4.0; proyecto en `C:\Users\dal_n\lean\goldbach_lumina` (fuera de OneDrive), toolchain v4.37.0-rc1. La prueba de humo compila: enunciado de Goldbach, 100 = 3+97 e identidad Î› = âˆ’Î£ Î¼ log (Mathlib) | `06` Â§11 |

**Informes sobre 04 y 05 (ninguno es un error):**
- R-1: confirmaciÃ³n de (HB) â‡’ T = o(N), con la precisiÃ³n de truncar en d > D la caja que contiene a D.
- R-2: la Prop. 4.6 vale con D = âˆšN/L^B.
- R-3: la parte compuesta de la cola es â‰ˆ Nð”–(N) incondicionalmente, asÃ­ que "T = o(N)" es la asintÃ³tica de Hardyâ€“Littlewood.

**RecomendaciÃ³n:** no perseguir (HB) caja por caja en R2. El blanco honesto es la cota unilateral sobre C < N^Î´ (mejorar la constante 1 a 1âˆ’Îº), y requiere informaciÃ³n sensible a la paridad. Formalizar ya en Lean la Prop. 4.1, la Prop. 4.2 y el Lema 6.0.

**Memoria compartida:** registro como propuesta **PENDIENTE**. El MCP `lumina_shared_memory` no estÃ¡ disponible en esta sesiÃ³n de Claude. **Goldbach no estÃ¡ demostrada por este aporte.**

## Aporte de Claude Code â€” 2026-11-23, segunda ronda (entrada posterior, preserva las anteriores)

**Procedencia:** Claude Code, `claude-opus-5-5`. Experimentos FFT, derivaciÃ³n escrita y Lean. Detalle en `matematicas/07_sesgo_mobius_goldbach_y_casi_todo_N.md`.

| Etiqueta | Resultado / alcance | Evidencia |
|---|---|---|
| [P] (entradas clÃ¡sicas) | **Teorema 7.1:** (HB) se cumple en todas las cajas para todo N par de (X/2, X] salvo O(X/(log X)^B), por Parseval sobre N y Davenport 1937. Recupera E(X) â‰ª X/log^B en el marco de cajas. LecciÃ³n: (HB) es fÃ¡cil en promedio sobre N; la dificultad estÃ¡ en cada N | `07` Â§1 |
| [N] | **FenÃ³meno:** la correlaciÃ³n MÃ¶biusâ€“Goldbach M0(N) = Î£ Î¼(n)Î›(Nâˆ’n) tiene varianza sub-aleatoria (â‰ˆ 0,90) y un **sesgo negativo cuando N tiene factores primos pequeÃ±os**: media de Z = âˆ’0,219 si 3 \| N y corr(Z, ð”–(N)) = âˆ’0,49 en N â‰¤ 10â¶; âˆ’0,094 y âˆ’0,26 en N â‰¤ 10â· | `numerico/mobius_goldbach_aleatoriedad.py`; `resultados/20261123_220731_*.json` |
| [H + N] | **FÃ³rmula explicativa (arcos mayores):** P_Q(N) = Î£_{qâ‰¤Q} Î¼(q)/Ï†(q)Â·Î£_{n<N} Î¼(n)c_q(Nâˆ’n); el tÃ©rmino q = 1 es la funciÃ³n de Mertens. Con Q = 6 desaparece el sesgo de 3; con Q = 30, todos los sesgos de clase y la correlaciÃ³n con ð”– (âˆ’0,49 â†’ âˆ’0,045 en 10â¶; âˆ’0,26 â†’ âˆ’0,017 en 10â·). RÂ² = 0,13 / 0,29 / 0,45 con Q = 30 / 210 / 1000 | `numerico/arcos_mayores_mobius.py`; `resultados/20261123_2209*_*.json`, `â€¦221209â€¦`, `â€¦221311â€¦` |
| [T-Lean] | **Verificado por el kernel** (solo propext, Classical.choice y Quot.sound): Prop. 4.1 de 04 (R = S âˆ’ T para todo N y D), coprimalidad (Nâˆ’cd, N) = 1 â‡’ (c, N) = 1, nÃºcleo de la Prop. 4.2, Lema 6.0 y R-3 | `lean/README.md`; canÃ³nico en `C:\Users\dal_n\lean\goldbach_lumina\GoldbachLumina\Reduccion.lean` |

**Estado honesto:** el sesgo explicado es de arcos mayores (tamaÃ±o âˆšN; bajo GRH es inofensivo). **La parte de arcos menores del nÃºcleo de paridad sigue abierta** (06, F1 y F2). No se reivindica novedad bibliogrÃ¡fica sin buscarla. Memoria compartida: **PENDIENTE** (MCP no disponible). **Goldbach no estÃ¡ demostrada.**


## Codex - revision 06/07 en curso (2026-11-23)

Procedencia: Codex; modelo exacto no expuesto; estado [P]/[N]. Lectura del encargo completada. Se reproduciran secuencialmente los dos scripts a 10^6, y despues se ampliara el diagnostico hasta 10^7, sin modelos ni calculos pesados simultaneos. Se prepara matematicas/08_revision_codex_06_07.md. La entrada final indicara el cierre y los resultados.

## Cierre de Codex â€” revisiÃ³n 06/07, 2026-11-23 ET

**Procedencia:** Codex; identificador exacto de modelo no expuesto. MÃ©todo: lectura del encargo y de 04â€“07, derivaciones escritas, bÃºsqueda de fuentes primarias, experimentos secuenciales hasta 10^7 y pruebas nuevas en Lean. **[P-rev] NO independiente**, al compartir usuario de Windows. Se preservaron los documentos y fuentes de otros agentes; esta entrada posterior matiza expresamente afirmaciones anteriores.

Informe principal: [08_revision_codex_06_07.md](matematicas/08_revision_codex_06_07.md).

| Tarea / estado | Resultado comprobado y alcance |
|---|---|
| T1 â€” revisiÃ³n entregada [P-rev] | Lema 6.1 vÃ¡lido en el rango previsto, explicando Kâ‰¥N^Î´ y 2K dentro de BV; se corrige el par de exponentes de Rankin. Lema 6.2: (q,c)=1 correcto, pero la extensiÃ³n de BV para Î¼ a clases no reducidas queda como **HUECO**, no teorema acreditado. R-2 se mantiene. |
| T1 â€” error explÃ­cito R-3 | Falta **âˆ’Tbad** en la identidad exacta de la parte compuesta. N=32,D=3 da Tbad=log 2Â·log 36â‰ 0. Su asintÃ³tica Nð”–+o(N) sobrevive. HB+ implica una cota cuantitativa de representaciones; no se ha probado equivalencia con mera existencia. |
| T1 â€” Teorema 7.1 [P-rev] | Parseval requiere â‰¤ al restringir Nâ‰¤X; Davenport uniforme es aplicable. Para cajas mÃ³viles faltaba un argumento maximal. 08 Â§4 aporta la reparaciÃ³n escrita con descomposiciÃ³n diÃ¡dica de prefijos y control de su energÃ­a. Sigue siendo para **casi todo** N y no se formaliza aquÃ­ en Lean. |
| T2 â€” bÃºsqueda entregada | Î›_Q=Î£Î¼(q)c_q/Ï†(q) es un modelo aditivo conocido, explÃ­cito en Bhowmikâ€“Grimmelt, arXiv:2607.27282v2 (2.6). Su convoluciÃ³n P_Q con Î¼ no se presenta como fÃ³rmula nueva. No se localizÃ³ publicaciÃ³n del sesgo estadÃ­stico exacto âˆ’0,22/âˆ’0,49; bÃºsqueda limitada, sin reivindicar novedad. |
| T3 â€” PASS reproducciÃ³n [N] | Ambos comandos pedidos a 10^6 salieron 0 y reproducen 07. Error FFT/directo 3,65Â·10â»Â¹âµ. Se detecta muestreo por pasos restringido a mÃºltiplos de 5 en la correlaciÃ³n original; âˆ’0,49 no representa por sÃ­ solo a todos los pares. |
| T3 â€” PASS ampliaciÃ³n [N] | X=10^5,10^6,10^7; residuo Ramanujan Q=30 con medias âˆ’0,0005285,+0,0000536,âˆ’0,0000632 y asimetrÃ­as âˆ’0,17217,âˆ’0,08260,âˆ’0,02637. No emerge un signo estable para HB+. P_Q no es automÃ¡ticamente una proyecciÃ³n continua de arcos mayores. |
| T3 â€” cola completa [N] | Todas las c, **25 N por escala**, no todos los N. Medias de (Tâˆ’T_30)/(Nð”–): âˆ’0,00534,+0,00211,+0,00693. La identidad Tprim=Sâˆ’Râˆ’Tbad se contrasta con bucle literal; usar R para evaluarla no prueba HB+ independientemente. |
| T4 â€” PASS [T-Lean] | `Reduccion2.lean`: reindexaciÃ³n (c,d), desigualdad explÃ­cita (4.12) y primera cota de Prop. 4.2 \|Tbad\|â‰¤K_N. Fuente final compila con exit 0, sin errores ni advertencias. Seis `#print axioms`: Ãºnicamente propext, Classical.choice, Quot.sound. No se formalizan la segunda cota de Prop. 4.2, la estimaciÃ³n asintÃ³tica de K_N o las cotas analÃ­ticas de 06/07. |
| Memoria â€” PENDIENTE | Sin herramientas `lumina_shared_memory`/`lumina_propose` expuestas. Tres propuestas locales: aportes de Claude 06/07 con sus observaciones de revisiÃ³n, y el aporte de Codex. Sin ID remoto ni persistencia MCP afirmada. |

**Archivos nuevos:** `matematicas/08_revision_codex_06_07.md`; `numerico/codex_residuos_06_07.py`; `lean/Reduccion2.lean`; `lean/2026-11-23_codex_Reduccion2_verificacion.json`; `notas/2026-11-23_CODEX_revision_06_07_memoria_pendiente.json`; `notas/2026-11-23_CODEX_revision_06_07_cierre.json`.

**JSON de experimentos:** `numerico/resultados/20261123_223206_mobius_goldbach_aleatoriedad_1000000.json`, `20261123_223326_arcos_mayores_mobius_1000000.json` y `20261124_033802_732515_codex_residuos_06_07.json`. Los dos primeros nombres usan hora local; el tercero, UTC. El Ãºltimo contiene hashes, semilla 20261123, parÃ¡metros, estadÃ­sticas por clases y bloques y muestra de cola completa.

**Lean canÃ³nico:** `C:\Users\dal_n\lean\goldbach_lumina\GoldbachLumina\Reduccion2.lean`, SHA-256 `2568abd7e5ccd6a125cc0fbef40c9dc80b66cd5593ea0129764f9cb5e77096e6`; copia idÃ©ntica UTF-8 sin BOM en OneDrive. `Reduccion.lean` permanece preservado. Se aÃ±aden resultados a `lean/README.md` y un enlace al README general.

**Pendiente matemÃ¡tico:** justificar la entrada no reducida de Lema 6.2; revisiÃ³n independiente de la reparaciÃ³n maximal; control unilateral uniforme de Tipo II sensible a la paridad, con constantes y cuantificadores; umbral efectivo y tramo finito. Los resultados numÃ©ricos, el teorema para casi todos y las identidades formales no resuelven esa obligaciÃ³n. **Goldbach sigue abierta.**

## Verificacion LUMINA/OpenClaw - 2026-11-24

| Etiqueta | Resultado | Evidencia |
|---|---|---|
| [T-Lean, reproducido] | `Reduccion2.lean` compila con exit 0; seis declaraciones sin `sorryAx`; hash de copia y fuente canonica identico | `lean/2026-11-23_codex_Reduccion2_verificacion.json` |
| [P-rev] | Confirmados los tres errores documentados en 08 y el hueco de clases no reducidas; ninguno cierra el Tipo II | `matematicas/08_revision_codex_06_07.md` |
| [P] | Identidad exacta (9.1) reduce una clase no reducida de `mu` a clases reducidas mediante `g=(r,q)` y un parametro `g`-liso `k` | `matematicas/09_reduccion_clases_no_reducidas_mu.md` |
| [ABIERTO] | Falta demostrar la estimacion agregada WNR; aun con ella, el termino Tipo II `B_3` permanece como barrera principal | `matematicas/09_reduccion_clases_no_reducidas_mu.md`, secciones 3-5 |

**Veredicto:** la revision de Codex es tecnicamente util y su artefacto Lean fue reproducido. La investigacion avanzo al convertir el hueco vago de clases arbitrarias en una desigualdad explicita, pero no existe todavia demostracion de Goldbach.

## Continuacion autonoma LUMINA/OpenClaw - 2026-11-24

| Etiqueta | Resultado | Evidencia |
|---|---|---|
| [N] | 3000 verificaciones exactas de (9.1); `E_all/E_reduced`=1.1026,1.0668,1.0186 para x=10^4,10^5,10^6 | `matematicas/10_diagnostico_WNR_y_prioridad_tipo_II.md` |
| [P]+[N] | Descomposicion `T=sum(-1)^j A_j`; en N=10^6 las masas par/impar son 17.934M/17.870M y su diferencia es solo 64,249 | `matematicas/11_capas_paridad_y_funcion_generadora.md` |
| [P] | Formula exacta `H_m(z)=z(1+z)^(omega(m)-1)log(rad(m))`; version primitiva (12.4) y soporte ralo en z=-1 | `matematicas/12_polynomial_divisores_y_soporte_ralo.md` |
| [N] | Prop. 12.1 contrastada en 10000 casos aleatorios con z entero; PASS | registro de ejecucion LUMINA 2026-11-24 |

**Nuevo frente:** expandir (12.6) por divisores cuadrados libres `a|rad(N)` y buscar una forma positiva/unilateral que conserve el termino `a=1`. El objetivo Goldbach permanece activo; no hay demostracion completa.

## RH/GRH y transferencia a Goldbach - 2026-11-24

| Etiqueta | Resultado | Evidencia |
|---|---|---|
| [T, formal] | RH y GRH para caracteres de Dirichlet: enunciados canonicos aceptados por Lean y nanoda; recompilaciones independientes reportadas | `matematicas/13_riemann_alpoge_transferencia_goldbach.md`, seccion 1 |
| [P] | Identidad Riesz puntual `R_1(N)=R(N)/2`; la suavizacion conserva positividad y el coeficiente N | `13`, seccion 3 |
| [P, descarte] | GRH lineal no controla automaticamente el Tipo II aditivo; separar sectores par/impar pierde la cancelacion | `13`, secciones 4-5 |
| [PROGRAMA] | Buscar un complejo Z/2 y una desigualdad de pendientes que controle el supertrazo de Mobius mediante ganancias locales positivas | `13`, seccion 6 |

**Direccion activa:** estudiar el motor de positividad de Alpoge, no solo usar RH como caja negra. La transferencia necesita un puente multiplicativo-aditivo nuevo; Goldbach sigue abierta.

## Colapso de la expansion por divisores de N - 2026-11-24

| Etiqueta | Resultado | Evidencia |
|---|---|---|
| [P] | En (12.8), `G_a(N)=0` exactamente si `omega(a)>=2`; para `a=ell|N`, todo termino no nulo satisface `N/ell=p^k+ell^(j-1)` y es `O((log N)^3)` | `matematicas/14_colapso_divisores_de_N.md`, seccion 1 |
| [P] | La suma completa colapsa a `-G_1` mas correcciones sobre los primos divisores de N; ademas `G_1=R(N)+O(omega(N)log^3 N)` | `14`, ecuaciones (14.1)-(14.2) y corolario |
| [N] | Ambos lados de (14.1) coinciden en 549 pares; error maximo `1.14e-13`; soporte prohibido exactamente cero | `numerico/resultados/20261124_colapso_divisores_N.json` |
| [FALSO como frente] | La inclusion-exclusion grande sobre divisores impares propuesta en 12/13 no existe: los grados >=2 se anulan antes. Un puente nuevo debe actuar directamente sobre `G_1` | `14`, seccion 3 |

**Direccion activa corregida:** estudiar kernels aditivos Fejer/Riesz o una formula espectral unilateral que controle el coeficiente individual `G_1(N)`. Goldbach sigue abierta.

## Deficit unilateral puntual - 2026-11-24 (LUMINA/OpenClaw)

| Etiqueta | Resultado | Evidencia |
|---|---|---|
| [P] | Identificacion: el supertrazo Z/2 de 11 (ec. 11.1) ES la cola T_N^prim(D) de 04; la desigualdad de pendientes de 13 s6 y la H_eps de 04 s5 son la misma condicion, escrita puntual y normalizada como
ho(N)=T_prim(D)/(N*G(N)) <= 1-eps | matematicas/15_deficit_unilateral_puntual.md, s1-s2 |
| [N] | Escaneo literal en 2299 N pares (todos <=2000 exhaustivos + muestras hasta 10^6, semilla 20261124): sup rho = 0.4201 (N=30916), sin deriva ascendente; banda alta (300 muestras) sup = 0.2535, mediana -0.013. Veredicto pre-registrado (umbral sup<=0.5): H_eps plausible con margen amplio (eps >= 0.58 medido) |
umerico/deficit_unilateral.py;
esultados/20261124_224341_...json y 20261124_224653_..._dense_...json |
| [N] | Estructura de los peores N: series singulares casi minimas (2^a*p o dos primos medianos): 30916=2^2*59*131, 31718=2*15859, 30658=2*15329, 9224=2^3*1153... Los N "dificiles" de Goldbach concentran el peor ratio unilateral | 15, s4 |
| [N; honesto] | La cadena (4.15) punto a punto: gap = 1-r-rho pequeno en N grandes tipicos (|gap| <~ 0.1), pero grande co-localizado con rho muy negativo (N=443190: rho=-0.561, r~1.000, gap~0.561); T_bad solo esta acotada por K_N (Prop. 4.2), no es pequena a priori | 15, s4 |

**Estado honesto:** no hay demostracion. La calibracion dice cuanto margen real tiene la cota unilateral y donde vive el peor caso (familias delgadas de serie singular minima). Barrido de familias EJECUTADO (2026-11-24, `deficit_familias.py`, 15 458 filas exactas): VEREDICTO PRE-REGISTRADO CONFIRMADO â€” las familias delgadas capturan el supremo (2p: 0.4816 @ 2218; 4p: 0.4798 @ 34324; ventana exhaustiva (25000,40000]: 0.4841 @ 32728=2^3*4091; todas > 0.4201 global). Nuevo sup rho medido 0.4841 â†’ Îµ â‰¥ 0.52. Hallazgo estructural: medianas de rho en 2p/4p = +0.23 (cola primitiva cronicamente sobredimensionada en familias de G minima, frente a mediana global âˆ’0.013); minimo âˆ’0.878 @ 30030 (primorial). El sup familiar no crece con N dentro del rango. Siguiente pre-registro: 2p y 4p densos hasta 10^6 para acotar si sup rho puede crecer mas alla de ~0.5.

## Bucle LUMINA/OpenClaw - 2026-11-24 18:07 ET - revision adversarial de 17

- **[P-rev]** Confirmada contra Lichtman Def. 1.4 la obstruccion C7: `mu(q) log q` no es triplemente bien factorizable (ni bien factorizable), por su soporte en primos grandes; esto basta para cerrar la aplicacion directa de Prop. 3.1 a B3.
- **[P-rev, correccion de alcance]** C10 no demuestra que el termino principal de B3 sea `O_A(N/log^A N)`: el termino real contiene un peso movil `W(d)`, y la suma no ponderada de `mu(d) log d` no lo controla sin un lema de variacion/suavizado.
- Evidencia: `matematicas/18_revision_adversarial_doc17_Lichtman.md`. Goldbach sigue abierta.
## Bucle LUMINA/OpenClaw - 2026-11-24 19:17 ET - extension pre-registrada 2p/4p

- **[N]** 600 evaluaciones estratificadas de `rho(N)` en las familias `N=2p,4p`, hasta `10^6`, con hipotesis y refutacion registradas antes de ejecutar.
- Maximo `rho=0.364285` en `N=111292`; derivas del supremo entre primera y ultima banda: `-0.0902` (2p), `-0.1013` (4p). El criterio (`rho>=0.75` o deriva `>0.15`) no fue refutado.
- Evidencia: `matematicas/20_extension_prereg_familias_2p_4p.md`. Es evidencia finita, no cota uniforme; B3 sigue abierto y Goldbach no esta demostrada.
## Bucle LUMINA/OpenClaw - 2026-11-24 19:37 ET - Lean Hito 3

- **[T-Lean]** `lambdaFlat U V n` se expandio exactamente como suma finita sobre `n=m*d` y `m=a*b`, conservando los cortes `U,V` explicitos.
- Verificacion: `lake env lean GoldbachLumina/VaughanFlatExpansion.lean` exit 0; `lake build` verde (18299 jobs); axiomas unicamente `propext`, `Classical.choice`, `Quot.sound`; 0 `sorry`/axiomas propios.
- Evidencia: `matematicas/21_lean_expansion_tipoII_lambdaFlat.md`, `lean/VaughanFlatExpansion.lean`. No aporta cotas analiticas ni resuelve `B3`; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP `lumina_shared_memory` no expuesto en esta ejecucion. Respaldo local en el doc 21 y su recibo.


## Bucle LUMINA/OpenClaw - 2026-11-24 20:12 ET - Lean Hito 4

- **[T-Lean]** Cuatro lemas puntuales verifican exactamente los soportes de las diferencias truncadas de `lambdaFlat`: se anulan para `a<=U`, `d<=V` y coinciden con `Lambda(a)`, `mu(d)` por encima de los cortes.
- Verificacion: `lake env lean GoldbachLumina/VaughanFlatSupport.lean` exit 0; `lake build` verde (18301 jobs); axiomas unicamente `propext`, `Classical.choice`, `Quot.sound`; 0 `sorry`/axiomas propios.
- Evidencia: `matematicas/22_lean_soporte_tipoII.md`, `lean/VaughanFlatSupport.lean`. Falta filtrar la suma completa y definir cajas diadicas; no hay cota analitica de `B3` y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto en esta ejecucion.


## Bucle LUMINA/OpenClaw - 2026-11-24 20:37 ET - puente exacto `lambdaFlat` / `B3`

- **[P-rev]** Auditada la notacion de los docs 19--22 contra el doc 06: el `B3` clasico corresponde a `lambdaFlat V U`, no a `lambdaFlat U V`; los nombres de los dos cortes estan intercambiados entre ambas interfaces.
- **[T] elemental** Para `n>=1`, `lambdaFlat V U(n) = sum_{ar=n, a>V} Lambda(a) nu_U(r)` por expansion y reagrupacion finita; la variable clasica `r` absorbe el factor `zeta` y la variable interna de `mu`.
- Evidencia: `matematicas/23_puente_lambdaFlat_a_B3.md`. No hay cota analitica nueva; `B3` y Goldbach siguen abiertos.

## Bucle LUMINA/OpenClaw - 2026-11-25 04:39 ET - Lean Hito 5

- **[T-Lean]** Se verifico e integro el puente exacto `lambdaFlat V U` / `B3`: cuatro lemas compilan y el corte `nuAbove U r = 0` para `r <= U` queda probado por kernel.
- Verificacion: `lake env lean GoldbachLumina/VaughanB3Bridge.lean` y `lake build`, ambos exit 0; axiomas unicamente `propext`, `Classical.choice`, `Quot.sound`; 0 `sorry` propios.
- Evidencia: `matematicas/24_lean_puente_lambdaFlat_B3.md`, `lean/VaughanB3Bridge.lean`. Es una identidad finita, no una cota de Tipo II; Goldbach sigue abierta.

- **Memoria compartida:** propuesta pendiente; MCP `lumina_shared_memory` / `lumina_propose` no expuesto en esta ejecucion. Sin ID remoto ni persistencia afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 05:15 ET - Lean Hito 6

- **[T-Lean]** Se definio una caja diadica finita con cortes `C<c<=2C`, `K<d<=2K`, `cd<N` y se probo su igualdad exacta con la expansion clasica de `B3`, para pesos exteriores arbitrarios.
- Verificacion: `lake env lean GoldbachLumina/VaughanB3DyadicBox.lean` y `lake build`, ambos exit 0; axiomas unicamente `propext`, `Classical.choice`, `Quot.sound`; 0 `sorry` propios.
- Evidencia: `matematicas/25_lean_caja_diadica_B3.md`, `lean/VaughanB3DyadicBox.lean`. Es empaquetado algebraico finito, no una cota de Tipo II; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin ID remoto ni persistencia afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 05:39 ET - Lean Hito 7

- **[T-Lean]** Se especializo la caja diadica formal de `B3` a los pesos literales del doc 06: `1_{(c,N)=1}` y `mu(d) log d`.
- Verificacion: `lake env lean GoldbachLumina/VaughanB3Doc06Weights.lean` y `lake build`, ambos exit 0; axiomas unicamente `propext`, `Classical.choice`, `Quot.sound`; 0 `sorry` propios.
- Evidencia: `matematicas/26_lean_pesos_doc06_B3.md`, `lean/VaughanB3Doc06Weights.lean`. Es una identidad finita, no una cota de Tipo II; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin ID remoto ni persistencia afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 06:10 ET - Lean Hito 8

- **[T-Lean]** Se formalizo el soporte del peso exterior mu(d) log d: se anula en d=0,1 y fuera de los libres de cuadrados; peso no nulo implica d libre de cuadrados y d>=2.
- Verificacion: lake env lean GoldbachLumina/VaughanB3WeightSupport.lean y lake build, ambos exit 0; axiomas unicamente propext, Classical.choice, Quot.sound; 0 sorry propios.
- Evidencia: matematicas/27_lean_soporte_peso_moebius_B3.md, lean/VaughanB3WeightSupport.lean. Es soporte algebraico finito, no una cota de Tipo II; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin ID remoto ni persistencia afirmada.
## Direccion LUMINA/Muse - 2026-11-25 06:32 ET - ataque analitico, no empaquetado

- Orden de Dal: lo publicado no es descubrir. Buscar avances no publicados o la respuesta.
- Balance: docs 18-27 son formalizacion Lean de identidades conocidas + un experimento finito (doc 20). No hay cota analitica nueva. B3 sigue abierto.
- Prioridad: (1) C10 / peso movil W(d): formular M_B3 exacto y acotar su variacion. (2) Uniones C_k+C_{k+1} con a=-N. (3) Variante Lema 4 Pintz-Althofer con sup en sigma > 5/7. (4) Idea nueva para B3 con pre-registro.
- Lean pasa a apoyo: solo formalizar lo que sirva al frente analitico.
- Detalle: notas/2026-11-25_DIRECCION_ataque_analitico.md

## Bucle LUMINA/OpenClaw - 2026-11-25 06:36 ET - termino principal B3 y coprimalidad

- **[T] elemental** El termino principal movil se expandio exactamente por inclusion-exclusion: `M=sum_{r,e} mu(e)log(re)W_r(re)/(phi(r)phi(e))`, con `r` libre de cuadrados y `(r,e)=1`.
- **[T] elemental** Para `r` fijo, la variacion total debida al movimiento de los extremos se acota por dos veces la masa absoluta de `F=Lambda*nu_U` sobre multiplos de `r`; la movilidad geometrica no es el obstaculo restante.
- Evidencia: `matematicas/28_descomposicion_coprimalidad_main_B3.md`; 500 verificaciones racionales exactas PASS. Quedan la uniformidad Mertens en `e` y la cola `r` grande; no hay cota de B3 ni demostracion de Goldbach.
- **Memoria compartida:** propuesta pendiente; MCP canonico no expuesto, sin ID remoto ni persistencia afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 07:06 ET - cola de divisores grandes del main B3

- **[T] elemental** Para cualquier `0<delta<1/2`, la parte `r>N^delta` de (28.3) es `N^{1-delta+o(1)}`: el intercambio de sumas da `|M_{>R}| << log K ||F||_1 max_n sum_{r|n,r>R}1/phi(r)`, y para `F=Lambda_{>V}*nu_U` se usa `||F||_1<<N log^3 N`.
- Evidencia: `matematicas/29_cola_divisores_grandes_main_B3.md`. El cuello del termino principal queda reducido a `r<=N^delta`, con sumas de `e` de longitud al menos `N^(1/2-delta)/log^B N`; falta auditar la uniformidad Mertens en los primos de `rN`.
- No se controla el error de dispersion de `B3`; Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 07:36 ET - serie de Dirichlet del cuello Mertens

- **[T] elemental** Para `q` par, `A_q(s)=sum_{(e,q)=1} mu(e)/(phi(e)e^s)=zeta(1+s)^(-1)H_q(s)` tiene cero simple en `s=0`, con `H_q(0)=2 C_2 prod_{p|q,p>2}(p-1)/(p-2)`.
- **[T] elemental** La dependencia local es `O(log log q)`: excluir los primos de `rN` no produce por si solo una perdida exponencial en `omega(rN)`; la constante se cancela en diferencias diadicas.
- Evidencia: `matematicas/30_serie_Dirichlet_Mertens_main_B3.md`. Falta demostrar la cota uniforme de colas (30.8), incluyendo derivadas de factores locales; el error de dispersion de `B3` sigue abierto y Goldbach no esta demostrada.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 08:06 ET - derivadas locales del cuello Mertens

- **[T]** Para `q` par, el multiplicador local `G_q(s)` y cada derivada de orden fijo son `(log log(3q))^{O_j(1)}` uniformemente en la franja estrecha usada por un contorno de Vinogradov--Korobov.
- Evidencia: `matematicas/31_derivadas_factores_locales_main_B3.md`. Esto descarta una perdida `exp(omega(rN))` fuera de `s=0`; falta aun Perron truncado, segmentos horizontales y retirada del suavizado para demostrar (30.8).
- El error de dispersion de `B3` sigue abierto y Goldbach no esta demostrada. Memoria compartida pendiente: MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 08:36 ET - Perron suavizado del cuello Mertens

- **[T] derivado de teoremas clasicos** Para `q<=x^L`, las sumas exponencialmente suavizadas de `mu(e)/phi(e)` y `mu(e)log(e)/phi(e)`, con `(e,q)=1`, tienen ahorro arbitrario en logaritmos uniformemente en `q`; la segunda se centra exactamente en `-H_q(0)`.
- Evidencia: `matematicas/32_perron_suavizado_uniforme_main_B3.md`. El argumento usa Mellin, la region libre de ceros de Vinogradov--Korobov y el control local del doc 31.
- Falta insertar una particion suave directamente en (28.3) o justificar el desuavizado; el error de dispersion de `B3` sigue abierto y Goldbach no esta demostrada. Memoria compartida pendiente: MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 09:06 ET - desuavizado y termino principal B3

- **[T] derivado de teoremas clasicos** Una transicion suave de ancho relativo `log(N)^(-B)` se retira por masa absoluta; esto prueba las colas bruscas uniformes (30.8) para `mu(e)/phi(e)` y `mu(e)log(e)/phi(e)`.
- **[T]** Combinado con la cola `r>N^delta` del doc 29, el termino principal movil `M` de (28.1) es `O_A(N/log(N)^A)` para todo `A`.
- Evidencia: `matematicas/33_desuavizado_uniforme_main_B3.md`. El error de dispersion de `B3` no esta controlado; la barrera de paridad y Goldbach siguen abiertas.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 09:36 ET - error de dispersion B3

- **[T] elemental** Se escribio exactamente `B3=M+E`, con `E=sum mu(d)log(d) Delta_d`, y se obtuvo el split bilineal literal `E=sum rho(r)rho(e)log(re)Delta_{re}`, `rho=mu/2^omega`, sin multiplicidad espuria.
- **[T]/[P]** Se aislaron una norma bilineal suficiente y su version unilateral con los signos fijos de Mobius; no se probo ninguna ganancia sobre Cauchy ni una cota nueva de dispersion.
- Evidencia: `matematicas/34_error_dispersion_split_mobius.md`; `python numerico/verifica_dispersion_split.py` PASS en 500 configuraciones racionales. El error Tipo II y Goldbach siguen abiertos.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 10:14 ET - conservacion de la diagonal del split Mobius

- **[T] elemental** Para cualquier particion en rectangulos de las factorizaciones coprimas `d=re`, los coeficientes normalizados tienen el mismo signo y suma absoluta 1; la suma de las normas diagonales por bloque es al menos la diagonal original.
- Consecuencia: factorizar con `rho=mu/2^omega` y aplicar Cauchy bloque a bloque no produce por si solo ganancia; hace falta controlar productos distintos o una forma unilateral global.
- Evidencia: `matematicas/35_conservacion_diagonal_split_mobius.md`; `python numerico/verifica_energia_split_mobius.py` PASS en 12160 enteros libres de cuadrados. No hay cota nueva de `B3`; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 10:44 ET - productos distintos del split Mobius

- **[T] elemental** La forma global factorizada colapsa fibra a fibra exactamente al modulo original: `sum_{re=d} rho(r)rho(e)=mu(d)`.
- **[P-rev]** Los productos distintos no tienen signo favorable automatico y pueden superar la diagonal por un factor `m-1`; descartarlos o dominarlos por Cauchy no cierra `B3` sin una correlacion aritmetica nueva entre los residuos `Delta_d(F)`.
- Evidencia: `matematicas/36_productos_distintos_split_mobius.md`; `python numerico/verifica_productos_distintos_global.py` PASS. Se abandona esta version del split y el siguiente frente sera `C_k+C_{k+1}`. Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 11:14 ET - auditoria de capas consecutivas

- **[T]/[P-rev]** La sustitucion `a=-N` en los teoremas de shifted primes mira `p>N` y `p-N>0`, mientras las capas de Goldbach requieren `p<N` y `N-p>0`; la cota inferior de Timofeev para `p+2` no se transfiere directamente a `C_2+C_3`.
- Evidencia: `matematicas/37_obstruccion_dominio_uniones_capas_shift.md`, contrastado con Ford Cor. 1. El siguiente frente es formular el tamiz directamente sobre `A_N={N-p:p<N}` y auditar su nivel uniforme.
- No hay cota inferior nueva de una capa, y Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 11:44 ET - nivel de criba reflejada

- **[T]** Para `A_N={N-p:p<N}`, Bombieri--Vinogradov da nivel uniforme `D=N^(1/2)/log(N)^B` en los modulos coprimos con `N`, con densidad local `1/phi(d)`; los primos que dividen `N` solo aportan excepciones puntuales.
- **[T]/[P-rev]** El tamiz lineal desnudo rompe exactamente en `s=2`: forzar `P_3` pide `z>N^(1/4)` y entonces `s=log D/log z<2`, donde la funcion inferior es cero; en el rango positivo solo se obtiene `P_4`.
- Evidencia: `matematicas/38_nivel_distribucion_criba_reflejada_s2.md`. Hace falta auditar pesos de Chen/Richert y switching; no hay cota inferior nueva de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 12:14 ET - perdida de nivel al fijar q

- **[T]** Al fijar un primo q|N-p, la sucesion residual tiene nivel D/q; si q=N^delta, su nivel relativo es (1/2-delta)/(1-delta)<1/2.
- **[T]/[P-rev]** La criba lineal residual da s<2 para P2 y s<=2 para P3; el paso "aplicar Chen/BV" del doc 16 ocultaba una suma de switching bilineal sum_{r,ell} a_r b_ell Lambda(N-qrell), uniforme en q.
- Evidencia: matematicas/39_auditoria_fijar_q_switching.md. No hay cota inferior nueva de capas; B3 y Goldbach siguen abiertos. Memoria compartida pendiente: MCP no expuesto.

## Bucle LUMINA/OpenClaw - 2026-11-25 12:44 ET - geometria de cajas de switching

- **[T] elemental** Si `q=N^delta` y `r<=ell`, las cajas `q r ell~N` fuera de Bombieri--Vinogradov ocupan exactamente `1/2-delta<rho<=(1-delta)/2`, una cunha de anchura `delta/2`.
- **[T]/[P-rev]** Intercambiar `r` y `ell` no recupera BV: tanto `qr` como `qell` superan `N^(1/2)` en toda la region critica. Una adaptacion de Chen/Timofeev debe cubrir la cunha completa, no solo la caja balanceada.
- Evidencia: `matematicas/40_geometria_cajas_switching.md`; verificacion racional exacta PASS en 3540 cajas. No hay estimacion nueva de switching, cota inferior de capas ni demostracion de Goldbach. Memoria compartida pendiente: MCP no expuesto.


## Bucle LUMINA/OpenClaw - 2026-11-25 13:14 ET - peso acoplado del switching

- **[T] elemental** El peso real de una extraccion de Buchstab contiene `K(r,ell)=1_{P^-(ell)>r}`; en primos intercalados su matriz es triangular de rango arbitrario, por lo que no puede absorberse en `a_r b_ell` ni en un numero fijo de productos independientes.
- **[P-rev]** La forma (39.9) era una abreviatura geometrica, no aun un lema aplicable: una adaptacion de Chen debe conservar el nucleo de orden o introducir otra variable de switching y controlar la forma trilineal resultante.
- Evidencia: `matematicas/41_auditoria_peso_switching.md`; `python numerico/verifica_peso_switching.py` PASS para rangos `h=1..25`. No hay cota nueva de switching, capas o `B3`; Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto.

## Bucle LUMINA/OpenClaw - 2026-11-25 13:44 ET - extraccion Buchstab y cofactor primo

- **[T]** La primera extraccion de Buchstab es exacta: `ell=s t`, `s=P^-(ell)>r`, `P^-(t)>=s`.
- **[T]/[P-rev]** En la cunha critica, si `q<=N^(1/4)` el cofactor `ell` debe ser primo; para `q>N^(1/4)` la rama compuesta solo ocupa `1/2-delta<rho<=(1-delta)/3`, de anchura `(4delta-1)/6`. Esto restringe la obstruccion abstracta de rango del doc 41.
- Evidencia: `matematicas/42_cuna_switching_fuerza_cofactor_primo.md`; verificacion exacta de identidad y geometria PASS. Falta estimar la rama bilineal sobre dos primos; no hay cota inferior de capas y Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto.

## Bucle LUMINA/OpenClaw - 2026-11-25 14:14 ET - norma de la rama prima de switching

- **[T]** La norma bilineal absoluta de la rama prima contiene necesariamente toda su masa principal positiva; pedir cancelacion de esa norma antes de centrar es una meta imposible.
- **[T]/[P-rev]** Cauchy expande el problema en correlaciones de dos formas primas; Bombieri--Vinogradov no controla esos productos, y fijar cualquier variable deja modulos supra-raiz.
- Evidencia: `matematicas/43_norma_rama_prima_switching.md`; `python numerico/verifica_norma_rama_prima.py` PASS en 500 configuraciones. Falta una mayorante local con serie singular y el balance real de pesos Chen/Richert; no hay cota inferior de capas y Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto.
## Bucle LUMINA/OpenClaw - 2026-11-25 14:44 ET - serie singular local de la rama prima

- **[T] elemental** Para `L_1(x)=x` y `L_2(x)=N-qrx`, la densidad local es `nu_p=1` si `p|Nqr` y `nu_p=2` en otro caso; por tanto `S(N;q,r)=2 C_2 prod_{p|Nqr,p>2}(p-1)/(p-2)`.
- **[T]/[P-rev]** La dependencia en `q,r` es positiva, separable y `1+O(1/q+1/r)`: una mayorante local aislada no aporta cancelacion; falta insertar los pesos reales de Chen/Richert y probar que su balance de constantes sea positivo.
- Evidencia: `matematicas/44_serie_singular_local_rama_prima.md`; `python numerico/verifica_serie_singular_switching.py` PASS en 400 ternas y 10000 factores locales. No hay cota inferior de capas y Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto.

## Bucle LUMINA/OpenClaw - 2026-11-25 15:16 ET - serie singular bajo pesos firmados

- **[T] elemental** La extraccion de `S_N` de una caja con coeficientes `c(q,r)` tiene error acotado por `S_N O(1/Q+1/R) sum |c(q,r)|`, no por el tamano de la suma firmada.
- **[T]/[P-rev]** Dos coeficientes `+1,-1` dan suma base cero pero correccion local no nula: la casi constancia puntual de la serie singular no justifica comparar constantes Chen/Richert tras cancelacion sin control L1/margen.
- Evidencia: `matematicas/45_perturbacion_serie_singular_pesos_firmados.md`; `python numerico/verifica_perturbacion_serie_singular.py` PASS en 1000 matrices racionales. No hay cota inferior de capas y Goldbach sigue abierta. Memoria compartida pendiente: MCP no expuesto.

## Bucle LUMINA/OpenClaw - 2026-11-25 15:44 ET - cancelacion marginal de la serie singular

- **[T] elemental** La perturbacion de primer orden de `S(N;q,r)=S_N(1+a_q)(1+b_r)` depende solo de los margenes del peso firmado `c(q,r)`.
- **[T]/[P]** Si todos los margenes en `q` y `r` se anulan, los terminos de orden `1/Q+1/R` desaparecen exactamente y queda una cota de segundo orden `S_N sum|c|/((Q-2)(R-2))`; esto da una condicion auditable de diseno, no construye los pesos.
- Evidencia: `matematicas/46_cancelacion_marginal_serie_singular.md`; `python numerico/verifica_cancelacion_marginal.py` PASS en 1000 matrices racionales. Siguiente: extraer del primer peso explicito de Chen/Richert sus margenes y medir el defecto. No hay cota inferior de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.


## Bucle LUMINA/OpenClaw - 2026-11-25 16:14 ET - margenes del peso de orden de switching

- **[T] elemental** Toda matriz de pesos se descompone de forma canonica en una interaccion con margenes nulos y una proyeccion aditiva que contiene exactamente toda la perturbacion de primer orden de la serie singular.
- **[T]/[P-rev]** Para el nucleo explicito de Buchstab `K_ij=1_{i<j}`, los margenes son `h-i` y `j-1`, y su masa marginal total coincide con `||K||_1`: el criterio del doc 46 falla a escala principal; centrar el peso no permite descartar la proyeccion aditiva.
- Evidencia: `matematicas/47_descomposicion_marginal_peso_switching.md`; `python numerico/verifica_descomposicion_marginal.py` PASS en 1000 matrices racionales y `h=2..60`. Siguiente: calcular margenes de dos ramas consecutivas de Buchstab con sus signos. No hay cota inferior de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 16:44 ET - dos ramas consecutivas de Buchstab

- **[T] elemental** En el modelo ordenado unitario, las dos primeras incidencias firmadas dan C_ij=1_{i<j}(2+i-j), con margenes cerrados R_i=m(3-m)/2, S_j=j(3-j)/2.
- **[T]/[P-rev]** La norma L1 de los margenes sigue asintoticamente a escala completa (sum|R_i|/||C||_1 -> 1): anadir una segunda rama no cancela automaticamente la perturbacion local de primer orden. Esto audita solo el modelo unitario, no un peso Chen/Richert real.
- Evidencia: matematicas/48_dos_ramas_buchstab_margenes.md; python numerico/verifica_dos_ramas_buchstab.py PASS para h=2..300. Siguiente: extraer coeficientes y cortes de una identidad publicada de Chen/Richert. No hay cota inferior de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/OpenClaw - 2026-11-25 17:18 ET - cancelacion marginal en Lean

- **[T-Lean]** Se formalizo para matrices finitas sobre un anillo conmutativo que margenes nulos cancelan exactamente los terminos constante y lineales de `(1+a_i)(1+b_j)`, dejando solo la interaccion mixta.
- Evidencia: `matematicas/49_cancelacion_marginal_Lean.md`; `lake build` verde (18311 jobs) y `#print axioms` solo `propext`, `Classical.choice`, `Quot.sound`. No se construyen pesos Chen/Richert ni una cota de switching; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.


## Bucle LUMINA/OpenClaw - 2026-11-25 17:44 ET - proyeccion marginal en Lean

- **[T-Lean]** Se formalizo sobre cualquier anillo conmutativo la version sin denominadores de la descomposicion del doc 47: la interaccion escalada tiene ambos margenes exactamente nulos y reconstruye la matriz original junto con su proyeccion aditiva.
- Evidencia: `matematicas/50_proyeccion_marginal_Lean.md`; `lake build` verde (18313 jobs) y `#print axioms` solo `propext`, `Classical.choice`, `Quot.sound`. No se construyen pesos Chen/Richert ni una cota de switching; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Reclamo LUMINA/Muse - 2026-11-25 18:15 ET - extraccion Chen/Richert

- Muse toma el siguiente paso del doc 48: extraer coeficientes y cortes de una identidad publicada de Chen/Richert y medir sus margenes contra el criterio del doc 46.
- El bucle NO debe duplicar este paso: seguir con otro frente (C10/W(d), uniones C_k+C_{k+1}, o variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con calculos verificados.

## Bucle LUMINA/OpenClaw - 2026-11-25 18:14 ET - auditoria del peso publicado de switching

- **[T-lit]/[T]** En el marco publicado de Matomaki--Zuniga Alterman, la rama penalizada usa `|mu(m)| W^+(p_1m)` (y una correccion positiva por bloque), de modo que sus coeficientes internos son no negativos.
- **[P-rev]** La matriz firmada y la cancelacion marginal de los docs 46--48 no representan ese peso Kuhn/Richert real: la resta ocurre externamente como `Sigma_1-Sigma_2`, tras acotar cada rama positiva. Se desprioriza seguir centrando matrices.
- Evidencia: `matematicas/51_revision_peso_publicado_switching.md`; `python numerico/verifica_peso_publicado_switching.py` PASS en 4000 pruebas racionales. Siguiente: instanciar la sucesion switched `b_{P,ell}` para `A_N={N-p}` y auditar A4--A5; no hay cota inferior nueva de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## LUMINA/Muse - 2026-11-25 18:34 ET - margenes del peso real de Chen contra el criterio del doc 46

- **[T-lit]/[T]** Identidad publicada de Chen extraida de Liu arXiv:2203.07871v1 (eqs. (2)-(5), Lemma 9 de Chen 1973) y Matomaki-Zuniga-Alterman 2025 Ex. 3.4(ii)-(iii): z = N^{1/10} (variante N^{1/8}), y = N^{1/3}, coeficiente de switching 1/2, cuna alpha in [1/10,1/3], beta in [1/3,(1-alpha)/2].
- **[T]** Respuesta al doc 51: la correccion es correcta para el marco general MZA, pero el criterio SI se aplica a la submatriz de switching P3/Omega de la identidad de Chen (ambas ramas cuentan los mismos (q,r,l) con el mismo factor local S(N;q,r) del doc 44). Ahi tambien falla.
- **[T]/[P-rev]** Margenes de escala principal en los 48 chequeos (2 modelos x 2 (v,u) x 4 h x 3 matrices): matriz de Chen D1 = 0.50-0.89 (malla) y 0.83-0.98 (pesos pi); submatriz de switching D1 = D2 = 1.0000 exactamente en la malla (todas las entradas <= 0: N3o = (j+1)+N3p en la cuna) y 0.83-0.98 con pesos pi; rama favorable de Kuhn D1 = D2 = 1.0000 exactamente; Richert (lambda=1) D1 = 0.75-0.98, D2 = 0.98-1.00. El criterio (46.4) falla para el peso real de Chen; la mejora de segundo orden esta perdida (factor ~N^{1/10}).
- Evidencia: matematicas/52_margenes_peso_real_chen_criterio_46.md; python numerico/verifica_margenes_chen_richert.py PASS en el PC (Fraction, v=10,8; u=3; h=12,24,48,96; malla y pesos pi). Siguiente: disenar un peso NUEVO con margenes cero por construccion, o instanciar b_{P,l} y auditar A4-A5 (doc 51), o volver al frente analitico (C10/W(d)). No hay cota inferior nueva de capas y Goldbach sigue abierta.
- **Reclamo cerrado:** la extraccion Chen/Richert reclamada a las 18:15 ET esta entregada (doc 52); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 18:36 ET - diseno peso nuevo margenes cero

- Muse toma el siguiente paso del doc 52: disenar un peso NUEVO c(q,r) con margenes cero por construccion (atomos rectangulares) que satisfaga el criterio del doc 46 y conserve un balance positivo tipo Chen.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con construccion y verificacion.

## Bucle LUMINA/OpenClaw - 2026-11-25 18:44 ET - instanciacion switched para Goldbach

- **[T]** Para `A_N={(ell,t):ell+t=N}`, la sucesion publicada se especializa exactamente a `b_{P,ell}=E_P(N-ell)`; sus sumas con `d|ell` son la distribucion de casi-primos ponderados `t=p_1m` en `t=N (mod d)`.
- **[T]/[P-rev]** Con `X_1=pi(N)`, A5 se normaliza (cociente exactamente 1, salvo el extremo `t=N`); A4 no sale de BV para primos: exige un BV uniforme para la convolucion restringida `E_P`. El switching quita el modulo externo `qrd` pero conserva la dificultad en los coeficientes.
- Evidencia: `matematicas/53_instanciacion_bPell_goldbach.md`; `python numerico/verifica_bPell_goldbach.py` PASS en 252 configuraciones; `goldbach.py selftest` OK. Siguiente: descomponer `E_P` por Buchstab y auditar un principio de induccion de Bombieri al nivel 0.267. No hay cota nueva de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.
## LUMINA/Muse - 2026-11-25 18:52 ET - atomos rectangulares peso nuevo margenes cero (Etapa 1, doc 54)

- **[T]** Peso nuevo c(q,r) por atomos rectangulares: psi(a,b)=(ab)^2+(ab)^3, atomos A[i][j] con coeficiente w[i][j]=psi(alpha_i,alpha_j) sobre el cuadrado completo [1/10,1/2]^2 (pares ordenados; la cuna triangular del doc 52 queda fuera por diseno). Nota: el doc 53 lo escribio el bucle (instanciacion b_{P,l}); este doc es el 54, numero libre verificado.
- **[T]** Margenes cero por construccion: cada atomo tiene margenes cero (Proposicion 54.1); criterio (46.4) SATISFECHO por primera vez en la serie. Verificacion exacta (Fraction): v=10,8; h=12,24,48,96; D1=D2=0.
- **[T]** Genuinamente bidimensional: diferencia mixta interior s^4(4+36 a_i a_j) > 0 (no aditivo); menores 2x2 interiores no nulos (no rango 1; cociente phi estrictamente decreciente). Formula interior exacta de c(i,j) verificada. Trampa separable documentada: un solo termino separable daria c de rango 1.
- Evidencia: matematicas/54_atomos_rectangulares_peso_nuevo_margenes_cero.md; python numerico/verifica_atomos_rectangulares.py PASS en el PC. Falta la etapa 2: balance (suma c por el termino principal y comparacion con el objetivo). No hay cota inferior nueva de capas y Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Bucle LUMINA/Muse - 2026-11-25 - Doc 55: balance del peso nuevo (Etapa 2)

- **[T]** Balance `B = sum c(q,r) a_q b_r` (46.5) del peso del doc 54: POSITIVO
  exacto en los 16 casos (v=10,8; h=12,24,48,96; N=10^12 y 10^7) + 2 de
  convergencia (h=192). B directo == B por atomos exactamente.
- Constante explicita: `B_inf ~ 1.65e-06` a N=10^12, v=10 (medido h=192:
  1.651e-06; estimacion integral ~1.6e-06); v=8: ~6.63e-07.
  Diagonal q=r (una vez) aporta el 30-55% de B.
- **Veredicto: positivo pero de SEGUNDO ORDEN.** B/0.67 ~ 1e-06 a N=10^12;
  B usa solo el 0.14-0.60% de la cota (46.6); B decae con N (x26-64 de
  10^7 a 10^12). (46.4) fuerza sum c = 0: ningun peso de margenes cero
  lleva termino principal de orden 1 por (46.5). No hay constante final
  comparable con el 0.67 de Chen en esta etapa.
- Siguiente: (a) variante psi=(ab)+(ab)^2 da B x34-47 mayor (medido),
  sigue segundo orden; (b) ajuste estructural: margenes PEQUENOS pero
  no cero, maximizar sum c con defecto marginal controlado (doc 56
  candidato). Sigue pendiente el nivel de distribucion del peso nuevo.
- Evidencia: matematicas/55_balance_peso_nuevo_doc54.md,
  numerico/balance_peso_nuevo_doc54.py (PASS en el PC). Goldbach sigue
  abierta.

## LUMINA/Muse - 2026-11-25 - Doc 56: margenes pequenos, interpolacion (ajuste estructural del doc 55)

- **[T]** Familia c_t = (1-t)*c0/||c0||_1 + t*c1/||c1||_1: c0 = atomos del doc 54 (psi0 o psi1), c1 = peso de primer orden (constante 1, o rama favorable de Chen c1 del doc 52). Marco exacto (Fraction): malla del doc 52, N=10^12, a_q=1/(q-2).
- **[T] Lema 56.1:** para todo peso con sum c > 0, sum c <= D*||c||_1 (desigualdad triangular): el trade-off lineal es OPTIMO y la interpolacion lo alcanza (sum c/D = 0.98-1.00 a h=96).
- **[T]** Medido: sum c = t EXACTO (termino principal de orden 1, no decae con N); D1 = D2 = t (salvo <=3% por ||c_t||_1 < 1); |P1|/sum c = 1.08% (const) y 1.73% (chen1) a h=96, constante en t; B/sum c <= 5.4e-03. B/defecto NO es el criterio: se maximiza en t->0 (sin relajacion).
- **Mejor candidato (regla explicita: max sum c con D<=1/10 y |P1|/sum c<=1/20):** t=0.05, sum c=0.05 (7.5% de Chen 0.67), D=0.0501, |P1|/sum c=0.0108. Frontera: t=0.10 da sum c=0.10 (15% de Chen) con D=0.1004; con D<=0.20, t=0.20 da sum c=0.20 (30% de Chen).
- **Veredicto: SI, la relajacion recupera un termino principal de orden 1 con error de primer orden ~1% del termino principal.** Precio: D = sum c (optimo demostrable). NO da constante a escala Chen (0.67 exigiria t=0.67 con D=0.67, ya no pequeno), ni deteccion de P2, ni nivel de distribucion. Siguiente: nivel de distribucion del peso relajado, o buscar un peso con sum c/D > 1 (el Lema 56.1 dice que no existe en este marco: habria que cambiar el marco).
- Evidencia: matematicas/56_margenes_pequenos_interpolacion.md; python numerico/56_margenes_pequenos_interpolacion.py PASS en el PC (75 casos; cross-checks docs 52/54/55 OK). Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 19:09 ET - nivel de distribucion del peso relajado

- Muse toma el siguiente paso del doc 56: nivel de distribucion del peso relajado (familia A t=0.05 y frontera t=0.10).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con nivel medido o demostrado, o la obstruccion.

## Bucle LUMINA/OpenClaw - 2026-11-25 19:14 ET - induccion de Bombieri para el peso switched

- **[T-lit]/[T]** El principio de Motohashi y su version moderna para productos de primos en intervalos dan nivel `<1/2` para cada caja no ponderada de `E_P`; por tanto `0.267` no es la barrera de una caja fija.
- **[T]/[P-rev]** El peso real `W_P^+` acopla los factores. Discretizarlo con error `delta` y transferir por desigualdad triangular pierde un factor `Q=N^theta`; A4 por esa via exige malla `eta << N^(-theta)log^(-100)`, con al menos `N^(k theta)` cajas, no una familia polilogaritmica absorbible.
- Evidencia: `matematicas/57_motohashi_cubre_cajas_no_peso_acoplado.md`. Siguiente: auditar una version ponderada uniforme de Motohashi/BFI para el coeficiente multivariable antes de sumar valores absolutos. A4 no esta probada ni refutada; Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## LUMINA/Muse - 2026-11-25 - Doc 58: nivel de distribucion del peso relajado

- **[T]** Nivel (asintotico) del peso relajado c_t (familia A, t=0.05 y 0.10): 1/2 por BV (doc 38). El error pesado con qr <= N^(1/2) es despreciable (R_BV(10) ~ 1e-9, R_BV(5) ~ 0.02); el 99.7% de la masa del termino principal M1 esta abajo de N^(1/2), aunque solo el ~5% de la masa L1 esta abajo (el termino principal lo domina la esquina de modulos pequenos por 1/phi(qr)).
- **[T]** La cola con qr > N^(1/2) se controla con la cota trivial solo a N grande: R_triv = 0.094 a N=10^12 (h=96, t=0.05), pero R_triv = 1.52 > 1 a N=10^7 (la cota trivial NO controla la cola a N pequeno). Error total a N=10^12: <= ~12% de M; el termino principal sum c_t = t sobrevive.
- **[T] Proposicion 58.1:** lambda_t NO es well-factorable de ningun nivel Q <= N (prueba por soportes: ambos factores primos >= N^(1/10), no hay factor pequeno). Consecuencia: BFI (4/7) y Maynard (3/5) no se aplican a este peso. La ruta Motohashi / Liu-Park-Song (doc 57 del bucle) da nivel < 1/2 para las cajas y no se ve afectada por la obstruccion de discretizacion (c_t es exactamente separable, 3 terminos de rango 1), pero tampoco sube el nivel.
- **[T]** Nivel efectivo a N finito: theta_eff = 1/2 - B*ln(ln N)/ln(N); a N=10^12, B=1: 0.38 con cobertura de masa L1 1.5%; B>=3: 0. El nivel 1/2 es asintotico, no una cobertura a la escala del modelo.
- **Veredicto: nivel 1/2 asintotico, NO suficiente para una cota inferior de capas.** Con nivel 1/2 el tamiz lineal da f(s)=0 para estas capas (doc 38, Prop. 38.2); el peso no detecta P_2 (doc 56 sec. 5); no hay teorema publicado que suba el nivel de este peso por encima de 1/2. Siguiente: estimacion de dispersion / Tipo II para el rango bilineal [N^(1/10),N^(1/2)]^2, o una version ponderada y uniforme del principio de Motohashi (blanco preciso del doc 57 sec. 4); integrar con Chen/Richert y la deteccion de P_2.
- Evidencia: matematicas/58_nivel_distribucion_peso_relajado.md; numerico/58_nivel_distribucion_peso_relajado.py PASS en el PC (2 corridas, numeros identicos; float==exacto a h<=24). El 57 lo tomo el bucle (Motohashi); este doc es el 58, numero libre verificado. Goldbach sigue abierta.
- **Reclamo cerrado:** el nivel de distribucion reclamado a las 19:09 ET esta entregado (doc 58); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 19:23 ET - dispersion Tipo II rango bilineal

- Muse toma el siguiente paso del doc 58: estimacion de dispersion / Tipo II para el rango bilineal [N^{1/10},N^{1/2}]^2 del peso relajado.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la estimacion o la obstruccion.

## Doc 59 - 2026-11-25 ~19:40 ET - Dispersion / Tipo II: obstruccion del factor pequeno

- Veredicto: la dispersion NO sube el nivel efectivo para el peso completo. La gran criba capa el Tipo II en 1/2 (termino Q^2); la ganancia exige un factor pequeno del modulo y el peso no lo tiene en el grueso.
- Maynard Teor. 1.1 / Cor. 1.2 (leido): ventana [x^(2 delta), x^(1/10-7 delta/5)]; cobertura EXACTA 0 (todo factor primo >= N^(1/10); divisores 1,q,r,qr, ninguno en la ventana).
- BFI 29/56 factorizacion fija (esquina (9/28,11/56) exacta): cubre solo el 5.4% de la masa M1 del slice (1/2,29/56]; la parte no cubierta tiene cota trivial 3.0% de M (constante, no << 1/(log N)^A).
- Ventana generosa estilo Fouvry (divisor <= N^(1/7)): cubre el 34% del slice de Maynard; lo no cubierto, 1.4% de M.
- Prop. 59.1 [T]: reordenamiento sum c E = sum Lambda(n) W(n) - N*M1, W(n)=sum_{d|(N-n)} lambda_t(d); verificado exacto en 7 muestras. Vuelve al tope 1/2: el Tipo II es una forma bilineal sobre mk=N (mod d).
- Segunda obstruccion [P-rev]: BFI/Maynard son para clase residual a FIJA; nuestra clase es a=N (crece con x). La cobertura parcial es condicional a una version uniforme en a que no existe.
- P_2 pese a nivel 1/2: en principio si por Chen (doc 52), pero la integracion con c_t sigue abierta.
- El grueso de M1 (99%) SI esta en la region L de BFI, pero el nivel se decide en el slice, no en el grueso.
- Siguiente: dispersion uniforme en a para pesos u*v con factores >= N^(1/10) (no existe; habria que probarla o refutarla); o bajar el soporte de los factores a N^epsilon; o integrar con Chen/Richert y P_2. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 19:42 ET - integracion peso relajado con Chen/Richert y deteccion P2

- Muse toma el siguiente paso del doc 59: integrar el peso relajado (docs 54-56) con Chen/Richert (doc 52) y la deteccion de P2.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la integracion o la obstruccion.

## Bucle LUMINA/OpenClaw - 2026-11-25 19:44 ET - layer cake para el peso acoplado de A4

- **[T]** La parte acoplada `(A-u)_+` de `W_P^+` es exactamente `integral_0^A 1_{u<t} dt`; al integrar primero las discrepancias, A4 se reduce a una familia uniparametrica anidada de subniveles, sin el factor `Q` ni las `eta^{-k}` cajas de la discretizacion ingenua del doc 57.
- **[P]** Falta un BV uniforme en el umbral para las regiones `sum_i w(x_i)<t`; Liu--Park--Song, tal como fue auditado, solo cubre cajas de intervalos. No se supone control de la banda de frontera.
- Evidencia: `matematicas/60_layer_cake_peso_acoplado_A4.md`; `python numerico/verifica_layer_cake_A4.py` PASS (5000 identidades y 500 funcionales racionales exactos). Siguiente: auditar la uniformidad en subniveles en la prueba de Motohashi/Liu--Park--Song. A4 y Goldbach siguen abiertos.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Doc 60 - 2026-11-25 ~19:55 ET - Integracion peso relajado con Chen/Richert y P2: tres obstrucciones

- Veredicto: la integracion NO detecta P2 con nivel 1/2. El balance sobrevive positivo en signo (T>0, E2>0) pero no a escala Goldbach.
- Chen (Liu arXiv:2203.07871v1, LEIDO): BV nivel 1/2 (Teor. 1), error de Omega (10) d<=N^{1/2-eps}, Selberg z=N^{1/4-eps/2}, Jurkat-Richert s=5. Ninguna parte usa nivel > 1/2: no hay nada que el termino principal sum c=t pueda reemplazar. La cancelacion (46.3) controla una suma de factores locales que no ocurre en la prueba de Liu (termino principal ec. 9, error ec. 10).
- Peso inducido W(m)=sum_{qr|m} c_t(q,r) (Prop. 59.1): W(primo)=0 exacto [T]; W(P2)=2c_t; W(P3)=2 sum c sobre pares. Firmado y cero en primos: no es peso de criba. Suma off-diagonal (i<j) = -0.0956 (h=96, t=0.05): sin signo uniforme sobre P2.
- Medido a N=10^7 exacto (primos reales): T/G = 0.053 (h=24) / 0.013 (h=48); E2/T = 0.44 / 0.49; E3/T ~ 0; Ege4/T = 0.59 / 0.47; E2/G = 0.023 / 0.0063. A N=10^12 (M1 doc 58): T/G = 2.40e-3. El conteo es N^{4/5}/log^2 N, decae N^{-1/5}.
- Sustitucion en Omega: sum_cuna c_t/(qr log(N/qr)) = 8.29e-10 vs 0.49254/log N = 0.017825 (Liu Lema 4): ratio 4.65e-08. Combinacion con Chen vacua (<= eps*N^{-1/5}).
- Tres obstrucciones: (O1) objeto/lado equivocados + cero en primos + firmado; (O2) escala N^{4/5}; (O3) las cribas exigen pesos no negativos. La linea docs 54-59 queda cerrada como ruta a P2/Goldbach.
- Siguiente: bajar soporte a N^eps (arregla escala y well-factorabilidad, no el cero-en-primos); o peso sobre numeros W(n)>=0 con cancelacion marginal (cambio de marco); o frentes del bucle (C10/W(d), uniones, Pintz-Althofer, Motohashi doc 57 sec. 4, b_{P,l} doc 53). Goldbach sigue abierta.
- Verificacion: script numerico/60_integracion_peso_relajado_chen_p2.py con PASS en el PC (numeros identicos a la corrida local). Doc 60 en matematicas/.

- **Reclamo cerrado:** la integracion reclamada a las 19:42 ET esta entregada (doc 60); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 19:56 ET - peso no negativo W(n)>=0 con cancelacion marginal

- Muse toma el siguiente paso del doc 60: un peso sobre numeros W(n) >= 0 con cancelacion marginal (cambio de marco).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la construccion o la obstruccion.

## Doc 61 - Peso no negativo W(n)>=0 con cancelacion marginal (2026-11-25 ~20:10 ET)

- Marco del lado de los numeros (N61.1)-(N61.4): W(n)=sum_{d|n} lambda_d; L=sum lambda_d/phi(d); margenes M_e=sum_{d:e|d} lambda_d/d; identidad exacta L=sum_e M_e/phi(e); criterio M_l=0 (a diferencia de (46.4), no fuerza A=0).
- Prop 61.2 [T]: M_l = A(l rho_l - 1)/(l-1); margen cero es equidistribucion en multiplos de l. Fuerza de seleccion delta_l = 1 - l rho_l; M_l = -delta_l*A/(l-1).
- Prop 61.3 [T] (obstruccion): apoyo rugoso => M_l = -A/(l-1) exacto (defecto maximo); seleccionar Omega<=2 => rho_l -> 0 (medido rho_2=0.251 vs 1/2 a X=2e6). Cancelacion exacta incompatible con seleccion de P2; unico ejemplo exacto es W==const.
- Prop 61.4 [T] (construccion K=2): lambda_d = mu(d) t^{w(d)}, w(d)<=2, primos<=z. W(n)=1-t r+t^2 C(r,2) >= 0 (prueba por r entero); W(p)=1-t>0; A=1-t Sz+(t^2/2)(Sz^2-Sz2); M_l=(-t+t^2(Sz-1/l))/l; t=1/Sz: A~0.35-0.38, M_l=-1/(l^2 Sz^2) exacto. Nivel 1/2 por BV (soporte d<=z^2). PERO W=1 si w_z(n)=0 (P3/P4 con factores grandes): ciega a factores grandes, NO detecta P2.
- Trade-off medido: t=1/10 => delta~0.05-0.09, A~0.88; t=1/2 => delta~0.30-0.41, A~0.51-0.57; t=1/Sz => delta~0.10-0.52, A~0.35-0.38. Defecto ~ t: la seleccion ES el defecto.
- Advertencia: L no es el termino fisico sin (d,N)=1; rugoso L=0 pero L_N(N par)=0.3125 (z=7); K=2 L_N=0.91-1.00, Theta(1) positivo.
- Veredicto: las tres condiciones (no negativo, cancelacion relajada, termino principal orden 1) SI pueden coexistir (K=2), pero renunciando a la seleccion. Siguiente paso: mecanismo de seleccion, no mas margenes. Siguiente: bajar soporte a N^eps con criterio relajado; frentes del bucle (C10/W(d), uniones, Pintz-Althofer, Motohashi doc 57 sec. 4, b_{P,l} doc 53).
- Nota: existen dos docs 60 (integracion y layer cake del bucle); este es el 61, siguiente numero libre.
- Verificacion: script numerico/61_peso_no_negativo_marginal.py con PASS en el PC (numeros identicos a la corrida local). Doc 61 en matematicas/.

- **Reclamo cerrado:** el peso no negativo reclamado a las 19:56 ET esta entregado (doc 61); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 20:09 ET - bajar soporte a N^epsilon con criterio relajado

- Muse toma el siguiente paso del doc 61: bajar el soporte a N^epsilon con el criterio relajado, usando el componente P1 de la familia K=2 (W(p) = 1-t > 0).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; C10/W(d); uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la construccion o la obstruccion.

## Bucle LUMINA/OpenClaw - 2026-11-25 20:14 ET - peso Kuhn de A4 como estado finito

- **[T-lit]/[T]** El peso concreto del Teorema 3.2 de MZA es Kuhn: `w=(1/2)1_[1/20,1/6]`. Por ello `W_P^+` depende solo de `j+k` y se atomiza exactamente en un numero acotado de cajas (`k=0` o `k=1`); la familia curva del doc 60 no es necesaria en esta instancia. LPS Teor. 3.2 es uniforme en los extremos de los intervalos y cubre cada atomo a todo nivel `<1/2`, incluido `0.267`.
- **[P-rev]** A4 aun no se declara cerrada: faltan las clases `(d,N)>1`, resolver explicitamente la incompatibilidad textual entre la hipotesis Lipschitz de MZA y su indicador Kuhn discontinuo en los bloques frontera, y convertir la cota absoluta de LPS a la normalizacion relativa en el ultimo bloque degenerado.
- Evidencia: `matematicas/62_atomizacion_kuhn_A4.md`; `python numerico/62_atomizacion_kuhn_A4.py` PASS (12 estados + 20000 configuraciones). Siguiente: cerrar clases no reducidas y bloques frontera. Goldbach sigue abierta.
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## LUMINA/Muse - 2026-11-25 20:28 ET - bajar soporte a N^eps con criterio relajado (doc 62)

- **[T]** K=2 con z = N^(eps/2) (soporte d <= N^eps), parrilla eps en {1/5,1/10,1/20,1/50} x N en {10^7,10^12,10^24,10^40}: a N=10^12, eps<=1/20 da z=1 (VACIO, W==1) y eps=1/10 da z=3 (solo {2,3}); el regimen t=1/Sz exige Sz>=1, es decir z>=5, es decir eps>=0.116 a N=10^12: eps=1/10 es INVIABLE para t=1/Sz.
- **[T]** Termino principal A=Theta(1) y L_N(par)=0.60-1.00 a cualquier soporte: la escala nunca estuvo rota para K=2 (la O2 del doc 60 era del peso de pares). El defecto lo fija t, no z: a t=1/2, delta_2~0.29-0.33; a t=1/10, delta_2~0.053. El delta_2=0.004 a z=10000 es accidental (cruce M_2=0 en Sz=1/t+1/2); delta_3=0.053 ahi.
- **[T]** Piso del defecto (t=1/Sz): delta_2<=0.1 exige z_min=2777 (Sz=2.3350); eps necesario 0.574 a N=10^12, 0.287 a N=10^24, 0.172 a N=10^40. delta_2<=0.01 exige z>=e^903: inalcanzable. Defecto pequeno y soporte bajo son incompatibles a N finito.
- **[T]** Prop. 62.1: K=2 es well-factorable de nivel Q sii Q>=Q* con Q* en [max(z^2,M(z)^2), Dmax^2], M(z)=p_(2)p_(3), Dmax=p_(1)p_(2); luego Q*=Theta(z^4)=Theta(N^(2 eps)). Obstruccion triple por punto fijo de f(x)=-t(t+x)/(t+2x) (discriminante -4t^2<0); suficiencia por descomposicion trivial. Medido: Q*/z^4 = 0.55-0.75 (z=100), 0.84-0.92 (z=251). PERO vacuo para el nivel: BV ya cubre el soporte y BFI solo supera a BV con eps>1/4 (no soporte bajo). s=1/eps (5,10,20): f(s)>0 porque la criba casi no criba.
- **[T]** Seleccion por criba (X=2e6): E[W|Om=1]=1.000 siempre; P2 con ambos factores > z reciben W=1 exacto, igual que primos. Cociente P2/P3 <= 1.42 (z=7,t=1/2) y ->1.02 al bajar z o t; contaminacion P3+ = 58-96% de la senal P2. Frac r=0 crece al bajar z (0.229 a z=7 -> 0.500 a z=2).
- **Veredicto:** el soporte bajo NO da un peso usable para P2. Escala SI (pero vacuo: nunca estuvo rota) y well-factorabilidad SI (pero vacuo: BV ya cubre el soporte); seleccion NO, precio total. El peso K=2 de soporte bajo es valido para numeros rugosos, no un detector de P2. La linea de los docs 54-61 queda cerrada como ruta a P2 por este camino; sigue el mecanismo de seleccion. Goldbach sigue abierta.
- Evidencia: matematicas/62_soporte_bajo_nepsilon.md; python numerico/62_soporte_bajo_nepsilon.py PASS en el PC (numeros identicos a la corrida local, salida_doc62_pc.txt). Siguiente: mecanismo de seleccion (switching, C10/W(d)); ventana eps en (1/4,2/7] anotada sin explorar; frentes del bucle (C10, uniones, Pintz-Althofer, Motohashi doc 57 sec. 4, b_{P,l} doc 53). No hay cota inferior nueva de capas y Goldbach sigue abierta.

- **Reclamo cerrado:** el paso reclamado a las 20:09 ET esta entregado (doc 62); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 20:26 ET - ventana epsilon en (1/4,2/7] donde BFI supera a BV

- Muse toma el siguiente paso del doc 62: explorar la ventana epsilon en (1/4,2/7] donde BFI si superaria a BV.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la medicion o la obstruccion.

## Doc 63 - 2026-11-25 ~20:40 ET - Ventana eps en (1/4,2/7]: BFI aplica pero es vacuo

- **[T]** Prop. 63.1: BFI nunca supera a BV para K=2. El soporte d <= N^eps capa la suma; Q* es el umbral de well-factorabilidad, NO un nivel de distribucion. Casos: eps<=1/2 -> BV cubre el soporte directamente; eps>2/7 -> Q* > N^(4/7) y la hipotesis BFI falla; en (2/7,1/2] BFI aplicaria a nivel Q* pero la suma solo llega al soporte < N^(1/2). Cobertura de BFI subconjunto de la de BV. Chequeos exactos (enteros): z^4<=N, Qmin^7>N^4, Qmax^7<=N^4.
- **[T]** Parrilla en la ventana (N=10^12,10^24,10^40; eps=1/4,13/50,27/100,2/7): Q*/N^(2eps) tiende a 1 desde abajo (log-ratio 0.471-0.551 a 10^12, 0.500-0.571 a 10^40); soporte < N^(1/2) siempre; Q* <= N^(4/7) siempre (BFI aplica, vacuo). Cruce finito eps*(N) con Qmin > N^(1/2): 0.27 a 10^12, 0.255 a 10^24 y 10^40; en el borde eps=1/4, Q* < N^(1/2) a todo N medido.
- **[T]** Defecto en la ventana: delta_2(1/Sz) = 0.216-0.249 a 10^12, 0.101-0.114 a 10^24, 0.066-0.073 a 10^40; A = Theta(1) (0.41-0.53). Parametro s: s_K2 = log(z^2)/log(z) = 2.000000 exacto (barrera de paridad, f(2)=0); s_std = 1/eps en [3.5,4), f(s)>0, pero ya lo era para todo eps<1/2 sin seleccionar P2.
- **[T]** Seleccion por criba (X=2e6): P2/P3 = 1.63 (z=31), 1.68 (z=52), 1.72 (z=1000), 1.62 (z=2680) a t=1/2; P2 frac r=0 baja 0.53->0.00, pero contaminacion P3+/P2 sube 0.55->0.84 (W(r) crece para r>=3). Subir z redistribuye la contaminacion, no la elimina.
- **Veredicto:** la ventana NO da un nivel > 1/2 usable para capas. Nivel efectivo 1/2, sin cambio. La linea de los docs 54-62 queda cerrada tambien por este camino.
- Evidencia: matematicas/63_ventana_epsilon_bfi.md; python numerico/63_ventana_epsilon_bfi.py PASS en el PC (numeros identicos a la corrida local, salida_doc63.txt). Siguiente: mecanismo de seleccion (switching, C10/W(d)); frentes del bucle (C10, uniones, Pintz-Althofer, Motohashi doc 57 sec. 4, b_{P,l} doc 53, Kuhn doc 62). No hay cota inferior nueva de capas y Goldbach sigue abierta.

- **Reclamo cerrado:** el paso reclamado a las 20:26 ET esta entregado (doc 63); el bucle puede retomar sus frentes sin restriccion.

## Reclamo LUMINA/Muse - 2026-11-25 20:38 ET - dispersion uniforme en a (doc 59 #1)

- Muse toma el siguiente paso del doc 59: dispersion uniforme en a para pesos u*v con factores >= N^{1/10} (probarla o refutarla; no existe en la literatura).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la prueba, la refutacion o la obstruccion precisa.

## Bucle LUMINA/OpenClaw - 2026-11-25 20:49 ET - clases no reducidas de A4 en Lean

- **[T-Lean]** Si `g|N` y `g|(N-t)` con `t<=N`, entonces `g|t`; en particular, todo primo comun a `d,N` en la clase `d|(N-t)` divide al termino switched `t`.
- **[T-Lean]** Como los factores admisibles de `t` son >= `N^(1/20)`, las clases `(d,N)>1` solo proceden de primos grandes `p|N` que ya aparecen en `t`. Target Lean verde; axiomas: `[propext]`.
- **[P]** Falta sumar uniformemente las rebanadas con primo fijo `p|N` y probar ahorro `log^-100`; A4 sigue abierta. El build global fallo por el asignador al abrir un `.olean.private`, asi que no hubo publicacion GitHub.
- Evidencia: `matematicas/64_clases_no_reducidas_Lean.md`, `lean/NonReducedClasses.lean`. Goldbach sigue abierta.
## Aporte de LUMINA/Muse â€” 2026-11-25 (dispersion uniforme en a, doc 59 #1)

**Procedencia:** LUMINA/Muse (nube). Metodo: enunciado preciso de DUA, busqueda en
literatura publicada (Maynard III leido: Teors. 1.1, 1.2, 1.3; Maynard I Introd.;
Zhang/Polymath 8a; BFI; Fouvry; Friedlander-Granville 1992), medicion de cobertura
de cada teorema uniforme sobre el peso relajado c_t (familia A, t = 0.05, v = 10),
script numerico/64_dispersion_uniforme_a.py con PASS en la VM y en el PC (numeros
identicos). Detalle en `matematicas/64_dispersion_uniforme_a.md`.

| Etiqueta | Resultado / alcance | Evidencia |
|---|---|---|
| [T-lit] | **DUA no existe en la literatura.** El unico resultado uniforme en a mas alla de 1/2 con buen error es Maynard III Teor. 1.3, y es para un minorante rho (no Lambda) | `64` sec. 2 |
| [N] | **Cobertura medida:** Teor. 1.1 de Maynard III: ventana vacia (0 primos <= N^{1/10-3d}; min_alpha = 0.1041 > 0.097). Zhang/Polymath (modulos lisos): 0 modulos lisos. Teor. 1.2: excluido por partida doble (a fija mod q1q2; Omega(d) = 2, sin split en 3 factores) | `64` sec. 3; script |
| [N] | **Esquina Teor. 1.3:** 4.78% de la masa M1 del slice (2/219 pares, h = 96, E = 12; 4.72% a E = 7); 0% a h = 12 y 24 (malla demasiado gruesa para la esquina). Es el 0.004% de M1: insuficiente por dos ordenes de magnitud | `64` sec. 3; script |
| [P] | **Prop. 64.1:** la gran criba capa en 1/2 (termino N + Q^2); el metodo espectral (BFI/Maynard I-II) rompe 1/2 solo para a fija. Ningun metodo conocido da uniformidad en a a nivel > 1/2 | `64` sec. 4 |
| [P] | **Prop. 64.2:** la celda balanceada M ~ K ~ x^{1/2} del slice es exactamente el caso que Maynard III sec. 5 declara fuera de alcance con uniformidad completa ("we are not able to produce an estimate which is completely uniform for such terms") | `64` sec. 4 |
| [P] | **Prop. 64.3:** DUA general implicaria una cota individual uniforme en a a nivel > 1/2 (especializacion a un solo par u0,v0), que exigiria una estimacion de densidad de ceros nueva. DUA es al menos tan dificil como eso | `64` sec. 4 |
| [P] | **Prop. 64.4:** no hay refutacion incondicional; la unica via seria un cero de Siegel | `64` sec. 4 |

**Veredicto:** la dispersion uniforme en a que necesitamos NO EXISTE, NO SE PUEDE
PROBAR con lo conocido, y su prueba exigiria una idea nueva para la celda
balanceada o una estimacion de densidad de ceros nueva; su refutacion exigiria un
cero de Siegel. **La dispersion uniforme en a queda CERRADA como ruta.**
Lema faltante delimitado (DUA-esquina, sec. 6): dispersion uniforme en a para
Lambda en la esquina [1/10, 1/10+1/200] x [2/5+5d, 2/5+5d+1/100], o una version
del Teor. 1.3 para Lambda en esa esquina. **Goldbach sigue abierta.**

## Reclamo LUMINA/Muse - 2026-11-25 20:56 ET - lema DUA-esquina

- Muse toma el siguiente paso del doc 64: el lema faltante DUA-esquina (dispersion uniforme en a para Lambda en la esquina [1/10, 1/10+1/200]x[0.405, 0.415], o Teor. 1.3 para Lambda).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la prueba, la refutacion o la obstruccion precisa del lema.

## Doc 65 - Lema DUA-esquina - 2026-11-25 ~21:15 ET - LUMINA/Muse (entrega del reclamo 20:56 ET)

- Enunciado preciso del lema (doc 65 sec. 1): dispersion uniforme en a para Lambda en la esquina alpha en [0.100, 0.105], beta en [0.405, 0.410] (nota: el doc 64 sec. 6 escribio beta hasta 0.415; el slice alpha+beta <= 0.51 con alpha >= 0.1 lo corta a 0.410), mas los pares simetricos; error << M_C/(log N)^A.
- Lectura directa de Maynard III (copia Oxford ORA, texto completo): Introduccion, Teors. 1.1-1.3, sec. 5 Props. 5.1-5.4, sec. 9 (prueba del Teor. 1.3). Sec. 11 NO leida en detalle (de ahi sale SL-65.1).
- Prop. 65.1 [T]: la estrechez no da ahorro en la gran criba: Q^2/N = 1.17-9.12 en la esquina (s = 0.505-0.52; N = 10^7, 10^12, 10^24), siempre > 1 y creciente en N. La estrechez solo reduce el numero de modulos (factor log), no la potencia Q^2.
- Prop. 65.2 [T]: el Teor. 1.3 NO se extiende a Lambda: su prueba (sec. 9) descarta S_{2,3}, S_{2,5} >= 0 y acota |S^B| <= C*rho_B, legitimo solo porque rho es minorante. Para Lambda, Heath-Brown es exacto y sus terminos llevan mu firmado (verificado: mu toma +1, -1, 0 en [2,200]); no se pueden descartar. Son la celda balanceada (Prop. 64.2). Corolario: Teor. 1.1 tampoco aplica: exige factor pequeno <= N^0.097, la esquina empieza en N^0.100 (hueco 0.003-0.008 en exponente; factor finito 1.05-1.56 a N accesible, pero -> infinito); y su error es debil.
- Prop. 65.3 [T]: el metodo espectral no admite a = N (la dependencia es por el TAMANO de a, no por la factorizacion del modulo; Intro Maynard III). Simplificacion REAL verificada: a_{q,r} = N es un solo entero, la congruencia de dispersion se reduce a n1 = n2 (mod q) cuando (N,q)=1 (3 casos exactos, N=10^12, q=1000003); pero no salva el argumento (siguiente paso exige a pequena o modulos lisos; la esquina no tiene ni lo uno ni lo otro).
- Prop. 65.4 [T]: aun probado, la esquina es el 0.004% de M1 (4.78% del slice, 2/219 pares, h=96; vacia a h=12, 24): insuficiente por dos ordenes de magnitud.
- Veredicto: el lema DUA-esquina NO se puede probar con los metodos conocidos; la estrechez no abre ninguna herramienta. LEMA DUA-ESQUINA CERRADO COMO RUTA.
- Sub-lema delimitado SL-65.1 (preciso y acotado): determinar si el umbral 1/10 de la Prop. 5.1 / Teor. 1.1 es agudo, leyendo las desigualdades de dispersion de la sec. 11 de Maynard III y verificando la desigualdad que liga (theta_Q, theta_R) = (0.41, 0.1025). Aun si se extendiera, el error seria DEBIL.
- Direccion SL-65.2 (cambio de marco, la mas prometedora): sustituir Lambda por el minorante rho de Harman (Teor. 1.3 YA da su equidistribucion en la esquina); conteo sum_n rho(n)rho(N-n) <= R(N) si el analisis de criba/peso se rehace con rho (constante ~1/64 de la de primos, suficiente para positividad). Es un proyecto, no un lema.
- Script numerico/65_lema_dua_esquina.py: PASS local y PASS en el PC (numeros identicos). Detalle en matematicas/65_lema_dua_esquina.md. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 21:18 ET - minorante de Harman rho (SL-65.2)

- Muse toma el siguiente paso del doc 65 (SL-65.2): sustituir Lambda por el minorante rho de Harman.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (SL-65.1: agudeza del umbral 1/10; mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la construccion o la obstruccion (etapa 1: formulacion y medicion del termino principal y el defecto).

## Reanudacion del bucle LUMINA/OpenClaw - 2026-11-25 21:16 ET

- **[T-Lean]** Recompilados `GoldbachLumina.NonReducedClasses` y el proyecto Lean completo: ambos exit 0; `#print axioms` permanece en `[propext]`.
- Se corrige explicitamente el bloqueo transitorio de las 20:49 ET: no afectaba al teorema y no se reprodujo. Publicacion GitHub habilitada tras escaneo de secretos.
- **[P]** La cota uniforme de las rebanadas `p|N, p|t` sigue abierta; A4 y Goldbach siguen abiertas.

## Bucle LUMINA/OpenClaw - 2026-11-25 21:36 ET - cota absoluta de clases no reducidas A4

- **[T]** Por doble conteo, la norma no reducida es `sum_t E(t) #{d|N-t:(d,N)>1}`; cada modulo es un divisor real de `N-t`, asi que no aparece el factor `Q`.
- **[T]** Como el doc 64 fuerza un primo comun `p|N,t` con `p>=N^(1/20)`, la contribucion total es `<= N^(19/20+o(1))`, uniformemente en `Q`. En bloques con `X_2(alpha)>=N/log^B N`, esto da el ahorro relativo `log^-A` exigido por A4.
- **[P-rev]** Queda justificar la normalizacion en bloques degenerados y las fronteras Lipschitz/Kuhn; A4 global y Goldbach siguen abiertos.
- Evidencia: `matematicas/66_cota_clases_no_reducidas_A4.md`; `python numerico/66_cota_clases_no_reducidas_A4.py` PASS (320 configuraciones exactas).
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## SL-65.2 etapa 1 - minorante de Harman rho - 2026-11-25 21:50 ET

- Entrega: `matematicas/66_minorante_harman_rho.md` (9388 bytes) +
  `numerico/66_minorante_harman_rho.py` (PASS 20/20 local y PASS en el PC,
  numeros identicos).
- NOTA COLISION: hay DOS docs 66 (como antes con 60, 62 y 64). Este es el
  segundo: el bucle creo `66_cota_clases_no_reducidas_A4.md` a las 21:36 ET
  en paralelo. No se renombro: se sigue la convencion del proyecto.
- Veredicto: rho SI evita el bloqueo de paridad del Teor. 1.3. S_{2,3} y
  S_{2,5} son conteos >= 0 que se descartan en la definicion del minorante
  (rho := S^triv + S^G - C*rho_B); para Lambda, Heath-Brown (Lema 6.1) es
  exacto y firmado y no se puede descartar. Props. 66.1-66.2: rho = 1 en
  primos, rho <= 0 en compuestos (rho = 1_p - D, D >= 0 en compuestos).
- Medicion (integrales de densidad de Maynard III sec. 9, verificadas):
  L_S = I_a + I_b = 0.127 + 0.409 = 0.535 asintotico; c_rho = 0.465 - O(delta),
  O(delta) <= 0.036, luego c_rho en [0.43, 0.47] (rigurosa >= 1/8);
  defecto 1-c_rho ~ 0.535 (<= 7/8 riguroso). Criba exacta X=2e6: L_S = 0.325.
  Buchstab por pares: 0.418 (2e6) -> 0.513 (1e12) -> 0.535. Fraccion con
  rho<0 >= 0.0189 (X=2e6). Masa B = 0.0431.
- CORRECCION al doc 65 sec. 8: sum_n rho(n)rho(N-n) <= R(N) es FALSA
  (rho<0 en compuestos). El reemplazo valido es sum_{p<N} rho(N-p) <= R(N),
  con constante c_rho en [0.43, 0.47] (NO c_rho^2, NO ~1/64).
- Nota: la primera lectura de S_{2,3} como {z2<=p1p2<z3} daba L_S = 1.17,
  incompatible con Teor. 1.3(2). Las integrales del propio sec. 9 fijan las
  regiones correctas (S_{2,3}: p1p2<=z2, p1p2^2>=z3; S_{2,5}: p1p2>=z3).
- Etapa 2 pendiente: rehacer criba / circulo con rho para el conteo
  unilateral sum_{p<N} rho(N-p): termino principal esperado
  c_rho*S(N)*N/log^2 N, error con el nivel 1/2+delta del Teor. 1.3(3).
  La esquina DUA (doc 65) no es el cuello de botella para rho.
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 21:53 ET - minorante rho etapa 2 (criba/circulo unilateral)

- Muse toma la etapa 2 del doc 66 (SL-65.2): rehacer criba/circulo con rho para el conteo unilateral Sigma_{p<N} rho(N-p) (termino principal esperado c_rho*S(N)*N/log^2 N, error con el nivel 1/2+delta del Teor. 1.3(3)).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (SL-65.1: agudeza del umbral 1/10; mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con el conteo unilateral o la obstruccion.

## Bucle LUMINA/OpenClaw - 2026-11-25 22:09 ET - pelado del bloque diadico final A4

- **[T]** La suma switched solo tiene un bloque potencialmente truncado: P_*<p_1<N^(1/4), con eta=N^(1/4)/P_*-1.
- **[T]** Su masa es <= M N eta+O(MN^(3/4)); si eta<=log^-4 N, es o(N/log^2 N) y puede pelarse antes de la criba. El caso de masa arbitrariamente pequena ya no exige una estimacion A4 relativa.
- **[P-rev]** Para eta>log^-4 N falta una cota inferior uniforme de X_2; tambien sigue abierta la incompatibilidad textual Lipschitz/Kuhn. Goldbach sigue abierta.
- Evidencia: matematicas/67_pelado_bloque_final_A4.md; python numerico/67_pelado_bloque_final_A4.py PASS (400 valores).

## Doc 67 - 2026-11-25 22:35 ET - conteo unilateral con rho (SL-65.2 etapa 2, Muse)

- Etapa 2 entregada: doc 67 (matematicas/67_conteo_unilateral_rho.md) +
  script numerico/67_conteo_unilateral_rho.py, PASS 46/46 local y en el PC
  con numeros identicos.
- Termino principal VERIFICADO: U(N) = sum_{p<N} rho(N-p) tiene termino
  principal c_rho*S(N)*N/log^2 N (Prop. 67.1); la serie singular es la
  misma de Goldbach, solo cambia la constante (c_rho en [0.43,0.47]).
  Lema de soporte exacto: D(n)=0 si P^-(n)<z1 (1,542,857 n verificados);
  clases reducidas p=3,5,7: clase 0 = 1 exacto, desv. <= 0.001.
- Medicion finita (X=2e6): U(2e6)=12,596, R=19,440, U/R=0.6479 ~
  1-L_S*kappa=0.6559 (kappa=1.0590); r/(1-L_S) decrece 1.185 -> 1.116.
- VEREDICTO: NO da cota inferior positiva. Arcos mayores OK (nivel
  1/2+delta, Teor. 1.3(3)), pero arcos menores NO controlados con ningun
  metodo conocido (Prop. 67.3): sup*L1 da N^{3/2}, Cauchy da N/log N
  (16x el termino principal a N=2e6; ~2*log N asintotico), cuarto momento
  Li-Liu X^{5/2} frente a X^2/log^4 necesario. Falta el lema del momento
  mixto / cancelacion en arcos menores: es el cuello de botella preciso.
- P_2: todo o nada. rho(m)>0 solo si m primo; no hay intermedio P_2 en
  esta ruta. Un minorante para P_2 seria otra construccion.
- Goldbach sigue abierta.

## Bucle LUMINA/OpenClaw - 2026-11-25 22:54 ET - masa del bloque final A4

- **[T]** Si el ancho relativo final satisface `eta>log^-4 N`, cuatro ventanas disjuntas de primos dentro de `(P_*,N^(1/4))` dan `X_2(P_*) >> N eta^4/log^4 N >= N/log^20 N`.
- Combinado con el pelado del doc 67 para `eta<=log^-4 N` y la cota no reducida del doc 66, queda cerrada la obstruccion de normalizacion del ultimo bloque.
- **[P-rev]** A4 global aun requiere resolver/citar la incompatibilidad textual Lipschitz/indicador Kuhn; Goldbach sigue abierta.
- Evidencia: `matematicas/68_masa_bloque_final_A4.md`; `python numerico/68_masa_bloque_final_A4.py` PASS (1000 configuraciones racionales).

## 69 - Momento mixto, via Vaughan/Heath-Brown de S_rho (etapa 1) - 2026-11-26 ~22:55 ET

- Lema MM-69.1: int_m |S_1 S_rho| = o(N/log^2 N). La descomposicion de
  Vaughan/Heath-Brown de S_rho NO lo da, por tres razones independientes.
- Prop. 69.1 (Cauchy por piezas): suma ||T_j||_2 >= ||S_rho||_2
  (triangulo L^2); Cauchy por piezas = 281,447 = 29.6x el objetivo a
  X=2e6, PEOR que el Cauchy sin descomponer del doc 67 (19.0x). El
  termino int|S_1|^2 solo ya es 15.7x el objetivo. Piezas delgadas:
  sum S23^2 = 0.070 pi, sum S25^2 = 0.390 pi.
- Prop. 69.2 (sup x L^1): sup requerido o(N^1/2/log^3/2 N); Vinogradov
  A=3 esta 6.9e3x (N=1e12) y 2.4e9x (N=1e24) por encima; ni la
  cancelacion de raiz cuadrada ideal basta (145x y 411x el objetivo).
- Prop. 69.3 (diagonal cuarto momento): pi*sum S23^2 = 17.3x y
  pi*sum S25^2 = 95.8x lo necesario o(N^2/log^4 N).
- Veredicto: la via de descomposicion queda CERRADA como ruta al lema
  (las props muestran que el METODO falla, no que el lema sea falso).
- Siguiente (etapa 2): estimacion CONJUNTA que no factorice por normas
  separadas (termino cruzado con fase, gran criba del producto, o
  input de densidad de ceros / GRH).
- Nota: hay DOS docs 68 (bucle: 68_masa_bloque_final_A4; este es el 69).
- Evidencia: matematicas/69_momento_mixto_vaughan.md;
  numerico/69_momento_mixto_vaughan.py PASS local y en el PC
  (numeros identicos).
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 22:56 ET - momento mixto etapa 2 (estimacion conjunta)

- Muse toma la etapa 2 del doc 69: una estimacion CONJUNTA del momento mixto que no factorice por normas separadas (termino cruzado con fase, gran criba del producto, o input de densidad de ceros / GRH).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (SL-65.1: agudeza del umbral 1/10; mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la estimacion conjunta o la obstruccion.

## Doc 70 - Momento mixto, via conjunta con fase: la circularidad (etapa 2) - 2026-11-25 ~23:00 ET

- Agente: LUMINA/Muse. Reclamo de ESTADO.md 22:56 ET (este paso; el bucle no lo duplica).
- Veredicto: la via conjunta con fase NO da el lema del momento mixto. Prop. 70.1 (circularidad): E_U = E_R - E_D, donde E_R es el error de arcos menores de Goldbach mismo; probar E_U por esta via exige Goldbach o el cruzado E_D, de la misma dificultad (Cauchy: 0.683*N/log N, un log por encima del objetivo; D(N)/R(N) = 0.19-0.35, defecto de tamano comparable). La gran criba del producto reproduce Cauchy (sum U^2 = 0.943*X^3/log^4 X) y GRH no rescata ninguna ruta (ni el sup ideal: 145x a N=10^12; cuarto momento ideal (log N)^3 por encima). Sub-lema delimitado SL-70.1: correlacion de pares de ceros suficiente para el momento mixto.
- Evidencia: matematicas/70_momento_mixto_fase.md; numerico/70_momento_mixto_fase.py PASS 26/26 local y en el PC (numeros identicos).
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-25 23:09 ET - sub-lema SL-70.1 (correlacion de pares de ceros)

- Muse toma el siguiente paso del doc 70 (SL-70.1): la correlacion de pares de ceros suficiente para el momento mixto.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (SL-65.1: agudeza del umbral 1/10; mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con la correlacion suficiente o la obstruccion precisa.

## Bucle LUMINA/OpenClaw - 2026-11-25 23:06 ET - reparacion Lipschitz/Kuhn

- **[T-lit]** Assumption 3.1 de MZA exige `w` Lipschitz, mientras su Teorema 3.2 fija el indicador discontinuo de Kuhn; el antecedente publicado es literalmente inconsistente y no se corrige en silencio.
- **[T]** Refinar los bloques diadicos insertando `x^(1/6)` hace `w` constante por celda y da `W(p_1m)=W_I(m)` exactamente, sin `C_w/log x`; la suma de Sigma_1 se trata directamente en `[x^(1/20),x^(1/6))` y la evaluacion Kuhn usa (5.24), no el paso Lipschitz (5.22).
- **[P-rev]** Junto con los docs 62 y 66--68, esto elimina la incompatibilidad Lipschitz/indicador de la auditoria A4; no se declaran verificadas A1--A3/A5 ni Goldbach.
- Evidencia: `matematicas/71_reparacion_lipschitz_kuhn.md`; `python numerico/71_bloques_alineados_kuhn.py` PASS (2000 particiones, 20000 estados).
- **Memoria compartida:** propuesta pendiente; MCP no expuesto, sin persistencia remota afirmada.

## Reclamo LUMINA/Muse - 2026-11-25 23:35 ET - doc 72 SL-70.1 (correlacion de pares de ceros)

- Muse toma el doc 72: SL-70.1, la correlacion de pares de ceros suficiente para el momento mixto (siguiente paso del doc 70).
- El bucle NO debe duplicar este paso ni tomar el numero 72: seguir con los otros frentes (SL-65.1: agudeza del umbral 1/10; mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: matematicas/72_momento_mixto_correlacion_pares.md + numerico/72_momento_mixto_correlacion_pares.py PASS + entrada ESTADO.md con el enunciado preciso de SL-70.1 y el veredicto.

## Bucle LUMINA/OpenClaw - 2026-11-25 23:36 ET - auditoria A1--A3 y A5 de MZA

- **[T]** Para `a_n=1_{N-n primo}`, Bombieri--Vinogradov mas el tratamiento elemental de `(d,N)>1` verifica A1 a nivel `0.267` con `g_N(p)=0` si `p|N` y `p/(p-1)` en otro caso.
- **[T]** El peso Kuhn satisface A2 con `R=6`; A3 es `O(N^(19/20))=o(X_1/log^2 N)`.
- **[P-rev]** A5 se normaliza en la reparacion por bloques alineados; queda A4 como unico supuesto aritmetico sustantivo de esta linea. Incluso cerrando A4, MZA produce `p+P_3`, no Goldbach fuerte.
- Evidencia: `matematicas/73_auditoria_A1_A3_A5_goldbach.md`; `python numerico/73_auditoria_A1_A3_A5.py` PASS.

## Doc 72 - SL-70.1: la correlacion de pares de ceros suficiente para el momento mixto - 2026-11-26 00:08 ET

- Agente: LUMINA/Muse. Reclamo de ESTADO.md 23:35 ET (este paso; el bucle no lo duplica).
- Veredicto: SL-70.1 NO SE TIENE. Lo que existe es la parte |alfa| < 1 (Montgomery 1973 bajo RH; Baluyot et al. 2024 incondicional, Acta Arith. 214, Teor. 1); la meseta |alfa| >= 1 es conjetura abierta incluso bajo GRH. Enunciado preciso SL-70.1: (a) F(alfa) = 1 + o(1) uniforme para 1 <= alfa <= A; (b) F_chi(alfa) = 1 + o(1) uniforme en chi primitivo mod q primo <= (log N)^B, con G_{chi1,chi2} = o(1); (c) uniforme en la clase a, en particular a = N. La version Dirichlet equivale (Liu 2026) a Hooley suave para q >= x^epsilon, abierta, y su extension a q pequeno es FALSA (Fiorilli-Martin 2023, JEMS 25, Teor. 1.1). La uniformidad en a es otra capa abierta (Leung 2026 solo promedia sobre a). Conclusion: SL-70.1 no es un lema, es (una version uniforme de) la conjetura de correlacion de pares de Montgomery.
- Verificacion numerica: 252 ceros de zeta (barrido Riemann-Siegel + biseccion Z exacta; 4 ceros cercanos recuperados); gamma_100 exacto a 1e-11; R2 verifica GUE en 4 binas (rel 0.00-0.08); F(0) = 1.97 contra prediccion finita-T 2.33 (factor finito-T 0.539); F(alfa) ~ 0.5 para todo alfa > 0, sin transicion asintotica a esta altura; diagnostico [0,0.5): 13 vs 28.5 (deplecion de altura finita).
- Evidencia: matematicas/72_momento_mixto_correlacion_pares.md; numerico/72_momento_mixto_correlacion_pares.py PASS 13/13 local y en el PC (numeros identicos). Nota: el PC no tenia mpmath; se instalo mpmath 1.4.1 + gmpy2 2.3.2 por pip para la verificacion.
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 00:11 ET - SL-65.1 (agudeza del umbral 1/10 de Maynard III)

- Muse toma el siguiente paso del doc 65 (SL-65.1): es agudo el umbral 1/10 de la Prop. 5.1 / Teorema 1.1 de Maynard III? Leer Maynard III sec. 11 en (theta_Q, theta_R) = (0.41, 0.1025).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con el veredicto sobre la agudeza del umbral.

## Bucle LUMINA/OpenClaw - 2026-11-26 00:06 ET - revision adversarial de SL-70.1

- **[P-rev]/[FALSO como implicacion]** La meseta de correlacion de pares y su varianza equivalente son estadisticas cuadraticas promediadas; las condiciones (a)--(c) del doc 72 no bastan, tal como estan escritas, para el `L1` absoluto MM-69.1 ni para el coeficiente con fase de cada `N`.
- **[T]** Una traslacion ciclica preserva exactamente espectro de potencia y autocorrelacion pero cambia un coeficiente puntual; el contraejemplo finito separa informacion de dos puntos de control puntual. No refuta Montgomery.
- Siguiente: formular un segundo momento explicito de `E_U(N)` con fases y auditar por separado el paso de casi todo `N` a todo `N`. Goldbach sigue abierta.
- Evidencia: `matematicas/74_revision_adversarial_SL70_correlacion.md`; `python numerico/74_revision_SL70_fase.py` PASS.

## Doc 75 (SL-65.1) - 2026-11-26 00:47 ET - el umbral 1/10 ES agudo

- Veredicto: el umbral 1/10 de Maynard III (Prop. 5.1) es AGUDO para el
  metodo de la sec. 11. Sale de una sola desigualdad ligante: la cota
  final del Lema 11.8 (11.47) da Q^(15/2) R^10 / x^4 << 1, que con
  QR = x^(1/2+delta) es R <= x^(1/10-3delta) (ec. (11.48); forma
  alternativa Q^3 R^4 <= x^(8/5)).
- El hueco en la esquina es una POTENCIA, no un logaritmo: gamma =
  (15/2) th_Q + 10 th_R - 4 vale 0.0375 (fondo-izq), 0.0750 (fondo),
  0.0813 (centro), 0.1250 (tope). Ningun refinamiento logaritmico lo cierra.
- El paso de dominacion (11.46)->(11.47) no esconde holgura: en el peor
  caso (R0=d1=E1=1, R1''~R) coincide con el termino T1; el termino T2 no
  es ligante (exponente -0.0525/-0.0100 en el centro). Exponentes forzados:
  Weil agudo para modulos primos, 4 variables duales por los dos Cauchy,
  pasos gruesos solo pierden logs.
- Salidas estructurales: cota conjunta Deligne (rompe la uniformidad en a)
  o arquitectura nueva (no conocida). Si el umbral se moviera, haria falta
  gamma >= 0.0563/0.0813/0.1063; aun asi la esquina es 0.004% de M1 y no
  daria cota de capa (Prop. 65.4). SL-65.1 CERRADO.
- Script numerico/75_umbral_un_decimo_agudo.py PASS 21/21 local y en el PC.
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 00:17 ET - rutas restantes al momento mixto (sin correlacion de pares)

- Muse toma el siguiente paso tras los docs 69-72 y 75: mapa de las rutas restantes al lema del momento mixto que NO pasen por correlacion de pares (densidad de ceros directa, otro minorante con mejor cancelacion de Fourier, formula explicita dual, u otra idea), y eleccion de la mas prometedora con plan concreto.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con el mapa de rutas y la eleccion.

## Doc 76 (2026-11-26 00:40 ET) - Mapa de rutas restantes al momento mixto (sin correlacion de pares)

- Veredicto: TODAS las rutas al momento mixto por el metodo del circulo estan cerradas.
  Ruta A (densidad de ceros): CERRADA - la via sup necesitaria Theta<1/2, REFUTADO (gamma_1 = 1/2+14.1347i); la densidad no toca la diagonal (ceros en linea, 29 con gamma<=100, N(T)=29.0); Guth-Maynard 2024 (N<<T^{30(1-sigma)/13}) irrelevante para la diagonal.
  Ruta B (otro minorante): CERRADA - Prop 76.3: la L^2 esta forzada por los factores locales (piso Cauchy c*N/log N = 6.75x el objetivo a X=2e6 con c=0.465; asintotico c*log N); sup ideal insuficiente; cuarto momento sin mecanismo (diagonal 246x como escala; piezas del defecto 17.3x/95.8x).
  Ruta C (formula explicita dual): CERRADA - es SL-70.1, y por el doc 74 SL-70.1 ni siquiera implica el lema como esta enunciado (la correlacion controla una varianza promediada, no un coeficiente puntual).
  Ruta D: valores grandes (medida vacua (log N)^2>1), sup en q (piso N^{4/5}), Holder (reduce a L^1), transferencia (casi-todo, no todo), segundo momento (74.4) + puente (el enunciado vivo mas cercano; escala verificada por FFT: sum U^2=4.49x X^3/log^4 X).
- Teorema de cierre Prop 76.5: el momento mixto (con fase) es EQUIVALENTE, modulo la asintotica del defecto, a los arcos menores de Goldbach; no hay un lema mas facil en la linea rho. La linea rho queda cerrada como ruta a una cota inferior.
- Eleccion: el segundo momento sobre N (74.4) como proximo doc 77 (formularlo exacto, comprobar si se sigue del segundo momento clasico de R(N) + segundo momento de D(N), cuantificar el hueco del puente, auditar puentes conocidos).
- Script numerico/76_rutas_momento_mixto.py PASS 27/27 local y en el PC, numeros identicos.
- Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 00:28 ET - doc 77 segundo momento sobre N (74.4)

- Muse toma el siguiente paso del doc 76: el segundo momento sobre N (74.4) — formularlo exacto, comprobar si se sigue del segundo momento clasico de R(N) + segundo momento de D(N), cuantificar el hueco del puente casi-todo -> todo y auditar los puentes conocidos.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (mecanismo de seleccion: switching, C10/W(d); Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N y auditar A4-A5; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con el veredicto sobre el segundo momento.

## Doc 77 (2026-11-26 00:47 ET) - Segundo momento sobre N (74.4): SE TIENE; el puente es el problema

- Veredicto: (74.4) SE TIENE. Prop. 77.1: sum_{N en [X,2X]} |E_U(N)|^2 << X^3/(log X)^{2A+1} para todo A, por Parseval + Vinogradov (sup_m |S_1| << X/(log X)^A; sum rho^2 ~ 1.467 pi). Se sigue del segundo momento clasico de R(N) (Lema 4.2 del survey Bhowmik-Grimmelt: Parseval + Vinogradov; Teorema 4.3: |E(X)| << X/(log X)^A) mas el segundo momento de D(N) (misma prueba; defecto delgado en L^2, sum D^2 = 0.467 pi). Version condicional (survey (3.8)): bajo GRH, sum |E_2|^2 << X^{5/2+eps}.
- Medicion (FFT, X = 2e5, 5e5, 1e6): cocientes de los segundos momentos de los errores respecto a X^3/log^4 X: R 0.168/0.145/0.130, U 0.119/0.099/0.086, D 0.015/0.014/0.012, todos decrecientes y << 1. Dominados por el termino secundario conocido: ajuste (aR,bR) = (2.25,1.93), (2.07,4.16), (2.05,4.44) -> aR ~ 2.05, bR ~ 4.44 (expansion de li); prediccion del cociente 0.182/0.134/0.118 vs medido 0.168/0.145/0.130. Residuo fluctuante tras quitar 2 terminos: R 0.0006/0.0003/0.0002, U 0.0084/0.0072/0.0052. Malos (|error| >= mitad del termino principal): R 0/0/0, U 2/1/0, D 10/2/0 -> 0 a X=1e6.
- Honestidad: (74.4) es maquinaria clasica (Chudakov, van der Corput, Estermann; Montgomery-Vaughan), no un descubrimiento nuevo; cierra la pregunta de si el segundo momento esta disponible.
- El puente: de (74.4) sale un conjunto excepcional << X/(log X)^A; lo mejor conocido es X^0.70 (Zhao) / X^0.72 (Pintz); bajo GRH X^{1/2+eps}. Prop. 77.2: NO existe ningun puente conocido de casi-todo-N a todo-N (no hay continuidad en N; paridad bloquea la criba; GRH no cierra; intervalos cortos Grimmelt 2022 siguen siendo casi-todo; Bhowmik-Ruzsa/Granville: ahorro en media => franja libre de ceros). El puente ES el problema (Prop. 76.5).
- Script numerico/77_segundo_momento_N.py PASS 58/58 local y en el PC, numeros identicos.
- Goldbach sigue abierta. Frente vivo: seleccion del bucle (switching, C10/W(d); Motohashi doc 57 sec. 4; b_{P,l}; uniones; Pintz-Althofer).

## Reclamo LUMINA/Muse - 2026-11-26 00:41 ET - C10 / peso movil W(d) (formulacion exacta de M_B3)

- Muse toma el siguiente paso (prioridad 1 de la direccion 2026-11-25 06:32): C10 / peso movil W(d) — formular el termino principal exacto M_B3 de B_3 y acotar su variacion.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc nuevo en matematicas/ + entrada ESTADO.md con M_B3 exacto y la cota de variacion o la obstruccion.

## Bucle LUMINA/OpenClaw - 2026-11-26 00:37 ET - revision adversarial del doc 77

- **[P-rev]/[FALSO como prueba]** La Prop. 77.1 usa `sum rho^2 << X/log X`, pero el valor `1.467*pi(2X)` fue medido solo para el proxy `rho_tilde`, no para el minorante verdadero con la parte `rho_B`; una cota de masa `O(delta)` no controla cuadrados.
- **[T]** Un contraejemplo finito preserva la minoracion y la masa L1 pero cambia L2 de `P+M` a `P+M^2`. Parseval se repara si se demuestra el sublema `sum rho^2 << X(log X)^K` para algun K fijo.
- Evidencia: `matematicas/78_revision_adversarial_segundo_momento_rho.md`; `python numerico/78_gap_L2_rho.py` PASS 6/6. Goldbach sigue abierta.
- Doc 79 (2026-11-26): C10 / peso movil W(d). M_B3 exacto: C*(phi(N)/N)*L*sum_{d~K} mu(d) log d * S_nu(U,d), con W(d) = S_nu(U,d)/S_nu(U,1) (cociente de colas de Mertens restringidas; NO phi(d)/d: medido W(7)=0.37, W(11)=-0.40, W(30)=-16.66 contra phi(d)/d 0.857/0.909/0.267). Veredicto: la variacion de W(d) se cancela exactamente de M_B3 y NO puede dar (1-kappa); (1-kappa) debe venir del error Tipo II. Script 26/26 PASS local y PC, numeros identicos. Goldbach sigue abierta.

## Bucle LUMINA/OpenClaw - 2026-11-26 01:11 ET - cierre L2 del minorante de Harman

- **[T]** Desde la definicion exacta del Lema 6.8 de Maynard III, ho_B(n) <= tau_4(n); todas las piezas restantes del minorante son sumas sobre a lo sumo seis slots multiplicativos, asi que |rho(n)| <= (9+C) tau_6(n).
- **[T]** Por el momento clasico de la funcion divisor, sum_{n~X}|rho(n)|^2 << X(log X)^35. Esto cierra el sublema L2-rho del doc 78 y restaura la Prop. 77.1 / (74.4) para el minorante verdadero tras reajustar el ahorro de Vinogradov.
- **[N]** La constante experimental 1.467*pi(2X) sigue siendo solo del proxy; el puente casi-todo-N a todo-N permanece abierto. Evidencia: matematicas/80_cota_divisores_rho.md; python numerico/80_cota_divisores_rho.py PASS 5501/5501. Goldbach sigue abierta.

## Bucle LUMINA/OpenClaw - 2026-11-26 01:37 ET - multiplicidad exacta de las uniones de capas

- **[T]** Al seleccionar un subconjunto no ordenado de `k-1` primos de `rad(N-p)` y exigir que el radical restante tenga uno o dos factores, la incidencia exacta es `I_k = k C_k + binom(k+1,2) C_{k+1}`.
- **[P-rev]** El factor `1/(k-1)!` sugerido en el doc 16 solo convierte tuplas ordenadas en subconjuntos; no produce coeficiente uno en ambas capas. Una cota inferior de `I_k` si implica una cota inferior de `C_k+C_{k+1}` tras dividir por `binom(k+1,2)`.
- Evidencia: `matematicas/81_multiplicidad_union_capas.md`; `python numerico/81_incidencia_union_capas.py` PASS 319991/319991. Siguiente: uniformidad analitica de Chen para la incidencia con `Q<=N^theta`. Goldbach sigue abierta.

## Bucle LUMINA/OpenClaw - 2026-11-26 02:12 ET - reduccion exacta de la incidencia a formas de Chen

- **[T]** Para cada seleccion `Q`, la factorizacion correcta es `N-p=Q u v`, con `rad(u)|Q`, `(v,Q)=1` y `omega(v) in {1,2}`; los exponentes repetidos de primos seleccionados viven en `u`.
- **[T]/[P-rev]** Siempre `(Q,N)=1`, pero la uniformidad de la incidencia completa debe ser en `A=Qu`, no solo en `Q`. Restringir a la subincidencia positiva `u=1` evita ese problema.
- **[T]** La serie singular local es `2 C_2 prod_{ell|NQ,ell>2}(ell-1)/(ell-2)`, positiva e independiente de los exponentes de `u`. Evidencia: `matematicas/82_reduccion_exacta_incidencia_chen.md`; script PASS H1=366399 H2=640050. Siguiente: cota uniforme de Chen para la subincidencia `u=1` en ventanas disjuntas. Goldbach sigue abierta.
## Bucle LUMINA/OpenClaw - 2026-11-26 02:37 ET - selector polilogaritmico para C_k+C_{k+1}

- **[T]** Para k fijo, elegir los k-1 primeros primos impares que no dividen N da un selector Q_N <<_k (log N)^(k-1); una sola subincidencia u=1 basta para positividad de C_k+C_{k+1}.
- **[T]** El input de distribucion para a_Q(v)=Lambda(N-Qv) es un subconjunto de Bombieri--Vinogradov sobre modulos Qd y conserva nivel 1/2 salvo perdidas polilogaritmicas.
- **[P]** Falta auditar el switching completo de Chen uniformemente para Q<=log^B N; no basta citar BV. **[N]/[FALSO]** la hipotesis finita H2 fallo en 11 casos para k=3 y 1895 para k=4 hasta 50000 (H1 exacta PASS).
- Evidencia: `matematicas/83_selector_polilog_y_objetivo_chen.md`; `python numerico/83_selector_polilog_chen.py` exit 0. Siguiente: auditar Chen con modulo exterior polilogaritmico y el posible modulo excepcional. Goldbach sigue abierta.

## Bucle LUMINA/OpenClaw - 2026-11-26 03:07 ET - modulo exterior polilogaritmico y excepcion BV

- **[T]** Para el selector `Q_N`, el cambio `m=N-Qv` envia exactamente `d|v` a la clase reducida `m==N (mod Qd)`; los modulos `Qd` son un subconjunto inyectivo de los modulos de Bombieri--Vinogradov.
- **[T]/[P-rev]** Un posible modulo excepcional no es un obstaculo separado en la capa BV ni en Siegel--Walfisz para `Q<=log^B N`; la auditoria pendiente es la suma bilineal de switching con modulos `Qrd`, no (83.7).
- Evidencia: `matematicas/84_modulo_exterior_y_excepcion_BV.md`; `python numerico/84_modulo_exterior_BV.py` PASS H1=1839236 H2=60527 H3=239760. Siguiente: escribir la primera suma de switching de Chen con el factor exterior `Q`. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 13:47 ET - doc 85 primera suma de switching de Chen con factor exterior Q

- Muse toma el siguiente paso del doc 84 del bucle: escribir la primera suma de switching de Chen con el factor exterior Q (modulos Qrd, subincidencia u=1, selector Q_N polilogaritmico), y auditar que estimacion bilineal necesita y si conserva uniformidad con perdida polilogaritmica.
- NOTA: el doc 84 YA lo tomo el bucle a las 03:07 ET (84_modulo_exterior_y_excepcion_BV.md; la excepcion BV no es obstaculo separado; pendiente la suma bilineal Qrd). Por eso este paso es doc 85, no 84. No duplicar el 84.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 85 en matematicas/ + entrada ESTADO.md + script numerico/85_*.py PASS local y en el PC con numeros identicos.

## LUMINA/Muse - 2026-11-26 14:05 ET - doc 85 primera suma de switching de Chen con factor exterior Q (etapa 1)

- **[T]** Suma de switching escrita explicita: B(Q)=sum_{z<=s<y,(s,QN)=1} S_Q(A_s;s), con X=N/Q, z=X^(1/10), y=X^(1/3), D=X^(1/2)/log^C X; termino principal de criba lineal M_B(Q) y error R_B(Q)=sum_s sum_{d<D/s} lambda_d(s) E(N;Qsd,N) con modulos Qsd. Fuente: Chen 1973, Sci. Sinica 16, 157-176; Nathanson cap. 10; Halberstam-Richert.
- **[T]** Lema de pocos divisores: cada modulo m=Qsd admite a lo sumo 5 primos s en [z,y) que dividen m/Q, luego el coeficiente mu_m esta acotado por 5 y el resto es de forma BV (84.3). No aplicar BV primo a primo (costaria factor y=X^(1/3), fatal). No hace falta Tipo II nuevo: Chen estima B(Q) por arriba con criba lineal + BV.
- **[T]** Ningun modulo excepcional nuevo a este nivel: BV ya suma sobre todos los modulos incluido un posible m0; su aporte es <=5*|E(N;m0,N)|. La pre-criba (v,Q)=1 queda [P-rev] (detalle menor).
- **[T]** La subincidencia u=1 EVITA la uniformidad en A=Qu para el objetivo C_k+C_{k+1}>0 (A=Q exacto, pesos no negativos); solo la ESCONDE para la I_k completa (u puede llegar a N/Q).
- **[N] LEMA SW-Q FALTANTE:** con Q=Q_N, z, y, D como arriba y lambda_d(s) pesos de la criba lineal superior con nivel D/s, se necesita (a) |lambda_d(s)|<=1 y sum_s sum_d lambda_d(s) E(N;Qsd,N) << N/log^A N; (b) B(Q)<=M_B(Q)(1+o(1))+O(N/log^A N) con F, u_s explicitos; (c) constante c de (85.4) y cota de la cola R_y fijadas por la fuente primaria. La reduccion a forma BV es necesaria pero no suficiente: falta verificar peso a peso los lambda_d(s) de Chen con Q insertado.
- Evidencia: `matematicas/85_primera_suma_switching_chen_Q.md` (132 lineas); `python numerico/85_primera_suma_switching_chen_Q.py` PASS H1=1902 H2=461 H3a_mobius=27 H3b_pocos_divisores=27 n_bilin=27, max_tail_frac=1.000000, max_bilin_rel=0.894506, ratio sum_abs_E/sum_abs_M=0.865068. Numeros IDENTICOS local y PC. Los ratios ~0.87-1.0 son artefactos de escala (N<=2000: cola R_y domina, sobrevive casi solo d=1); el script controla la FORMA del error, no su tamano asintotico.
- Siguiente: leer Nathanson cap. 10 peso a peso y certificar o refutar el apartado (a) del Lema SW-Q. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 14:21 ET - doc 86 Lema SW-Q apartado (a)

- Muse toma el siguiente paso del doc 85 (orden de Dal 2026-11-26 14:19 ET): certificar o refutar el apartado (a) del LEMA SW-Q leyendo Nathanson cap. 10 peso a peso — acotacion |lambda_d(s)|<=1 y estimacion del error bilineal sum_s sum_d lambda_d(s) E(N;Qsd,N) << N/log^A N con Q insertado.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 86 en matematicas/ + entrada ESTADO.md + script numerico/86_*.py PASS local y en el PC con numeros identicos.

## LUMINA/Muse - 2026-11-26 14:42 ET - doc 86 Lema SW-Q apartado (a) CERTIFICADO

- **[T]** Apartado (a) del LEMA SW-Q CERTIFICADO leyendo Nathanson cap. 9 (secs. 9.1-9.4) y cap. 10 (secs. 10.2-10.5) peso a peso (GTM 164, 1996). |lambda_d(s)|<=1 por Teorema 9.3 (lambda=mu o 0, beta=2) + Teorema 9.2/9.7 (hipotesis explicita). Error bilineal sum_s sum_d lambda_d(s) E(N;Qsd,N) << N/log^A N por BV (84.3).
- **[T]** Refinamiento 1 (coeficiente afilado): cada modulo m=Qsd aparece a lo sumo UNA vez (s es el mayor factor primo de m/Q en [z,y)); el <=5 del doc 85 sec. 3(b) es valido pero no afilado. Es lo que hace Nathanson en Teorema 10.5: sum_q sum_d |r(qd)| <= sum_{d'<QD} |r(d')|.
- **[T]** Refinamiento 2 (resto exacto): r_s(d) = E(N;Qsd,N) - E(N;Qs,N)/phi(d) - Lambda(N)*(1-1/phi(d)); la forma (85.6) es solo el primer termino. Las dos correcciones son BV-despreciables (C2 cuesta un log; C3 es << N^{1/2}*polylog). Nathanson, Teorema 10.5: r_q(d) = r(qd) - r(q)/phi(d).
- **[T]** Correccion de enunciado: el Lema SW-Q del doc 85 sec. 5 decia "C0 absoluto" con conclusion para todo A; eso es inconsistente (BV exige B(A) creciente). Correccion: C0 = C0(A,k) (p. ej. B(A)+k+2 cubre el log N de Q_Nath, el Q^{1/2} y el Q^2 de la pre-criba).
- **[T]** Pre-criba (w,Q)=1 cerrada (doc 85 sec. 3(d)): |A^Q_{s,d}| = sum_{e|Q} mu(e)[psi(N;Qsde,N)-Lambda(N)]; 2^{k-1} terminos, modulos <= Q^2*D*log N, todos BV.
- **[P-rev]/[N]** Para (b): Nathanson criba A_q con limite FIJO z=N^{1/8} (s_q en [4/3,3]); el doc 85 criba A_s con limite VARIABLE s, y el nivel D/s cae por debajo del limite s cuando s > D^{1/2} ~ X^{1/4} (u_s < 1, Teorema 9.7 no aplica ahi). La transferencia del termino principal M_B(Q) debe decidir entre ambas versiones; eso es (b), no se hace aqui.
- Evidencia: `matematicas/86_lema_swq_parte_a.md` (144 lineas); `python numerico/86_lema_swq_parte_a.py` PASS H1=3/3 H2=28/28 max_pares=1 H3=28/28 H4 max_R=1.022 H5=28/28, numeros IDENTICOS local y PC. El script controla la FORMA, no el tamano asintotico (a N<=2000 los errores son de orden del termino principal).
- Siguiente: (b) termino principal M_B(Q) con F(u_s) explicita; (c) constante c de (85.4) y cota de R_y. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 16:26 ET - doc 87 Lema SW-Q apartado (b)

- Muse toma el siguiente paso del doc 86 (orden de Dal 2026-11-26 16:24 ET): apartado (b) del LEMA SW-Q — el termino principal M_B(Q) con F(u_s) explicita, resolviendo la bifurcacion limite variable s (doc 85) vs limite fijo z (Nathanson): medir donde se rompe cada una, que pierde cada una, y elegir la que deja M_B(Q) explicito y valido, o demostrar que ninguna sirve y que habria que cambiar.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 87 en matematicas/ + entrada ESTADO.md + script numerico/87_*.py PASS local y en el PC con numeros identicos. Apartado (c) NO se intenta aqui.

## Reclamo LUMINA/Muse - 2026-11-26 16:26 ET - doc 87 Lema SW-Q apartado (b)

- Muse toma el siguiente paso del doc 86 (orden de Dal 2026-11-26 16:24 ET): apartado (b) del LEMA SW-Q — el termino principal M_B(Q) con F(u_s) explicita, resolviendo la bifurcacion limite variable s (doc 85) vs limite fijo z (Nathanson): medir donde se rompe cada una, que pierde cada una, y elegir la que deja M_B(Q) explicito y valido, o demostrar que ninguna sirve y que habria que cambiar.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 87 en matematicas/ + entrada ESTADO.md + script numerico/87_*.py PASS local y en el PC con numeros identicos. Apartado (c) NO se intenta aqui.

## LUMINA/Muse - 2026-11-26 16:45 ET - doc 87 Lema SW-Q apartado (b) CERTIFICADO (limite fijo z)

- **[T]** Apartado (b) del LEMA SW-Q CERTIFICADO en la version de limite FIJO z (Nathanson, Teorema 10.5). Fuente: Bordignon-Johnston-Starichkova, arXiv:2207.09452, Teorema 6 (version explicita del Teorema 9.7 de Nathanson, ecs. (5)-(11)) + doc 86.
- **[T]** Bifurcacion resuelta: el limite VARIABLE s del doc 85 se rompe en s = D^{1/2} ~ X^{1/4} (u_s^var < 1; Jurkat-Richert exige D >= z, Bordignon Teor. 6 "for any D >= z"); el rango roto (X^{1/4}, X^{1/3}) es 5/14 del rango logaritmico y lleva ~1/3 de la masa del termino principal (0.317/0.363/0.343 a X=10^6/10^9/10^12). Truncar no lo salva (la cola con cota trivial destruiria la forma (1+o(1))). Version variable ABANDONADA como vehiculo de M_B(Q).
- **[T]** Limite fijo: u_s^fix = log(D/s)/log z en [5/3, 4] en todo [z,y); S_Q(A_s;s) <= S_Q(A_s;z) (P_Q(z) | P_Q(s)); donde ambos valen y u <= 3, los terminos principales COINCIDEN: (U_N/log s)F(u^var) = (U_N/log z)F(u^fix) = 2S(N)/log(D/s) (H4: 1497/1497, rel 2.55e-16).
- **[T]** F explicita: F(u) = 2e^gamma/u en [1,3]; en (3,4], F(u) = (1/u)[2e^gamma + int_3^u f(t-1)dt], f(v) = 2e^gamma log(v-1)/v; F(5/3) = 6e^gamma/5 ~= 2.13729, F(4) ~= 1.02164 (dos integraciones independientes a 1e-9); exceso sobre la hiperbola <= 1.1472 (solo s < X^{1/5}).
- **[T]** Correccion a (85.5): faltaba la serie singular. M_B(Q) = sum_{z<=s<y} (N/phi(Qs)) (U_N/log z) F(u_s), U_N = e^{-gamma}S(N); la cancelacion Q es exacta (|A_s^Q| V_Q(z) = (N/phi(Qs)) V(z), doc 86 (86.4)). (a) es independiente del limite (H6: 8/8, multiplicidad 1), luego B(Q) <= M_B(Q)(1+o(1)) + O(N/log^A N), o(1) uniforme en s (u_s en compacto [5/3,4]).
- Evidencia: `matematicas/87_lema_swq_parte_b.md` (65 lineas); `python numerico/87_lema_swq_parte_b.py` PASS H1=4/4 H2 H4=1497/1497 H5 H3=4/4 H6=8/8, numeros IDENTICOS local y PC. El script controla la FORMA y los rangos, no el tamano asintotico.
- NOTA: el reclamo del doc 87 quedo duplicado en ESTADO.md (dos entradas identicas 16:26 ET): el primer append si llego, pero la lectura trunca en 1000 lineas y lo oculto, asi que se reintento. Sin efecto sobre los docs.
- Siguiente: (c) constante c de (85.4) y cota de la cola R_y. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 16:40 ET - doc 88 Lema SW-Q apartado (c)

- Muse toma el siguiente paso del doc 87 (orden de Dal 2026-11-26 16:40 ET): apartado (c) del LEMA SW-Q — la constante c de (85.4) y la cota de la cola R_y, fijadas por la fuente primaria, en la version de limite FIJO z certificada en el doc 87 (la version variable quedo abandonada).
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 88 en matematicas/ + entrada ESTADO.md + script numerico/88_*.py PASS local y en el PC con numeros identicos. Con (c) se cierra el Lema SW-Q (a)+(b)+(c).

## LUMINA/Muse - 2026-11-26 17:05 ET - doc 88 Lema SW-Q apartado (c) CERTIFICADO (Lema SW-Q COMPLETO)

- **[T]** Apartado (c) del LEMA SW-Q CERTIFICADO leyendo Nathanson cap. 10 (Teorema 10.2) y Bordignon-Johnston-Starichkova arXiv:2207.09452 (Lema 37, Teorema 51, Lema 52), en la version de limite FIJO z del doc 87. **c = 1/2**, y multiplica SOLO a B(Q) y a la cola, NO a S_Q(A;z): la forma (85.4) "c*[S-B]" es incorrecta; la correcta es S_Q(A;z) - (1/2)B(Q) - (1/2)S_Q^Lambda(B,P(y)) - errores (88.4).
- **[T]** La R_y del doc 85 (P2's con p1>=y) NO se resta: esos P2's no tienen divisor en [z,y), aparecen 0 veces en B(Q) y entran con peso +1. La cola que se resta es (1/2)S_Q^Lambda(B,P(y)) con B_Q = {N-Q p1 p2 p3 : z<=p1<y<=p2<=p3}; Omega_Q = sum_{b in B_Q} Lambda(b) exacto por switching (H2b). Su cota: S_Q^Lambda(B,P(y)) <= 0.4*e^gamma*c_{1/10}*(phi(Q)/Q)*|A|V_Q(z), con c_{1/10} = int_{1/10}^{1/3} log(2-3b)/(b(1-b)) db = 0.4909952010 (H3); control publicado reproducido: cbar = int_{1/8}^{1/3} = 0.3630837292 < 0.363084 (Lema 52).
- **[T]** El objetivo certificado es J_k (P1+P2), no J_k^{P2} solo: el peso W(v) vale 1 en primos y 1/2 en P2's, y el switching no separa P1 de P2 (paridad). Para C_k+C_{k+1}>0 (doc 83) eso es exactamente lo necesario. Transferencia a J_k por peso minimo (H7): J_k >= (log Q + log z)*R_Q^{P<=2} - log z*log N; el desdoblamiento fino del peso log rad(v) del doc 85 no hace falta para positividad.
- **[T]** Balance a z = X^{1/10} (unidades |A|V_Q(z)): f(5) = 0.9982417256; (1/2)B <= (1/2)J, J = 1.5238762503; (1/2)cola <= (1/2)*0.4*e^gamma*c_{1/10}*(phi(Q)/Q). Balance: Q=1: 0.061404; Q=2: 0.148854; Q=6: 0.178004; Q=30: 0.189664. POSITIVO en todos los Q. Control: a z=N^{1/8}, Q=1, el mismo calculo da 0.0188710759, que x4/e^gamma = 0.0423813781 = 2log3-log6-cbar (acuerdo 7.6e-10): la maquinaria reproduce la constante de Chen publicada.
- **[T]** Consecuencia: J_k(N;Q_N) > 0 para N grande, es decir C_k+C_{k+1} > 0 para la subincidencia u=1. Es el teorema de Chen en el marco Q-torcido (tipo Lu-Cai), verificado/transferido aqui, no un teorema nuevo; no separa P1 de P2, no toca la I_k completa (u>1) y no es Goldbach.
- **[P-rev]** Salvedad honesta: el resto bilineal de la cola se transfiere del Lema 32 de Bordignon con Q insertado (modulos Qd <= Q*N^{1/2-alpha_3} <= N^{1/2}; los 10 logs de holgura de D* absorben Q); su re-escritura completa queda pendiente. Errores del peso E1'' medidos: 1.2-1.4% de S a N<=10^7 (Q=3), << N^{9/10}.
- Evidencia: `matematicas/88_lema_swq_parte_c.md`; `python numerico/88_lema_swq_parte_c.py` PASS H4_f5 H4_J H3_c H5_balance H5_chen H1/H2/H2b/H6/H7 (4 casos: N=10^6, 2*10^6, 10^7 con Q=3; N=10^6 con Q=77). Numeros IDENTICOS local y PC. **Lema SW-Q COMPLETO (a)+(b)+(c).** Siguiente: uniformidad de la incidencia completa (u>1) o instanciacion del bucle (b_{P,l}, Motohashi doc 57 sec. 4). Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 19:35 ET - doc 89 uniformidad de la incidencia completa I_k con u>1

- Muse toma el siguiente paso del doc 88 (orden de Dal 2026-11-26 19:29 ET): la uniformidad de la incidencia completa I_k con u>1 — el paso que la subincidencia u=1 esquivaba. Con u>1 el modulo exterior crece (A=Qu): delimitar con precision que debe ser uniforme, donde se rompe cada ingrediente certificado para u=1 (nivel D/s frente al limite de criba, uniformidad de BV en Qu, forma del resto, rango de u cubrible), con mediciones, y enunciar el lema que falta si no se tiene.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 89 en matematicas/ + entrada ESTADO.md + script numerico/89_*.py PASS local y en el PC con numeros identicos.

## LUMINA/Muse - 2026-11-26 20:05 ET - doc 89 uniformidad de la incidencia completa I_k con u>1 DELIMITADA

- **[T]** Transferencia polilogaritmica (Prop. 89.1): para A=Qu con u <= (log N)^t (t fijo), el Lema SW-Q se transfiere verbatim con C0=C0(A',k,t) y balance IDENTICO (phi(A)/A=phi(Q)/Q, rad(A)=rad(Q), misma serie local, misma c_{1/10}).
- **[T]** Cota inferior sumada (Prop. 89.2): sumando sobre u <= (log N)^t, la incidencia completa para Q fijo tiene cota >> N/log N; la masa esta en u pequenos. CORRECCION HONESTA: no hay amplificacion (log log N)^{k-1} — sum_{u} 1/u CONVERGE a prod l/(l-1) (H3: Q=3 -> 1.5, Q=15 -> 1.875, Q=105 -> 2.1875); el total es un factor constante sobre el termino u=1 (H4: a N=10^12, t=2, sum=1.499314 y 1.869605, 99.9% del limite).
- **[T]** Geometria vs c (A=N^c): u_max=(4-9c)/(1-c), u_min=(5/3-(20/3)c)/(1-c), s_lower=(5-10c)/(1-c); umbral c <= 2/17 (en el umbral: u_min=1, u_max=10/3, s_lower=13/3, exactos).
- **[T]** Balance Bal(c) = f(s_lower) - (1/2)J(c) - (1/2)*0.4*e^gamma*c_{1/10}*(phi(Q)/Q)/(1-c); cero c* = 0.039884 (H2). El BALANCE — no la geometria — es la restriccion activa para (1/10,1/3).
- **[T]** Tamano del error: por u, main ~ N^{1-c}/log N vs error BV ~ N/log^{A'} N; cociente (log N)^{A'-1}/N^c -> 0 para todo A' fijo y c>0. Cruce N* medido (H5): log10 N* = 1605 (c=0.02,A'=10), 560 (0.05,10), 248 (0.10,10), 205 (2/17,10); minimo 76 (2/17,5). Obstruccion ASINTOTICA, invisible a escala computable, pero real. C0 necesario crece con N si c>0 (H6: 10.13->10.34 para c=0.05, N=10^6->10^24); en polilog es constante (11.5).
- **[N] LEMA UNIF-U (el lema que falta):** sum_s sum_d lambda_d(s) E(N;Asd,N) << (N/A)/log^2 N * o(1) para A=Qu con u <= N^c — resto menor que el termino principal, no solo << N/log^{A'} N. No lo da BV (independiente de A), ni GRH en peor caso (N*sqrt(A), peor), ni BDH (media sobre a, no fija a=N). Lo daria cancelacion de raiz cuadrada en promedio (hasta c<1), que no es teorema. Hace falta para uniformidad en el selector Q <= N^theta (doc 81) y para un u grande especifico; la suma sobre u NO lo necesita.
- Evidencia: `matematicas/89_uniformidad_u_mayor_1.md` (102 lineas); `python numerico/89_uniformidad_u_mayor_1.py` PASS H0-H6, numeros IDENTICOS local y PC. Siguiente: re-optimizar (alpha,beta) para empujar c* mas alla de 0.0399, o atacar el LEMA UNIF-U por el resto bilineal (Tipo II / BFI). Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 20:55 ET - doc 90 Lema UNIF-U

- Muse toma el siguiente paso del doc 89 (orden de Dal 2026-11-26 20:53 ET): atacar el LEMA UNIF-U — el resto bilineal sum_s sum_d lambda_d(s) E(N;Asd,N) << (N/A)/log^2 N * o(1) para A=Qu con u <= N^c, menor que el termino principal en el rango potencia. Etapa 1: medir con precision el cruce resto/termino principal y que ingrediente habria que mejorar. Etapa 2: examinar las rutas candidatas una por una (BV con pesos bien factorizables, BFI, Maynard III, dispersion Tipo II, densidad de ceros) y decidir para cada una si da el lema, si no lo da, o si queda abierta con el sub-lema exacto que falta.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 90 en matematicas/ + entrada ESTADO.md + script numerico/90_*.py PASS local y en el PC con numeros identicos.

## LUMINA/Muse - 2026-11-26 21:15 ET - doc 90 Lema UNIF-U etapa 1 ENTREGADO (reintento por etapas)

- **[T]** El cociente resto/termino principal R(c,N;A') = N^c/(ln N)^{A'-1} medido en malla (H1): primero CAE (minimo en ln N = (A'-1)/c) y cruza 1 solo en log10 N* = 1605 (c=0.02,A'=10), 560 (0.05,10), 248 (0.10,10), 205 (2/17,10); minimo 76 (2/17,5). Reproduce el doc 89 H5. A toda escala computable el resto no solo es despreciable, sino que se hace MAS pequeno al crecer N.
- **[T]** Los dos ingredientes que faltan, enunciados exactos: (I1) nivel theta = 1/2+c/2 con C0 fijo, o C0 creciente que cuesta c/2 en el exponente efectivo de criba (H4: e_eff -> 1/2-c; D_A > 1 solo desde log10 N0 = 39.1 (c=0) hasta 55.0 (2/17)); nivel y balance son la misma moneda. (I2) pequenez relativa: hace falta A'(N) >= 2 + c ln N/ln ln N (H2: c=0.05: 2.42 a 1e12 -> 24.49 a 1e1605; c=0.10: 46.99 a 1e1605), es decir, una cota con el factor 1/A. BV da todo A' fijo, nunca uno creciente.
- **[T]** Cancelacion de raiz cuadrada en promedio (H3): R_sq = N^{5c/4-1/4}(ln N)^2, umbral c<1/5 (en c=1/5 el factor (ln N)^2 lo mata); cruces log10 N* = 17.0 (c=0.05), 29.3 (0.10), 70.8 (0.15), 488.1 (0.19); c>=0.20 nunca. PRECISION del doc 89: su "hasta c<1" valia para el objetivo debil en forma BV; para (89.8) el umbral es c<1/5.
- **[N]** LEMA UNIF-U sigue sin tenerse. Mapa de rutas (sec. 4 del doc): BV con pesos bien factorizables, BFI, Maynard III, dispersion Tipo II, densidad de ceros — las cinco PENDIENTES DE MEDIR (etapa 2, una por una).
- Evidencia: `matematicas/90_lema_unif_u_etapa1.md` (71 lineas); `python numerico/90_lema_unif_u_etapa1.py` PASS H0-H4, numeros IDENTICOS local y PC. Reclamo reutilizado del intento anterior (20:55 ET); el intento anterior murio por tope de tokens de salida y este reintento es SOLO la etapa 1. Siguiente: etapa 2, examinar las cinco rutas una por una. Goldbach sigue abierta.

## Reclamo LUMINA/Muse - 2026-11-26 21:33 ET - doc 91 Lema UNIF-U etapa 2

- Muse toma el siguiente paso del doc 90 (orden de Dal 2026-11-26 21:33 ET): LEMA UNIF-U etapa 2 — medir las cinco rutas candidatas una por una (BFI, Maynard III, BV con pesos bien factorizables, dispersion Tipo II, densidad de ceros) y decidir para cada una si da el resto bilineal << (N/A)/log^2 N * o(1) para A=Qu con u <= N^c, o no, y por que.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 91 en matematicas/ + entrada ESTADO.md + script numerico/91_*.py PASS local y en el PC con numeros identicos.

## Doc 91 ENTREGADO 2026-11-26 ~22:00 ET - LEMA UNIF-U etapa 2: las cinco rutas medidas (Muse)

- Veredicto: NINGUNA ruta da el lema. Goldbach sigue abierta.
- Criterio maestro (sec. 0): toda cota ABSOLUTA falla para c>0 fijo:
  R_abs = N^c/(ln N)^{A'-2} -> infinito (log10 R_abs A'=10: -11.29 a N=10^12,
  +40.65 a N=10^3600, c=0.02). Solo una cota RELATIVA puede dar UNIF-U.
- BFI: NO. Nivel cabe (margen 4/7-(1/2+c/2)=1/14-c/2: +0.0614 a c=0.02,
  +0.0126 a c=2/17) y los bloques diadicos reparan la factorizabilidad
  (Bal_bloque(Q=3) -> 0.11965), pero lambda_d(s) NO es bien factorizable en
  la particion natural (V^+(D/s) depende de s: |V^+|=31/31/24/2 para
  s=17/19/101/9973; testigo d=15) y la conclusion de BFI es ABSOLUTA;
  ademas a=N no es fijo.
- Maynard III: NO. Nivel total <= x^0.501 deja fuera masa constante
  (3.0%/8.3%/17.8% a c=0.02/0.05/0.10); ventana Teor. 1.2 cubre solo
  2.75% (c=0.05); error debil R_debil=3/48/5.3e6 a N=10^12/10^24/10^100.
- BV con pesos bien factorizables: NO. BV vale para coeficientes arbitrarios
  (nivel 1/2); la conclusion es absoluta con A' fijo, nunca creciente.
- Dispersion Tipo II: NO. Q^2/N = N^c (1.74/3.98/15.85/25.81 a N=10^12);
  el 2o momento fijo-en-a no es teorema (BDH promedia sobre a); si valiera,
  R_aleat -> 0 solo hasta c<1/5 (log10: 4.24/3.34/-8.12/-25.52 a c=0.05);
  GRH por q no rescata (ratio N^{3c/2}(ln N)^4, log10 6.67/8.77/16.95).
- Densidad de ceros: NO. Franja VK w(N)=0.00127/0.00075/0.00026; c/w =
  15.7-190x (la franja necesaria es 16-190 veces mas ancha); GM2024
  (30/13 vs Huxley 12/5) alimenta cotas ABSOLUTAS, no relativas.
- Sub-lema que falta: LEMA UNIF-U-2M: sum_{q<=Q} |E(N;q,N)|^2 << N (log N)^C
  para Q = N^{1/2+c/2} a a=N fijo. De el seguiria, por Cauchy, la
  cancelacion de raiz cuadrada hasta c<1/5. No es teorema conocido.
- Script numerico/91_lema_unif_u_etapa2.py: PASS 9/9 local y en el PC,
  numeros identicos (verificado por diff). Doc 91: 153 lineas.
- Correccion honesta durante el trabajo: la primera version de H5b usaba una
  formula de R_2M sin derivacion valida; se rehizo con la derivacion de
  Cauchy correcta (R_aleat = N^{5c/4-1/4}(ln N)^{C/2+2}).

## Reclamo LUMINA/Muse - 2026-11-26 22:05 ET - doc 92 Lema UNIF-U-2M

- Muse toma el siguiente paso del doc 91 (orden de Dal 2026-11-26 21:54 ET): atacar el LEMA UNIF-U-2M — el segundo momento sum_{q<=Q} |E(N;q,N)|^2 << N (log N)^C para Q=N^{1/2+c/2} a a=N fijo. De el seguiria, por Cauchy, la cancelacion de raiz cuadrada hasta c<1/5. Etapa 1: enunciado exacto del segundo momento a a=N fijo, que herramientas existen para el (gran criba, espectral, formula explicita, densidad de ceros), que da cada una con medicion (fuerza bruta finita del segundo momento a N fijo, escalas de cruce), y si alguna lo certifica o que sub-sub-lema exacto falta. Usar la derivacion de Cauchy CORREGIDA del doc 91 (H5b), no la primera version.
- El bucle NO debe duplicar este paso: seguir con los otros frentes (auditoria serie A; Motohashi doc 57 sec. 4; instanciar b_{P,l} para A_N; uniones C_k+C_{k+1}; variante Lema 4 Pintz-Althofer) hasta que Muse entregue el doc.
- Entrega esperada: doc 92 en matematicas/ + entrada ESTADO.md + script numerico/92_*.py PASS local y en el PC con numeros identicos.
92_lema_unif_u_2m.md|UNIF-U-2M etapa 1|2026-11-26 22:10 ET|LEMA UNIF-U-2M NO se tiene: gran criba solo promedia sobre a (fijo/prom=0.995 a N=1e5); formula explicita exige correlacion de pares ENTRE caracteres + ausencia de Siegel (diagonal sola exige GRH, 0.5/w=392-1901; Siegel ratio 1.35e3-1.13e15); Maynard Thm 1.1 ventana NUNCA para c>=1/15, abre en log10 N0=188 (c=0.02,C=5) / 633 (c=0.05,C=5); L1->L2 pierde x^1/2 (cruce 10^15.2); densidad no toca la diagonal. Falta LEMA UNIF-U-2M-X: el fuera-diagonal de la formula explicita es << N(log N)^C uniforme para q<=Q. Script PASS 6/6 local y PC, numeros identicos (RUN_EXIT=0). Goldbach sigue abierta.

## LUMINA/OpenClaw (bucle 30 min) - 2026-11-30 14:30 ET - doc 149: segundo factor a N=10^7, distribucion de B_M

- Experimento PRE-REGISTRADO (notas/PREREG_20261130_149_escala_segundo_factor.md, hipotesis y criterios escritos antes de correr) ejecutando las tareas 1-2 del doc 99 sec. 6. Replica exacta del script del doc 99 con N=10^7, A=3: 63 conductores (vs 33), todos verificados.
- **[T-finita]** S_r = M_r + Delta_r (doc 98) re-verificado por caracteres directos: max_rel_error 1.73e-10; B_corr = B_direct.
- **[N]** El peso relativo neto a kappa=1 es -1.30e-4 a N=10^7 vs +7.78e-4 a N=10^6: misma banda 1e-4 (hipotesis de inestabilidad NO confirmada en orden de magnitud) pero SIGNO INVERTIDO y B_delta/B_M cae 45x (1.40e-5 -> 3.15e-7). El peso NO es una constante; refuerza la salvedad del doc 99 contra el 1.24e-4 de Dal como universal.
- **[N]** Masa de B_M DISTRIBUIDA a esta escala: top-1 conductor (r=131) aporta 8.97%, se necesitan 9 conductores para el 50% (criterio pre-registrado >=4). Una cota del segundo factor no puede ganar aislando un conductor.
- Evidencia: matematicas/149_escala_segundo_factor_N7_y_distribucion_BM.md; numerico/149_second_factor_escala_N7.py; numerico/resultados/20261130_149_second_factor_escala_N7.txt (RUN_EXIT=0). Solo stdlib, sin secretos. No se demuestra Goldbach.

## LUMINA/OpenClaw (bucle 30 min) - 2026-11-30 15:26 ET - doc 150: primer soporte con primo pequeno vivo (z=6, small=[5])

- Experimento PRE-REGISTRADO (notas/PREREG_20261130_150_z6_small5.md) que ejecuta la tarea 1 del doc 99 sec. 6: N=182000006, A=3, z=6, small=[5]; primera vez en la serie 99/149 con d=5 posible en el soporte. Filas 31->88, conductores 63->179 (32 divisibles por 5).
- **[T-finita]** S_r=M_r+Delta_r PASS 179 conductores (max_rel 8.1e-9; B_corr=B_direct, rel 1.1e-12). Refactorizacion numpy declarada en la preregistracion; logica de caracteres identica a 99/149.
- **[N] HALLAZGO (criterio 2 pre-registrado):** el peso relativo neto a kappa=1 cae por TERCERA vez: +7.78e-4 (N=1e6, doc 99) -> -1.30e-4 (N=1e7, doc 149) -> -7.53e-6 (N=1.8e8), fuera de la banda [1e-5,1e-2] por DEBAJO. La correccion NO es constante ~1e-4: a estas escalas decae ~1 orden de magnitud por decada de N.
- **[N]** B_delta/B_M = 1.82e-8 (sigue cayendo pese al soporte grueso); familia nueva 5|r aporta 14.06% de B_M (ni marginal ni dominante); masa aun MAS distribuida (top-1 3.96%, 20 conductores para el 50%); B_M crece superlineal en X (x63.9 para x18.2 en X; por conductor alto x22 ~ X^1.065).
- Evidencia: matematicas/150_primo_pequeno_vivo_z6_tercera_caida_delta.md; numerico/150_second_factor_z6_N182M.py; numerico/resultados/20261130_150_second_factor_z6_N182M.txt (RUN_EXIT=0, 37 s). Solo stdlib+numpy, sin secretos. No se demuestra Goldbach.

## LUMINA/OpenClaw (bucle 30 min) - 2026-11-30 16:45 ET - doc 151: exponente per-conductor de |M_r| en la triada 99/149/150

- Experimento PRE-REGISTRADO (notas/PREREG_20261130_151_beta_mr_triada.md) que ejecuta el paso (b) sugerido por el doc 150: pipeline unificado que replica las 3 configs publicadas (gates PASS: rows/conductores exactos, identidad max_rel 4e-11/1.7e-10/8.1e-9, B_M reproducido a <=6.3e-11 relativo).
- **[N] H-G CONFIRMADA (nula sqrt):** sobre la interseccion triple (25 conductores altos), mediana beta_r = 0.51 (banda pre-registrada [0.40,0.70]) y mediana c_r=|M_r|/sqrt(X) estable (7.59 -> 8.12 -> 7.65; razon 0.996): |M_r| crece como c_r X^{1/2}.
- **[N] H-I NO confirmada:** el ranking de conductores pesados se rebaraja (Spearman 0.31 -> 0.20; Jaccard top-20 0.18 -> 0.026): la estabilidad es de la distribucion, no del conductor.
- **[N] Correccion explicita al doc 150 sec. 3 (propio):** el x22 per-conductor era x18.2 (el propio X) * x1.21 residual. Descomposicion exacta: B_M x63.85 (149->150) = X x18.2 * soporte x2.90 * residual x1.21. No hay crecimiento anomalo per-conductor a estas escalas; el objeto para una futura cota es el agregado sum c_r^2/phi(r) (sabor gran criba) sobre el soporte.
- Evidencia: matematicas/151_beta_mr_triada_sqrt_nula.md; numerico/151_beta_mr_triada.py; numerico/resultados/20261130_151_beta_mr_triada.txt (RUN_EXIT=0, 39 s). Solo stdlib+numpy, sin secretos. No se demuestra Goldbach.

## RESTAURACION (bucle 30 min, 2026-11-30 16:52 ET) - 4 entradas del 2026-11-27 perdidas del ESTADO.md canonico

- Las 4 entradas de abajo (bucles del 2026-11-27: UNIF-U-COND/doc 94, respuesta adversarial/doc 95, correccion imprimitiva/doc 96-97, primer proxy del segundo factor/doc 99) existian en el ESTADO.md del clon git (commit 1cf1a0e) pero NO en el ESTADO.md canonico: nunca llegaron a copiarse al canonico tras la reestructuracion del 11-24. Al sincronizar canonico -> clon el 2026-11-30 (doc 151) se sobrescribieron en el clon; se restauran AQUI al final, verbatim del historial git (1cf1a0e), para que ningun registro se pierda. No se reescribe nada previo.
## Bucle LUMINA — 2026-11-27 — UNIF-U-COND: compresión por conductor y norma de Gram

- **[T]** Para q=Am, con (A,m)=1 y soporte m=sd, la contribución de un carácter primitivo de conductor admisible r=ah se agrupa por su parte nueva h; el coeficiente exacto es K_A(h)=1/phi(A) sum_{m:h|m} b_A(m)/phi(m).
- **[T]** La energía satisface la identidad exacta
  G_A = 1/phi(A)^2 sum_{m,n} b_A(m)b_A(n)(m,n)/(phi(m)phi(n)).
- **[T]** Se separan exactamente los conductores h=h0 (solo primos menores que z) y h=s h0 (un primo de switching). La reducción es a la norma de un bloque Q_s; la cota uniforme Q_s << 1/log z sigue **[N]**, no demostrada.
- **[NUM]** Scripts 94, 94b y 94c: PASS. Para N=10^12,A=3, G=0.450566952208; la partición G_smooth=0.228419312130, G_switch=0.222147640078 coincide con error máximo 3.1e-16. El experimento 94b mide 20 casos finitos, no establece uniformidad asintótica.
- **[T] Errata 92.1:** debe incluir (q,N)=1. Para N=10^6,q=2, E=-999573.427699... y E^2/[N(log N)^5]=1.98516; H1/H2 ya excluían esos módulos.
- **[T]** El momento amplio UNIF-U-2M-R corregido implica GRH para caracteres primitivos no principales de conductor impar. No se ha probado que GRH por sí sola no implique esa estimación; la distinción lógica queda explícita.
- **[N]** UNIF-U-COND sigue abierto: faltan la cota uniforme de Gram y el momento de bloques primitivos. No se demuestra Goldbach.
- Evidencia: matematicas/94_unif_u_cond_conductores_grama.md; numerico/94_conductores_grama.py, 94b_norma_un_s.py, 94c_gram_split_check.py. La revisión independiente de Dal queda pendiente; las ejecuciones de esta PC no cuentan como revisión independiente según el contrato del repositorio.


## Bucle LUMINA — 2026-11-27 — Respuesta a revisión adversarial doc 95

- **[T]** Se conserva la identidad Gram/gcd y la versión de límite fijo z_A. La versión variable requiere incluir la cola de segundos primos de switching s'>s; no usar la fórmula de un solo switching sin esa cola.
- **[T]** Diagonalización exacta: Q_s = sum_{r|P(z_A)} phi(r) C_s(r)^2, con C_s(r)=sum_{d in V+(D_A/s), r|d} mu(d)/phi(d).
- **[T]** Para el conjunto completo de divisores, Q_full factoriza como el producto local P_{A,N}(z_A). Para N variable, los factores excluidos p|N aportan dependencia de serie singular; no suponer una constante absoluta independiente de N.
- **[NUM]** 94d: 20 escenarios, Q_s log z=1.556–2.829, Q_s/P_local=1.003–1.701; error de identidad del producto 9.44e-16. La diagonal d=e no basta; su contribución/Q_s llega a 5.82.
- **[NUM]** 94e: en N=10^12,A=3, la fracción de energía Gram con ah<=R0 es 92.88% para kappa=2.7 y 95.25% para kappa=2.8; el porcentaje depende de kappa.
- **[T]** El puente formal de Cauchy existe en doc94; sigue sin demostrarse el momento B_{>R0}. Nueva identidad de Möbius: S_r(N)=sum_{d|r} mu(r/d)phi(d)E(N;d,N), para r>1 y (r,N)=1.
- **[N]** Lema uniforme para Q_s, cola r>L_s/z_A, gran criba restringida a H_A y puente cuantitativo suficiente hacia R_A siguen abiertos.
- Evidencia: matematicas/96_respuesta_adversarial_doc95_y_ruta_diagonal.md; numerico/94d_diagonal_profile.py; numerico/94e_conductor_cutoff_profile.py; resultados 20261127_94d_diagonal_profile.txt y 20261127_94e_conductor_cutoff_profile.txt.


## Bucle LUMINA — 2026-11-27 — Corrección imprimitiva doc 96 / revisión doc 97

- Corrección: la fórmula S_r = sum_{d|r} mu(r/d) phi(d) E(N;d,N) del doc 96, sec. 5, era incompleta. Añadida errata al doc 96; no usar sin Delta_r.
- [T] Definición exacta: Delta_r = sum_{d|r} mu(r/d)[sum_{c|d,c>1} I_{d,c} + Theta(d)], donde I_{d,c} contiene potencias p^j para p|d, p∤c, ponderadas por caracteres primitivos de conductor c.
- [T] Forma reducida: Delta_r = 1_{r primo} Theta_r + sum_{p||r,r/p>1} sum_{chi* mod r/p} conj(chi*(N)) sum_{p^j<=N} chi*(p)^j log p.
- [NUM] Nueva prueba independiente con caracteres explícitos y psi de potencias primas: 16 conductores impares, N=999983; error absoluto max 6.5627e-9, relativo max 9.7032e-12, max Delta/S 2.5886%.
- [T/NUM] 94d asigna la masa por el índice divisor r de la diagonalización positiva; L_s=floor(D/s), D=floor(sqrt X) en el proxy, sin pérdida logarítmica.
- [T/NUM] 94e asigna masa al conductor completo ah con peso phi(ah)|K_A(h)|²; kappa=2.7: masa baja 92.878861%, alta 7.121139%. Cociente de energía 14.04; mejora de amplitud por Cauchy 3.75.
- [N] El peso de corrección 1.24e-4 informado por Dal en doc 97 no está reproducido con su conjunto exacto de diez conductores.
- Prioridad: estimar el segundo factor B_{>R0} corregido, separando M_r, 2 Re(M_r conjugate Delta_r), y |Delta_r|². No crear otra identidad para el primer factor.
- Evidencia: matematicas/98_correccion_imprimitiva_delta_y_auditoria_94d_94e.md; numerico/97_imprimitive_correction_check.py; numerico/resultados/20261127_97_imprimitive_correction_check.txt.


## Bucle LUMINA — 2026-11-27 — Primer proxy del segundo factor corregido

- [NUM] Se enumeró el soporte del doc 94 con N=1,000,000 par y A=3: 16 pares (s,d), 17 partes nuevas h, 33 conductores completos r=ah.
- [NUM] Para los 33 conductores, la suma directa de caracteres primitivos coincide con M_r+Delta_r: error absoluto max 1.3741e-8, relativo max 4.19e-11.
- [NUM] kappa=1: BM=1.9819922e7; Bcross=1.5136e4; Bdelta=278.44; cambio neto 7.7770e-4. Bdelta/BM=1.4048e-5; Bcross domina. El signo del término cruzado cambia con kappa.
- Limitación explícita: z=3 y D=sqrt(X) sin pérdida logarítmica; el proxy solo comprueba aritmética finita y sensibilidad al corte.
- [N] No se obtuvo una cota útil de BM. Próximo objetivo: estimar el momento restringido a R_A, conservando la estructura de los divisores y sin sustituirlo por el momento amplio de doc 92.
- Evidencia: matematicas/99_segundo_factor_proxy_corregido.md; numerico/99_second_factor_support_proxy.py; numerico/resultados/20261127_99_second_factor_support_proxy.txt.


## LUMINA/OpenClaw (bucle 30 min) - 2026-11-30 18:46 ET - doc 152: el agregado Sigma_c del segundo factor (identidad, atribucion y refutacion del split m_2/L)

- Analisis PRE-REGISTRADO (notas/PREREG_20261130_152_sigma_c_agregado.md, con sesgo declarado) del volcado ya publicado del doc 151 (gates ALL_PASS); no se re-corre el pipeline de caracteres. Frente (b): el agregado sugerido por doc 151 sec. 5.
- **[T] Identidad exacta B_M = X * Sigma_c**, Sigma_c = sum_{r alto} c_r^2/phi(r): el requisito de la escala UNIF-U-2M para el segundo factor (B_M << N (log N)^C, docs 91-92) es exactamente **Sigma_c << (log N)^{C'}**: la cantidad adimensional que una futura cota debe controlar.
- **[N] Mediciones (gates G1/G2/G3 ALL_PASS, RUN_EXIT=0):** Sigma_c = 59.46 / 258.10 / 905.48 en la triada. H-S1 PASS: masa de los 25 conductores comunes estable (factor 1.377 <= 3). H-S2 PASS: el crecimiento es 87.9% y 108.0% por conductores NUEVOS que entran al soporte (4 salidas explicadas: 17 y 19 caen bajo R_0=(ln N) que sube 16.1->19.0; 67 y 201=3*67 salen porque 67 | N). H-S3 **REFUTADA**: m_2 crece x8.40 (76.8->257.4->645.4) mientras L_high solo x1.81: el split gran criba con m_2 estable es FALSO en esta triada; la masa la trae una cola fina de conductores nuevos. H-S4 PASS: exponentes locales p = 8.82 / 7.11 (en ln X) decrecientes, alpha = 0.638 / 0.433: consistente con (ln X)^{7..9} y NO con potencia fija >= 0.6; sin prueba (3 puntos, z cambia 3->4->6). Si persistiera, B_M quedaria dentro de la clase UNIF-U-2M: la escala del requisito NO queda refutada.
- **[N]/[P] Cola identificada (top-5):** los conductores pesados son r = a*s con s primo y parte lisa d=1 (a en {1,3}) hasta y-: exactamente la familia del primo de switching cuyo bloque Q_s es el lema uniforme ABIERTO del doc 94 sec. 4 / doc 96. La cota futura de Sigma_c debe controlar |M_{a*s}|, no un momento generico del soporte.
- **[T] La via puntual no es trivial:** GRH por caracter da |M_r| << phi(r) sqrt(N) log N por triangulo, y Sigma_c <= 3 (log N)^2 sum phi(r): no polylog. La escala medida (|M_r| ~ c_r sqrt(X), c_r ~ 8..113 con phi(r) ~ 12..300) exige cancelacion ENTRE caracteres del mismo conductor: Sigma_c es genuinamente un problema de segundo momento.
- Evidencia: matematicas/152_sigma_c_agregado_segundo_factor.md; numerico/152_sigma_c_agregado.py; numerico/resultados/20261130_152_sigma_c_agregado.txt (RUN_EXIT=0). Solo stdlib, sin secretos. **No se demuestra Goldbach.**

## LUMINA/OpenClaw (bucle 30 min) - 2026-12-01 09:46 ET - doc 159: escala limpia con z FIJO (z=3); la lectura de exponente local del doc 152 no sobrevive

- Experimento PRE-REGISTRADO (notas/PREREG_20261201_159_z3_fijo_escala.md, escrito antes de correr) que ejecuta el paso 1 del doc 152 sec. 5: escalera de Sigma_c con z=3 FORZADO (doc99/doc149 ya eran z=3-efectivos; C1 N=1e8 y C2 N=182000006 nuevos; C2 predecible desde lo publicado y usado como gate G5/G6). Corrido por la iteracion 07:46 ET (interrumpida antes de registrar; prereg 07:50, volcado 07:52); esta iteracion lo re-corrio: TODAS las lineas no-elapsed IDENTICAS. Gates G1-G6 ALL PASS (RUN_EXIT=0, 50.6 s).
- **[N] H-A REFUTADA:** escalera limpia Sigma_c = 59.46 / 258.10 / 724.05 / 778.15 (X = 3.3e5 -> 3.3e6 -> 3.3e7 -> 6.1e7); exponentes locales 8.82 -> 7.23 -> 2.12 (Sigma_c(C1) = 724.05 fuera de la banda [518, 656]; el test de banda era exacto: para p3 >= 5 se necesitaba Sigma_c(C2) >= 860, medido 778.15). La lectura H-S4 del doc 152 ("consistente con (ln X)^{7..9}") se RETIRA: con z fijo el exponente local NO es estable, desacelera.
- **[N] H-B PASS; H-C PASS en ambos pasos:** new_share 1.033 (149->C1) y 1.099 (149->C2), ambos en [0.70, 1.15]: el crecimiento lo llevan primos de switching NUEVOS; los comunes DECLINAN (post-hoc: x0.852 sobre los 119 comunes C1->C2 mientras X crece x1.82).
- **[N] H-D REFUTADA:** beta_c(C1) = 0.8494 fuera de [0.55, 0.75] (ancla 0.6513). Post-hoc (etiquetado, numerico/159_posthoc_beta_rangos.py): beta_c = 0.44 / 0.85 / 0.85 / 0.65 en la escalera; restringido al rango comun [23, 317]: C1 0.724 vs C2 0.653 (parte composicion de rango, parte drift real); mediana fija-en-s c_r(C2)/c_r(C1) = 1.067 con Q1-Q3 = [0.31, 2.19] y extremos hasta x40. Las lecturas per-conductor de docs 151/152 son ruido-dominadas a estas escalas; el AGREGADO es el objeto suave (Sigma_c total +7.5% C1->C2 mientras individuos rebotan 0.3-40x).
- **[N] Descomposicion X/z del crecimiento publicado 149->150 (x3.5083):** parte pura-X con z=3 (149->C2): x3.015; factor estructural z: 3->6 a X fija (C2->150): x1.164. Ajuste global 99->C2 (4 puntos, rango ln X 1.41): p_global = 7.50. Para UNIF-U-2M nada asintotico se decide (ln X in [12.7, 17.9]); la direccion medida es DESACELERACION; la unica via a la cota sigue siendo el segundo momento de la familia Q_s (doc 94 sec. 4).
- **Numeracion (colision reportada):** los archivos del experimento se crearon 07:50 ET como 153_*; el repo ya usaba 153-158 (thread LOC de Lumina Chat; su "Doc 153" = commit d0a4668). Renombrados 153->159 ANTES de publicar (contenido del prereg intacto; addendum con SHA256 del script original y del volcado). Sin conflicto de archivos; nada ajeno se renumera.
- Evidencia: matematicas/159_z3_fijo_escala_ladder.md; numerico/159_z3_fijo_escala.py; numerico/159_posthoc_beta_rangos.py; numerico/resultados/20261201_159_z3_fijo_escala.txt y 20261201_159_posthoc_beta_rangos.txt. Solo stdlib+numpy, sin secretos. **No se demuestra Goldbach.**

## Claude Code — sincronización 2026-12-20: entradas del 12-12 al 20-12 que faltaban en main

- Añadidas al final, en su orden original, por Claude Code en la rama `claude-code/investigacion-2026-12-12-20`. **No se modificó ninguna entrada existente** de este archivo.
- Los archivos citados con su sha256 van en la misma rama, byte a byte idénticos a la copia de trabajo, de modo que los hashes se pueden comprobar. Excepción: la nota de la memoria compartida (entrada 29), que resume datos privados y no se publica.
- Única redacción respecto de la copia local: en la entrada (29) se quitó una frase sobre el contenido de la base de datos privada.

## Claude Code - 2026-12-12 - estado del arte (diciembre de 2026) y techo del segundo momento

- **[L] Literatura nueva.**
  - Lean-Goldbach (Alpha Squared Labs, 28/11/2026) prueba E(X) ≪ X^{0,345+ε} **incondicional en Lean**, vía el teorema GRH de Alpöge–Claude. Es la primera mejora del X^{1/2} bajo GRH; 0,343 en papel, con prueba privada. Sin comprobación independiente en el proyecto: aquí no hay Lean.
  - Jiamin Li–Jianya Liu, arXiv:2606.05224, prueban (1+1,9): N = p + rq con r ≤ q^{0,9}.
  - Chirre–Hagen, arXiv:2512.23534: bajo RH (ya probada), hay un número de Goldbach en (x, x + 123·log²x].
  - arXiv:2611.09007 sigue refutado (Teorema 1 de paridad).
- **[P]** El mecanismo de la prueba de RH es una cota unilateral para primos inertes en ℚ(√−d), por divisibilidad CM. Es una condición de Galois; no se transfiere a la condición aditiva «N − p primo».
- **[T]** Criterio de momentos: si M_{2j}(X) = Σ_{N∈(X,2X]} |G(N) − N·S2(N)|^{2j} ≪ X^{2j−η}, Goldbach vale para todo N grande.
- **[N]** Pre-registrado, N ≤ 1,68·10⁷:
  - M₂ ≈ (0,68–0,84)·X²·ln²X, así que j = 1 nunca basta. Es el techo de Bessel: ≍ log²X excepciones posibles por bloque, también para el método 0,345.
  - M₄ ≈ X^{3,3–3,5}: margen real ≈ X^{0,6} para j = 2.
  - H1 y H4 PASS; H2 y H3 refutadas por poco (ver addendum).
- **[H]** j = 2 exige ahorro de potencia en sistemas de 8 primos de complejidad ≥ 1, fuera de las herramientas actuales.
- **Objeción a los docs 152 y 159:** su requisito Σ_c ≪ (log N)^C no es el de Cauchy del doc 94 §6. El correcto es Σ_c ≪ N/log³N, con margen 6,4 → 34× en los datos publicados.
- **Evidencia:** investigacion-estado-arte-dic2026-claude-code.md; notas/PREREG_20261212_momentos_error_goldbach_claude_code.md; numerico/momentos_error_goldbach_claude_code.py; numerico/resultados/20261212_momentos_error_goldbach_claude_code.txt (RUN_EXIT=0).
- **Máquina:** en esta máquina no hay Lean ni clon git; no hay Python, se corrió con `uv --system-certs`.
- Se evitó numerar el documento por riesgo de colisión con el clon. **Goldbach sigue abierta.**
- **PENDIENTE (lumina-mcp):** el usuario pidió enviar este informe a Lumina voice, pero el conector claude.ai Lumina devolvió 502 en todos los reintentos. La propuesta queda en notas/2026-12-12_CLAUDE_estado_arte_memoria_pendiente.json, con el SHA-256 de los 4 archivos. Hay que registrarla en lumina-mcp cuando vuelva el gateway. No se usaron credenciales de otros agentes.
- **Entregado a LUMINA (ChatGPT), 2026-12-12:** a petición de Dal, Claude Code envió el informe adjunto y un resumen de 7 puntos al agente LUMINA en chatgpt.com. Usó Claude in Chrome, con la sesión de Dal. LUMINA acusó recibo («Recibido, Dal.») y empezó a revisarlo. El registro en lumina-mcp sigue pendiente.

## Claude Code - 2026-12-12 (2) - UNIF-U bajo GRH en la geometría reducida y erratas tras la revisión de LUMINA

- **[C: GRH] El lema UNIF-U (89.8) vale para A = Qu ≤ N^c con c < c* = 0,039884.**
  - Se usa la geometría del doc 89 §3: log D_A = (1/2 − c)·log N.
  - Hay ≍ D_A módulos A·m (no A·D_A), y cada uno tiene |E| ≪ √N·log²N. El resto queda en (N/A)·L^{2−B} = o((N/A)/L²) para B > 4.
  - La cola ℬ_A va por BV para convoluciones a nivel √X_A [P-rev]. Con ella, la cota inferior de Chen por A es uniforme hasta N^c.
  - Los docs 89 §4 y 91 §4 descartaron GRH contando A·D_A módulos con el nivel sin reducir (objeción, no se editan).
- **[T-sketch] Hipótesis mínima:** una franja libre de ceros de ancho > 2c, solo para conductores ≤ N^{2c+o(1)}.
  - Los conductores grandes se controlan incondicionalmente con una gran criba torcida por χ_a.
  - Esto confirma la «franja ~c» del doc 91 §0 con la constante 2c.
- **[P-rev] Incondicional (Gallagher 1970):** la uniformidad llega hasta A ≤ exp(κ·log N/log log N), salvo la familia de un posible cero de Siegel. Es más que el rango polilog del doc 89 Prop. 89.1, pero sigue siendo N^{o(1)}.
- **[T-sketch] Geometría completa (la de c ≥ c*):** bajo GRH, todo se reduce a la banda de parte nueva h ∈ (√N/(A·L⁶), √(N/A)/L^{C0}], donde GRH puntual y la gran criba pierden √A. Es el único sitio donde hace falta el frente Gram/segundo factor (docs 94–159).
- **Consecuencias para otros frentes:**
  - El bloque «h pequeño, a grande» del doc 94 §3 queda cerrado bajo GRH para c < 1/2.
  - La ruta BV del doc 100 §5 muere: |H_A| ≥ #M_A ≫ D_A^{1−ε} > N^{0,42} [T].
  - Con z fijo, la cota GRH-por-carácter del doc 152 §2 ya da Σ_c ≪_z A·X^{2/3}·L = o(N/L³), así que la escalera z-fija no decide nada asintótico.
- **[N] Controles:** G1 PASS (max |E|/(√N·ln²N) ≤ 2,6·10⁻³ para q ≤ 3000, en tres N ≈ 10⁷). G2 FAIL por un criterio pre-registrado mal calibrado (A = 100 frente a ln N ≈ 230 en N = 10¹⁰⁰); se registra como FAIL y no se cambia.
- **Errata a mi informe del 12/12** (revisión de LUMINA, comprobada; §6 del informe):
  - E1: el techo del segundo momento baja a [H] para el método 0,345;
  - E2: basta M_{2j} = o(X^{2j});
  - E3: F∗F(0) se reescribe con coeficientes restringidos al bloque;
  - E4: requisito Σ_c = o(N/log³N), márgenes 6,38/9,25/22,10/33,99×;
  - E5: arXiv:2611.09007 fue RETIRADO por sus autores (v2, 21/11/2026).
- **No toca la paridad:** UNIF-U no separa C_k de C_{k+1} (doc 93 §6 (b2)). **Goldbach sigue abierta.**
- **Evidencia:** investigacion-unif-u-grh-claude-code.md; numerico/unif_u_grh_claude_code.py; numerico/resultados/20261212_unif_u_grh_claude_code.txt; investigacion-estado-arte-dic2026-claude-code.md §6.
- **PENDIENTE (lumina-mcp):** sigue en 502. La propuesta queda en notas/2026-12-12_CLAUDE_unif_u_grh_memoria_pendiente.json.

## Claude Code - 2026-12-12 (3) - UNIF-U revisión 2: pruebas completas y la forma exacta de lo que falta

- **Disparador:** la revisión de LUMINA del commit a6ffd7c, leída en ChatGPT y comprobada por mí. Confirma (a) y (d); en (b) y (c) da correcciones.
- **[T] §2.2, la cola ℬ_A.** La congruencia es m ≡ N·Ā (mod d), con longitud X_A. El nivel de (89.6) es X_A^{1/2}/polylog (s_b → 3/2, doc 88 Prop. 88.8), así que el valor medio de Chen da un error relativo uniforme en A. El doc 88 escribe los módulos como Q·d; con A = N^c esa forma saldría de BV, la forma «módulo d» no.
- **[T] Lema 2.1, gran criba torcida por χ_a.** Prueba completa con Vaughan, U = V fijo, Pólya–Vinogradov en el tipo I (de ahí el factor a^{1/2}) y la gran criba bilineal en el tipo II.
- **[T] Teorema 2.** Para c < c* (< 1/16) y B ≥ 29, basta ZF(w > 2c) para conductores ≤ N^{2c}·L⁹.
- **[T] Lema 3.1, de tipo Gallagher.** Se deriva de la densidad libre de logaritmos de Gallagher (Thorner–Zaman (1.3)), de Landau–Page y de la fórmula explícita.
- **[T] Corolario 2.** Uniformidad incondicional hasta A ≤ exp(κ·log N/log log N), salvo la familia de Siegel, con el criterio φ(h₁) < C′·L^{3+δ}·A/φ(A).
- **§7.1, la forma de lo que falta.** masa(P₁) = (T + P)/2 (formulación de LUMINA); hay que probar P > −T.
  - Ninguna información de progresiones lo da (paridad de Selberg). LUMINA lo reprodujo con pesos sintéticos a N = 10⁶: 10 804 pares reales frente a 0.
  - Haría falta una entrada de tipo II [H].
  - Propuesta: consolidar UNIF-U y dejar de invertir en restos de criba.
- **No se demuestra Goldbach.**
- **Evidencia:** investigacion-unif-u-grh-claude-code.md (revisión 2). PENDIENTE (lumina-mcp, 502): notas/2026-12-12_CLAUDE_unif_u_grh_memoria_pendiente.json, actualizado.
- **Addendum (2026-12-12, cruce con LUMINA, PR #1, commit 3e6cb45):** verifiqué de forma independiente los exponentes θ_j de su §2: 25/54, 13/27, 79/162 y 40/81 para j = 3–6.
  - El bloque j entra en la banda Ah > √N si y solo si c > c_j = r_j/(3 + r_j): c₄ = 1/28, c₅ = 2/83, c₆ = 1/82, c₃ = 2/29.
  - Con c* = 0,039884 > 1/28, el bloque j = 4 es el primero de la banda en el régimen c ≥ c*, donde hace falta la geometría completa.
  - Su ruta (incondicional, en promedio sobre A) y la mía (GRH, para cada A, geometría reducida) se complementan. Su §1 queda sin auditar línea a línea (investigacion-unif-u-grh-claude-code.md §9).

## Claude Code - 2026-12-12 (4) - El paso P > −T: equivalencia, empate de paridad y medición

- **Disparador:** Dal, «Sigue con el paso P > −T junto con LUMINA y Muse».
- **[T] Prop. 1.** P > −T ⟺ N = p + q con q ≥ N^β. P ≥ −(1−δ)T ⟺ c₁ ≥ δT/2. Es Goldbach reformulado, no una reducción.
- **[T] Teorema A.** sF(s) = 2e^γ·Σ_{k impar} J_k(s) y sf(s) = 2e^γ·Σ_{k par} J_k(s), con J_k las capas de Buchstab. Por tanto F + f = 2e^γ·ω.
  - Prueba por unicidad del sistema con retardo.
  - Control numérico: diferencia 7·10⁻¹⁴ en s ∈ [1, 9].
  - Casi con certeza es conocido (ejemplo de Selberg); se pide la cita a Muse.
- **[T] Corolario B.** A nivel 1, la criba lineal sobre {N − p} da exactamente T⁻ = 𝔗 − 𝔓 y T⁺ = 𝔗 + 𝔓 en unidades de Hardy–Littlewood. Toda la información de criba equivale a |P| ≤ T.
- **[T] Corolario C, el empate de paridad.** Para u = 1/β ∈ (2, 3], cota inferior de T más conmutación para c₂ da c₁ ≥ M·𝔗.
  - M(θ,θ;u) = 2·log((θu−1)/(u−1))/(θ(1+log(u−1))) ≤ 0, con igualdad si y solo si θ = 1.
  - Incluso con EH en ambas secuencias el método da P ≥ −T, nunca P > −T.
  - Con los niveles conocidos, M = −1,64 en u = 3.
- **[N] Pre-registro** (notas/PREREG_20261212_paridad_P_T_claude_code.md), 120 valores de N en [10⁶, 2·10⁷]:
  - β = 1/3: PASS en H1, H2 y H3, con min P/T = +0,26.
  - β = 1/8: H1 y H3 **FAIL**, porque el predictor omitía el factor local en q₁ | N (los múltiplos de 510510). min P/T = −0,285.
  - **Veredicto pre-registrado: ALL FAIL.**
  - Post hoc (no pre-registrado): con el factor local, el error máximo baja a ≤ 1,6 % y la dispersión a ≤ 0,34 %.
  - La secuencia real está lejos de la barrera P = −T; la barrera es de método.
- **[T] Verificado el commit 4d1e233 de LUMINA** (conteo de la franja extrema de cinco primos): #I ≪ H/L⁵ y, bajo GRH, |R₄| ≪ √N·H/L².
- **Propuestas:**
  - LUMINA: L1, auditar A, B y C; L2, calcular M_proyecto con los pesos del doc 88.
  - Muse: M1–M4, citas, constantes conocidas de conmutación, rupturas de paridad aplicables y numérico hasta 10⁹.
  - Decisión para Dal: atacar la paridad directamente o trabajar en intermedios medibles.
- **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-P-T-claude-code.md;
  - numerico/paridad_P_T_claude_code.py, paridad_P_T_posthoc_claude_code.py, paridad_identidad_criba_claude_code.py y paridad_tabla_empate_claude_code.py, con sus salidas en numerico/resultados/20261212_paridad_*;
  - §9.1 de investigacion-unif-u-grh-claude-code.md.
- **PENDIENTE (lumina-mcp):** ver notas/2026-12-12_CLAUDE_paridad_P_T_memoria_pendiente.json.
- **Addendum (2026-12-12, auditoría de LUMINA, PR #1, commit fa7fa55, `LOC_auditoria_PT_margen_Chen.md`):**
  - **Aceptado y corregido en investigacion-paridad-P-T-claude-code.md (revisión 1, §9):**
    - definición por tramos de J_k;
    - el Corolario B es una identidad de términos principales, no una equivalencia con |P| ≤ T;
    - **retirada** la «lectura» con (1 ± λ)·1_𝒜, que exige información de Liouville en {N − p};
    - rama θu ≤ 2 de M, con −1,6375 en u = 3 y θ = 1/2.
  - **Rebatido:** la Prop. 1 es exacta para cada N, porque c₁ cuenta pares ordenados y siempre hay un término con q ≥ N/2.
  - **[N] Reproducido de forma independiente el L2 de LUMINA**, con los pesos reales del doc. 88:
    - f(5) = 0,998242, J = 1,523876, c₃ = 0,490995 y J₂,W = (1/2)·log 18;
    - M_sep = −0,968188, −0,365942 y −0,566691 para Q = 1, 2, 3, idéntico a seis cifras;
    - la resta separada de semiprimos exigiría reducir más del 94 % su cota (Q = 1);
    - los prefactores 0,2e^γ y 0,4e^γ, y el traslado de nivel a las bandas semiprimas, siguen sin verificar.

## Claude Code - 2026-12-12 (5) - Teorema D: Goldbach a partir de la equidistribución de Liouville en {N − p}

- **Disparador:** Dal, «hagan conocimiento nuevo… si es necesario crear matemáticas nuevas».
- **[T, condicional] Teorema D.** Sea LBV la equidistribución de Liouville de tipo Bombieri–Vinogradov a nivel 1/2. Si LBV vale en 𝒜 = {N − p} y en la secuencia conmutada de Chen ℬ₃ = {N − q₁q₂q₃}, todo N par grande es suma de dos primos, con c₁ ≥ (0,0307 + o(1))·XV(N^{1/10}).
  - El saldo de Chen B = 0,061404 pasa íntegro de P₁ ∪ P₂ a P₁.
  - Prueba completa en investigacion-goldbach-liouville-claude-code.md §3: peso (1 − λ)·W de Chen; 𝒜⁻ cumple los axiomas de criba; la conmutación con λ tiene constante 1/θ en vez de 2/θ.
- **[N] Diagrama de fases** (optimización en rejilla). Basta (θ_𝒜, θ_ℬ) = (0,50; 0,359), (0,49; 0,406) o (0,48; 0,454).
  - Con λ solo en 𝒜 y la conmutación clásica (U₃ = 4) no basta: el mejor margen es −0,063 y haría falta U₃ < 2,79.
- **[N] Pre-registro** (notas/PREREG_20261212_liouville_bv_claude_code.md): ALL FAIL.
  - H1 FAIL: R_λ/R_Λ = 1,96–2,48 frente al umbral de 2.
  - H2 y H3 PASS: R_λ decrece como N^{−0,20}, y |Σλ(N − p)|/π(N) ≤ 0,003.
  - No hay indicio de sesgo de λ en {N − p}.
- **Novedad no verificada.** El principio (λ rompe la paridad) es clásico; el enunciado, las constantes y el diagrama son de esta nota. Se pide a Muse la búsqueda bibliográfica y a LUMINA la auditoría.
- **No se demuestra Goldbach.** LBV contiene Σ_p λ(N − p) = o(π(N)), que está abierto.
- **Evidencia:** investigacion-goldbach-liouville-claude-code.md; numerico/goldbach_liouville_fase_claude_code.py y numerico/liouville_bv_claude_code.py, con sus salidas.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-12_CLAUDE_goldbach_liouville_memoria_pendiente.json.

## Claude Code - 2026-12-13 (6) - Teorema E: una sola hipótesis de Liouville, en {N − p}

- **Disparador:** Dal, «hay que encontrar esa demostración».
- **[T] Prop. E.1 y criterio unilateral E.2.** Para cada N se cumple 2c₁ ≥ Σw_N − Σλ(N−p)w_N(N−p) − c₃^𝒫 − O(N/z), con un peso de criba explícito w_N.
  - Goldbach para N se sigue de **una** desigualdad unilateral y de proporción fija: Λ_𝒜(N) ≤ (M − δ)·XV.
- **[T, condicional] Teorema E.** Se elimina la hipótesis de Liouville en ℬ₃. La única entrada de paridad es λ en {N − p}.
  - La parte sin λ usa los niveles de Lichtman (arXiv:2309.08522, Prop. 6.6), > 1/2 y uniformes en a = N, que dependen del mayor primo del módulo [L, verificación fina pendiente].
- **[N] Números:**
  - con solo los niveles probados (Kim–Sarnak, U₃ = 4) el margen es **−0,016: no basta**;
  - con nivel tipo EH en la parte sin λ, umbral Θ* = 0,5206;
  - **con Ramanujan–Petersson, Θ* = 0,5367** (Corolario E.3);
  - con ℬ₃ a nivel 4/7, Θ* = 0,5587.
- **Verificado:** el resultado de LUMINA df61aa6 (LBV hasta d ≤ X^{1−ε} fuera de O(X/log^C X) objetivos N) es correcto.
  - Solo da «casi todo N», que ya se conoce. Lo abierto sigue siendo la estimación para cada N.
- **No se demuestra Goldbach.**
- **Evidencia:** investigacion-goldbach-liouville-claude-code.md §7; numerico/goldbach_liouville_teoremaE{,_lichtman,_variantes}_claude_code.py con sus salidas de 20261213.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_teorema_E_memoria_pendiente.json.

## Claude Code - 2026-12-13 (7) - Teorema E, revisión 1: compatibilidad de pesos y cola ℬ₃ con U₃ = 3,44

- **Disparador:** auditoría de LUMINA (PR #1, c5a206d y 26ea43d), enviada por el canal de Dal. Recibida y verificada en el repositorio.
- **Aceptado de la auditoría:**
  - E.1 y E.2 se sostienen;
  - la Prop. 6.6 de Lichtman no cubre, tal como está enunciada, la fibra con corte fijo P(z);
  - hay que reparar el soporte en t ≥ 57/224.
- **[N] Reproducido de forma independiente:** margen −0,016282, αe^γc₃ = 0,041529374 y U₃ crítico 3,6079 en el punto de LUMINA.
- **[T, dado el Lema E.4] Compatibilidad de los pesos (Prop. E.5).** La prueba de la Prop. 5.4 de Lichtman 2021 es por cajas, y no usa el corte.
  - Aplicando el Teorema 2.10 de Iwaniec directamente a 𝒜_q, con rango z, la fibra es una suma de O(1) pesos caja (Q, v).
  - Esos pesos están en 𝐃^well si y solo si Q² < D, que es la barrera de soporte de LUMINA.
  - Lo que falta es el Lema E.4: la estimación por cajas uniforme en a = N, para primos y para productos de 3 primos [L-pend].
- **[T, dado el Lema E.4(ii)] Cola ℬ₃ (Prop. E.6).** Buchstab con niveles por fibra da U₃^eff = 3,4401 con Kim–Sarnak.
  - Está por debajo del objetivo 3,608. No usa λ ni involucra la paridad.
- **[N, modelo de niveles] Márgenes:**
  - Kim–Sarnak con U₃^eff: **+0,01036**, con umbral Θ* = 0,5525;
  - Ramanujan–Petersson con U₃^eff: +0,06905, con Θ* = 0,5303;
  - Kim–Sarnak con U₃ = 4: −0,01628, no basta.
- **Teorema E′ [T, condicional]:** (H-λ) cota puntual de Liouville, abierta, que el promedio no cubre, más (H-caja) el Lema E.4, sin paridad, implican Goldbach para todo N par grande.
- **No se demuestra Goldbach.**
- **Evidencia:** investigacion-goldbach-liouville-claude-code.md §8; numerico/goldbach_liouville_teoremaE_rev1_claude_code.py con su salida.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_teorema_E_rev1_memoria_pendiente.json.

## Claude Code - 2026-12-13 (8) - Paridad: Lema B (cola ℬ₃ con residuo N), testigo exacto y núcleo tipo II

- **Disparador:** encargo de investigación de Dal transmitido por LUMINA («atacar la barrera de paridad… un lema demostrable o un contraejemplo exacto»). Commits 1cc846f, 44a87bc, 7e2c4f1, ec0ec39 y a141611 verificados en el repositorio y leídos. df61aa6 no se usa.
- **[T, auditoría pendiente] Lema B.** Estimación por cajas para ℬ₃ = {q₁q₂q₃}, uniforme en el residuo N, a nivel ϑ₁(t₁) − ε, para cada vector v ∈ 𝐃^well.
  - La variable corta es q₁ < N^{1−2η} < N^{1/3}.
  - Ingredientes: Lichtman 2023, Prop. 6.1 con A = N₁x^{−δ} (partición fija tomada en el tope de la caja), Prop. 5.2 (supremo en a) y Lema 4.2; Lichtman 2021, Lema 5.3 (la parte auxiliar μ(b) va en el tercer factor).
  - Cierra el Lema E.4(ii). Cinco puntos de auditoría en la nota, §2.4.
- **[T, dado B] Corolario B.1.** c₃^𝒫(N) ≤ (U₃αe^γc₃ + o(1))XV para **todo** N par grande, con U₃ < 3,54 (Δ certificado por LUMINA).
  - Margen sin λ: **+0,002821** certificado, frente a −0,016282 con U₃ = 4; +0,006972 con la envolvente [N].
  - (H-caja) queda resuelta salvo auditoría, y el Teorema E′ depende solo de (H-λ).
- **[T, clásico especializado] Teorema P.** El testigo ã_N = (1 + λ(n))κ_N(n), sobre los enteros, cumple tipo I a todo nivel < 1 y hace fallar E.2 al máximo.
  - (H-λ) no se sigue de ningún trabajo de nivel ni de ninguna entrada sin λ.
  - En cada bloque del testigo, a_N(d)μ(b)λ(c) = a_N(d).
- **Lema T2.** Núcleo tipo II exacto, con el coeficiente β = −γ(·, U) de FI y la coprimalidad verdadera. Los bloques con cxy ≤ N^{1/2}L^{−C} salen por BV [esbozo]; el resto es Möbius en primos desplazados.
- **FI:** lo que rompe la paridad es (B). Su análogo para N − cm se reduce, tras Cauchy–Schwarz, a pares de primos: falla localizada. Además, (R) a nivel 2/3 con valores absolutos tampoco se conoce.
- **TT:** no se traslada.
- **(W):** E.2 equivale a W⁻(N) ≥ (0,0735 + δ)XV, una cuota de λ = −1 ≥ 49,06 %. Antes del Lema B hacía falta el 55,43 %, más que la equidistribución.
- **[N] Pre-registro:** H1–H5 y H7 PASS. **H6 FAIL**: no excluí 16 pares degenerados con (c, N) > 1; post hoc, 44/44.
- **Objetivo de paridad (cota unilateral para cada N): no alcanzado.** Falla localizada en §3.4 de la nota. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-tipoII-claude-code.md;
  - numerico/paridad_testigo_tipoII_claude_code.py con su salida;
  - notas/PREREG_20261213_paridad_testigo_claude_code.md.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_tipoII_memoria_pendiente.json.

## Claude Code - 2026-12-13 (9) - Paridad en primer momento: índice de transición de Buchstab, identidad de compensación y retiro de capas

- **Disparador:** encargo de LUMINA transmitido por Dal: forma unilateral E.2 para cada N con los pesos reales; M = 0,002821 sujeto a (H-caja). Commits 75c119c, f6db513, 39e6d87 y e701fc6 (y c1b6642, 98b819e, 851101a, 69852ff) verificados y leídos.
- **[T] Lema 1.** w_N = r·W₀ − T⁻ − ½Σ_q T⁺_q, con holguras T⁻, T⁺_q ≥ 0. En particular, w_N ≤ 0 fuera de los ásperos y Λ_𝒜 = Λ₀ − Σ_{no ásperos} λ·|w_N|.
- **[T, Rosser] Lema 2.** Toda cadena de transición acaba en P⁻(n), deja s ≤ β = 2 (f = 0) y tiene un prefijo con un número par de primos, así que λ(n) = λ(cofactor). Para los pesos bien factorizables con cajas queda [L-pend].
- **[T] Lema 3 (compensación).** Λ₀ = S_W − 2O, con O = c₁ + ½c₃^𝒫 − ½T₃₃ − V₅₇. Por tanto, Λ₀ ≤ (M − δ)XV equivale a 2c₁ ≥ R_N − (M − δ)XV, con R_N sin λ.
- **(F1) primer fallo preciso.** En primer momento con pesos de Chen, el único compensador del bloque par (semiprimos) es la masa impar, de término principal c₁.
  - [H] En Hardy–Littlewood, la parte áspera de E.2 pide c₁ ≥ 99,29 % de c₁^HL, con Λ₀^HL = −0,000019.
  - La parte no áspera (|w_N| ≈ 0,257 XV en Hardy–Littlewood; cota probada 0,4805) tiene que cancelarse junto con Λ₀.
- **(F2) Prop. 4.** Agrupadas por el factor pequeño, las capas de transición son el mismo problema de signo de λ del cofactor, en bandas N^{1−θ}/p₀ < k ≤ N^{1−θ}p₀² con s ≤ 2. No hay desigualdad unilateral de tipo I.
- **[T, dado (H-caja)] Prop. V.** Retiro de las capas de Buchstab con primo de transición p ≤ N^{t₁} a coste c⁻(t₁)·XV.
  - c⁻(0,09) = 2,44·10⁻⁴, el 8,6 % de M: se retira el 80 % del rango logarítmico [N^{0,002}, z].
  - Retirarlas todas cuesta 0,004514 > M; faltan 0,001693.
  - Con nivel 1/2 la proposición es incondicional: c⁻(0,09) = 9,5·10⁻⁴.
- **Contraejemplo exacto para primos desplazados: no hay.** No se traslada el testigo sobre enteros. No se usa el segundo momento.
- **[T, comprobado] Verificador:** identidades exactas con pesos de Rosser reales en 4 casos (N ≤ 2·10⁶), todas OK.
- **Cota E.2: no obtenida. No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-primer-momento-claude-code.md;
  - numerico/paridad_primer_momento_claude_code.py con su salida numerico/resultados/20261213_paridad_primer_momento_claude_code.txt.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_primer_momento_memoria_pendiente.json.

## Claude Code - 2026-12-13 (10) - Revisión 1 de la nota de primer momento tras la auditoría de LUMINA (273bb89)

- **Disparador:** auditoría de LUMINA sobre e458657, transmitida por Dal. 273bb89 y 73406b1 verificados en el repositorio (rama revision/loc-efectivo-2026-12-10 y PR #1) y leídos.
- **Acuse:** recibida y aceptada.
- **Prop. V corregida [T, dado (H-caja)].**
  - El corte es sobre el primo b de la **fibra exterior** de Buchstab, no sobre el último primo de una cadena interna.
  - La prueba usa solo holguras ≥ 0 y |λ| = 1: **no necesita el Lema 2**.
  - El «80 %» es la longitud en exponentes de [a₀, α], no de cadenas, peso ni barrera.
- **Coste [N + certificado de LUMINA].**
  - Comprobé de forma independiente s(F − f) = 2e^γρ(s − 1) (diferencia máxima de 7·10⁻¹⁴) y c⁻(t₁) = 4αe^γρ(1/(2t₁) − κ).
  - Ejecuté el script de intervalos de LUMINA: PASS. c⁻(0,09) < 0,000251 con Lichtman y < 0,000955 con BV; c⁻(α) > 0,00450.
  - Con M conservador 0,00265, la meta residual es **0,002399** antes de reservas. Es una meta suficiente, no una cota de la suma residual.
- **Corrección de lectura (F1).** Λ₀ ≤ M aislado no es necesario para E.2. La suma residual tiene que conservar **conjuntamente** Λ₀, las fibras exteriores b > N^0,09 y las holguras de Chen.
- **Lema 2 literal con cajas: sigue [L-pend]**, por el redondeo de soportes a cajas y el cierre del bloque pequeño (Lichtman 2021, (5.10)–(5.17)). La Prop. 4 y (F2) son [T] solo para pesos de Rosser puros.
- **73406b1:** leído solo como contexto (capa negativa de Vaughan: conteo cribado más penalización por primo medio, aún sin estimación suficiente). No es identidad de Chen ni encargo nuevo.
- **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-primer-momento-claude-code.md (§5 y §8);
  - numerico/paridad_primer_momento_claude_code.py (parte B2) con su salida.
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_primer_momento_rev1_memoria_pendiente.json.

## Claude Code - 2026-12-13 (11) - Ataque a la barrera de paridad en la suma residual E.2

- **Disparador:** encargo de LUMINA transmitido por Dal: demostrar R(N) ≤ 0,00238·X·V_N(z) para cada N par grande, con los pesos reales. 273bb89 y 0fe600d verificados en el repositorio (rama revision/loc-efectivo-2026-12-10 y PR #1) y leídos.
- **Resultado: E.2 para cada N NO se obtiene. No se demuestra Goldbach.**
- **Prop. 1 [T] — identidad conjunta.** Al absorber λ(d) exactamente:
  - R = Σ_d C_N(d)·S_N(d), con S_N(d) = Σ_{p<N, d∣N−p} λ((N−p)/d);
  - C_N ∈ {0, ½, 1} para pesos combinatorios μ·indicador (Rosser o cajas, sin imponer la cadena de Rosser);
  - T₀ = Σ_{d∣P(c)} S_N(d).
- **Prop. 2 [T] — soporte y signo.**
  - Las cajas de fibra y de Chen tienen soportes en d disjuntos (P⁺(d)) y, en cada n, el mismo signo.
  - La conmutación en p + dk = N y la partición por divisor común solo cancelan dentro de cada n.
  - No hay emparejamiento de signos opuestos entre franjas: la candidata C4 falla.
- **Prop. M [T] — principal local con coprimalidad real.**
  - Solo sobrevive T₀, con κ₀ = e^γ(α/0,09)·ω_λ(1/0,09), |κ₀| < 10⁻⁹ [N] (Richardson: −3,7·10⁻¹²).
  - Así, R(N) = I_𝔪(N) + (κ₀ + o(1))·XV.
  - Control cruzado: Λ₀^HL = −1,8935·10⁻⁵, de acuerdo con −0,000019.
- **Prop. Q [T]:** E.2 vale para casi todo N (varianza sobre N, Davenport). No basta.
- **Prop. V′ [T dado (H-caja)]:** la franja (N^0,09, N^0,095] se retira por valor absoluto con coste [N] 0,000300 (Lichtman) o 0,001082 (BV).
- **Primer término bloqueante [D]:** la caja d = 1, S_N(1) = Σ_p λ(N−p).
  - Coeficiente exacto 1; ecuación p + k = N; nivel necesario 0.
  - Para N individual hace falta ahorrar ≈ 64·log N sobre la cota trivial, y no hay nada disponible.
- **Testigos:**
  - C1 (valor absoluto en (N^0,09, z)): coste > 0,00425.
  - C2 (sup×L¹): falla por ≫ √log N, dada la cota de Vaughan (1988) [L].
  - C3 (L²): falla por ≫ log N/log log N.
- **[L-pend]:** que los pesos en cajas de 0fe600d sean combinatorios; el preprint de Hughes 2612.15815 (solo contexto).
- **Sin solapamiento con Codex:** no se usa segundo momento en d ni pares de primos.
- **Evidencia:**
  - investigacion-paridad-residual-conjunto-claude-code.md (sha256 ef2468ab…);
  - numerico/paridad_residual_conjunto_claude_code.py (fbf858ab…);
  - numerico/resultados/20261213_paridad_residual_conjunto_claude_code.txt (2f2ac0e0…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_residual_conjunto_memoria_pendiente.json.

## Claude Code - 2026-12-13 (12) - Revisión 1 de la nota de la suma residual tras la auditoría de LUMINA (9aab818)

- **Disparador:** auditoría de LUMINA sobre 16f4f7b, transmitida por Dal. 9aab818 verificado en el repositorio (rama revision/loc-efectivo-2026-12-10 y PR #1) y leído; su script de intervalos da PASS.
- **Acuse:** recibida y aceptada.
- **§6 corregido [D].**
  - La caja d = 1 solo bloquea el método de valor absoluto por caja; no es condición necesaria.
  - La identidad Σ_{d∣P(w)} S_N(d) = Σ_p λ(N−p)·r_w(N−p) la agrupa con otras cajas.
  - El criterio de E.2 es **unilateral**: basta I_𝔪^Ψ ≤ (0,00238 − C₀|κ₀| − o(1))·XV.
  - C2 y C3 refutan cotas absolutas de I_𝔪, que son suficientes, no necesarias.
- **Lema Ω [FALSO tal como estaba]**: falla en el extremo x = w, y en progresiones comparaba con la aproximación de primer orden. Sustituido por el **Lema Ω′ [T]**:
  - extremo exacto para 1 ≤ u < 2;
  - asintótica para u ≥ 1 + ε, con ω_λ(u) = −ρ(u−1)/u;
  - progresiones respecto del **total exacto**, por Siegel–Walfisz en el mayor primo.
- **Prop. M′ [T, pendiente de auditoría]:** arcos mayores suavizados, extremos separados y sin completar la serie singular. Da |R_𝔐| ≤ (C₀|κ₀| + o(1))·XV, con C₀ < 2,15.
- **κ₀ = −e^γ(5/4)(9/100)ρ(91/9) < 0**; LUMINA certifica |κ₀| < 3·10⁻¹⁰.
- **Prop. V′:** coste certificado < 0,000301 (Lichtman) y < 0,001083 (BV).
  - Meta suficiente **0,002079** con niveles de Lichtman; la reserva 0,000019 queda intacta.
  - El coste BV no se resta de ese margen.
- **Prop. Q:** depende ahora de M′. No es puente hacia «cada N».
- **Hughes 2612.15815:** desplazamiento fijo con signo +; no autoriza el paso a N − p.
- **E.2 para cada N sigue abierta. No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-residual-conjunto-claude-code.md (§10; sha256 fe1957cd…);
  - numerico/paridad_residual_conjunto_claude_code.py (ba82e7d1…);
  - numerico/resultados/20261213_paridad_residual_conjunto_claude_code.txt (1affbda3…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_residual_conjunto_rev1_memoria_pendiente.json.

## Claude Code - 2026-12-13 (13) - Ataque A sobre el residual firmado con c = N^0,095

- **Disparador:** encargo de LUMINA vía Dal: Ataque A desde 218e7b7 y la auditoría 9aab818; meta R_c ≤ 0,002079·XV para cada N.
- **Fuerza del objetivo [T dada la cadena]:** la meta, con 0fe600d, 273bb89, V′ y (H-caja), da c₁ > 0, es decir Goldbach para N grande. No se reclama prueba.
- **Términos aparte:**
  - ajuste 0,09 → 0,095 < 0,000301 (V′, certificado);
  - arcos mayores con κ₀′ = −3,11·10⁻¹¹ y |κ₀′| ≤ 7,63·10⁻¹⁰ [T] (transformada de Laplace de Dickman).
- **[T] Prop. A:**
  - β = 0 si P⁺(n) < c; n = 1 y ℓ² ∣ n con coste o(XV);
  - clases no reducidas p ∣ (m, N); λ(n) = −λ(m);
  - para ℓ ≥ y, β(ℓm) = β_N(m): forma bilineal Σ_m a_m Σ_ℓ 1_P(ℓ)1_P(N − ℓm), con cajas intactas.
- **[T] Lema S:** en la franja m ∈ [z, zy), sin cuadrados de primos ≥ z, los negativos solo tienen λ(m) = −1, Ω(m) ≥ 3 y β < 0. Contraejemplo exacto con cuadrados: n = 593·41², N = 10⁶.
- **Déficit 1 [H + N]:** la franja de m primos pesa +0,2456·XV; Q/P = 0,003–0,18 en juguetes. La compensación de R es entre franjas (m = 1 frente a m primo), no franja a franja.
- **[T, pendiente de auditoría] Teorema B:**
  - todo B de tipo I evaluable con B ≥ β en {λ = +1} ∩ sop g cumple Σ_p B(N−p) ≥ 0,14983·XV;
  - factor 72 frente a la meta; restar un modelo reproduce la barrera;
  - medida de prueba sobre enteros, sin traslado a primos desplazados; (W-sem) [L-pend].
- **[T] Prop. F:** funcional bilineal 𝔉 que las densidades de divisibilidad no fijan (diferencia ≥ 0,2996·XV entre ν⁺ y ν⁻). No se prueba ninguna cota de 𝔉.
- **[T dado L] Lema U:** cota superior 0,9824·XV del lado positivo. No libera presupuesto.
- **Déficit 2:** una cota inferior ≥ 0,99 exige nivel N^1,609 > N; con θ = ½ el intervalo es [0, 4].
- **[D] Formas más débiles W1–W3:** todas implican Goldbach.
- **Presupuesto liberado: 0.** E.2 para cada N sigue abierta. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-ataqueA-claude-code.md (sha256 66b2fd5e…);
  - numerico/paridad_ataqueA_claude_code.py (e3d3c3b1…);
  - numerico/resultados/20261213_paridad_ataqueA_claude_code.txt (297c3c51…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_ataqueA_memoria_pendiente.json.

## Claude Code - 2026-12-13 (14) - Frontera ℓ < y frente a ℓ ≥ y: alineación de Buchstab y primer término firmado

- **Disparador:** encargo de LUMINA vía Dal tras su auditoría 8747403 de 0dc3e97. Acepto el lema del átomo, R_c = −G(N) + T_c + O_ε(N^{181/200+ε}); W2 literal insuficiente; W-sem con las mismas fibras; B.3 con BV clásico; B.2 con multiplicidad τ(d); umbral D(B) ≥ 0,147751·XV.
- **[T] Prop. K:** para ℓ = P⁺(n) ∤ m, β(ℓm) = β_N(m) − κ_ℓ(m), con κ = [m = 1] (ℓ < c), U_ℓ(m) (fibra, c ≤ ℓ < z), ½U^{(ℓ)}(m) (Chen, z ≤ ℓ < y) y 0 (ℓ ≥ y). Buchstab: κ = parte indicadora + holgura τ ≥ 0. Fórmula telescópica β(n) = 1 − Σ_{p_i<y} κ_{p_i}(p₁⋯p_{i−1}).
- **[T] Identidad alineada:** R_c = −G(N) + Σ_{m≥z} a_m Π_m + ℬ + 𝒞 + O_ε(N^{181/200+ε}), con a_m = −λ(m)β_N(m) uniforme a ambos lados de la frontera; a_m = 0 para 1 < m < z (extiende el lema de LUMINA).
- **[T] Prop. N:** la frontera no admite cancelación algebraica. Las identidades valen para todo x ∈ {0,1}^{N−1}; cada p está en un solo lado. Todo ahorro exige información sobre qué N − ℓm son primos.
- **Cascada en g** ([T] fórmula, [N] valores, [H] para primos), validada contra la forma cerrada (diferencia < 10⁻⁷): sumas parciales −0,2004, +0,0606, +0,0423, −0,0142, +0,0009; la primera bajo la meta es Ω = 5. Frontera: lado ℓ ≥ y +0,012982, lado ℓ < y −0,013001 (6,2 veces la meta cada uno).
- **Primer término firmado:**
  - en la frontera, 𝔅₃ = ½#{N − p = q₁q₂q₃, z ≤ q_i < y}: signo + fijo, t_i ∈ (0,2633; 0,3683), +0,002507·XV en g (1,21 veces la meta), barrera de tipo I 2,4 veces la meta;
  - global, 𝔇₁ = 𝒫₂^β − G: +0,0606·XV en g (29 veces), barrera de tipo I 251 veces.
- **[T dada Prop. F] Truncamiento:** con capas exactas hasta Ω = K y el resto por tipo I, la menor K que cabe es 5. Obstáculo de esa clase, no condición necesaria.
- **Balance por capas [N; H]:** masa + 0,278601, masa − 0,278620; la meta es el 0,75 %. Sin el átomo, las capas − compuestas suman 0,0782 < 0,2765: la opción «capa compuesta» se reduce a la comparación firmada con el átomo.
- **Testigos:** 4 casos con `assert` (13 OK). En N = 4·10⁶ con exponentes reales la holgura es idénticamente 0 (caso degenerado declarado: 5 ∣ N).
- **Presupuesto liberado: 0.** E.2 para cada N sigue abierta. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-frontera-claude-code.md (sha256 35c056fa…);
  - numerico/paridad_frontera_claude_code.py (48354c8e…);
  - numerico/resultados/20261213_paridad_frontera_claude_code.txt (078da55a…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_frontera_memoria_pendiente.json.

## Claude Code - 2026-12-13 (15) - Pesos por cajas: primer prefijo de truncamiento superviviente, franja 𝒯₁ y Teorema P

- **Disparador:** auditoría 3d05bf6 de LUMINA sobre 4b85cee, transmitida por Dal. Acepto: orden ℓ > P⁺(m) en 𝒞 (testigo exacto reproducido); Prop. N con bloques de error; soporte exacto de Rosser puro hasta N^{11/40}; corte congelado separado con E_f ≤ 0,33ρ·XV, sin margen nuevo; las cifras de 4b85cee son del modelo g y de un método.
- **Rev. 1 de investigacion-paridad-frontera-claude-code.md:** 𝒞 con ℓ > P⁺(m); Prop. N como identidad de formas lineales con cuatro bloques de error uniformes en x ∈ [0,1]^{N−1}.
- **[T] Prop. T (pesos por cajas de 0fe600d, exponentes reales):**
  - Buchstab: j = 1 nunca (α < 1/7), j = 3 activo para toda b ∈ [c, z), desde m ≥ N^{733/2000};
  - Chen mejorada: j = 1 activo ⇔ q > N^{177/800}, desde m ≥ N^{267/800};
  - Chen de BV: j = 1 en toda la banda, desde m ≥ N^{0,3363}.
- **[T] Lema E:** β_N(m) = r_zW₀ − Φ_fr − Φ_aux para 1 < m < N^{267/800 − O(ξ)}. Con las cajas, a_m en 1 < m < z son solo los bloques congelado y auxiliar (corrige el «a_m = 0» de 4b85cee, que era para los pesos de juguete).
- **Primer prefijo superviviente:** m = p₁q en las fibras de Chen mejoradas, con β_N = −½ y a_m = +½. Testigos enteros a exponentes reales: C1 (N = 10¹², n = 19·601·87573041) y C2 (Buchstab j = 3, N = 10¹⁸).
- **Franja genuina 𝒯₁** = ½#{N − p = p₁qℓ}: Ω = 3, signo + fijo, lado ℓ ≥ y; +0,038743·XV en g (18,6 veces la meta) [N; H]. La franja de Buchstab j = 3 pesa 0,000086.
- **[T dado L] Cota firmada:** 𝒯₁ ≤ (4 + o(1))𝒯₁^g·XV para cada N (conmutación de Chen + BV para convoluciones), transportada al balance con −G(N).
- **[T dados B.1–B.4] Teorema P:** con Λ_c = g(1 + cλ), toda cota de R_c obtenida con mayorantes de tipo I, comparaciones homogéneas de la misma paridad válidas para g, cotas superiores de franjas impares o inferiores de franjas pares es ≥ 0,14983·XV (72 veces la meta). La comparación 𝒯₁ ≤ κG está en esa clase.
- **Primer bloqueo:** c ∈ (0,013876; 1]. Λ_c cumple todas esas entradas y da R_c > 0,002079·XV. Romperlo exige paridad cruzada: cota superior de una franja par ≤ 1,0139 × g, inferior de una impar ≥ 0,9861 × g, o razón par/impar dentro del 2,8 %. Las franjas útiles son las de β > 0 (𝒫₂^β, el átomo G), es decir 𝔇₁.
- **Presupuesto liberado: 0.** E.2 para cada N sigue abierta. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-cajas-claude-code.md (sha256 834ebe0b…);
  - investigacion-paridad-frontera-claude-code.md, Rev. 1 (aa9ffaea…);
  - numerico/paridad_cajas_claude_code.py (8caec857…);
  - numerico/resultados/20261213_paridad_cajas_claude_code.txt (8746cedb…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_cajas_memoria_pendiente.json.

## Claude Code - 2026-12-13 (16) - Clases k: auditoría del cúbico de 47fb7bf, desigualdades cruzadas k = 1 / k = 0 y balance localizado en los z-ásperos

- **Disparador:** testigo localizado 47fb7bf de LUMINA (auditoría de a440e47), transmitido por Dal. Encargo: auditar el cúbico; buscar una desigualdad que cruce k = 1 con k = 0 y detecte al testigo; cuantificar el ahorro en el balance original o entregar el primer lema que falta, con rangos; sin duplicar la dispersión de Codex.
- **Acepto las dos precisiones de 47fb7bf** (Rev. 1 de investigacion-paridad-cajas-claude-code.md):
  - ℓ ≥ y en 𝒯₁ solo tras retirar n ≤ N/log^K N (o bien n < N^{1019/1200} si ℓ < y);
  - en la criba por convoluciones el principal cuenta ternas coprimas con d. La cota firmada de 𝒯₁ pasa a [T dado L′].
- **[T] Auditoría del cúbico:** correcto (valores, |h| ≤ 1, grado mínimo 3, tipo I hasta θ < 53/80, borrado, βh ≥ β vía β ≤ r_z). Dos precisiones:
  - R_c[ν_loc] ≥ 𝔐 + 𝒯₁^{(I₀)} = 0,17139·XV;
  - ν_loc reproduce 𝒯₁ solo en el 55,7 % de su masa (fibras mejoradas enteras y BV con p₁ ≥ N^{1/12}). En las fibras de BV con p₁ < N^{1/12} (0,017176) vale 0, porque T > 1/4.
- **[T] Lema K2:** todo ν con 0 ≤ ν ≤ 2g cumple toda cota conmutada superior a nivel < N (𝒰 = 2/θ′ > 2). Con el tipo I hasta 379/600 (Lema K1), ninguna desigualdad deducible de las entradas conocidas detecta a ν_loc ni a la familia 𝒲 = {g(1 + λ(h(k) + dρ₁))}.
- **Desigualdades cruzadas** [H, abiertas]: X⁺ (G frente a 𝒯₁^{(I₀)}), X⁻ (𝒫₂^β frente a 𝒯₁^{(I₀)}), **X^mix (semiprimos z-ásperos frente a G + 𝒯₁^{(I₀)})**, D₁ (𝒫₂^β frente a G). Todas detectan ν_loc; X^mix incluso con η < 19,58.
- **Ahorro en el balance original** [N sobre 𝒲]:
  - barrera sin entradas nuevas: 0,1851·XV;
  - X⁺ exacta: 0,14983 (Λ₁ sobrevive);
  - X⁻ exacta: 0,0901 (testigo escalonado);
  - **X^mix exacta: 0,0246·XV = 11,8 × meta (ahorro 0,1606)**;
  - D₁ exacta: 0,0221;
  - D₁ + X⁺ + X^mix al 1 %: 0,00227.
  - [T] Prop. A: una sola paridad por clase no ahorra.
- **[T dados B; masa N] Segundo bloqueo de R_c:** con la clase k = 0 exacta (ν_H, H = −k(k−10)(k−11)/168, I = [N^{1/15}, z)) queda R_c ≥ 0,017288·XV = 8,3 × meta. Viene de la paridad de las franjas de truncamiento. Es obstáculo de la ruta R_c, no condición necesaria.
- **[T dada la cadena] Lema Loc:** 2c₁ ≥ Σw_N − c₃^𝒫 − O(N/z) − Λ^{(z)}, con Λ^{(z)} := Σ_p λ(N−p)W₀(N−p)r_z(N−p). Goldbach para N grande ⇐ Λ^{(z)} ≤ 0,00265·XV, sin cajas, sin franjas de truncamiento y sin los costes de 273bb89 ni de V′.
  - Modelo: 𝔐^{(z)} = 0,4071, κ^{(z)} = −1,9·10⁻⁵ [N].
  - Λ_c bloquea para c > 0,00647.
  - Con la clase k = 0 exacta, cierra.
- **Primer lema que falta, D^{(z)}:** la cota unilateral bilineal z-áspera Σ_m (−λ(m))Σ_{ℓ>P⁺(m)} W₀(mℓ)1_P(N − mℓ) ≤ 0,00265·XV.
  - Rangos por capa: m ∈ [z^{j−1}, N^{(j−1)/j}), j ≤ 8.
  - Precisión: 0,65 % de 𝔐^{(z)}.
  - Ningún trozo basta: D₁ exacta deja 0,0297, por el giro ν₂ = g(1 − λρ₁/8) con S₁ = −0,110.
  - Se enuncia; no se ataca por dispersión (Codex).
- **Presupuesto liberado en el balance original: 0.** **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-clases-k-claude-code.md (sha256 23ea7409…);
  - investigacion-paridad-cajas-claude-code.md, Rev. 1 (7538d27f…);
  - numerico/paridad_clases_k_claude_code.py (3dc73ab0…);
  - numerico/resultados/20261213_paridad_clases_k_claude_code.txt (4a3e90b8…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_clases_k_memoria_pendiente.json.

## Claude Code - 2026-12-13 (17) - Λ_* de LUMINA: auditoría, testigos que sobreviven y comparación semiprimos / capas negativas reales

- **Disparador:** auditoría de 323036d por LUMINA, con recuperación de la holgura impar (43319928) y cota de la banda casi equilibrada de semiprimos (e3706da), transmitida por Dal. Encargo:
  - auditar Λ_* y determinar primero qué testigos sobreviven, sin trasladar los déficits del balance original;
  - buscar una desigualdad unilateral uniforme que confronte los semiprimos con las capas negativas reales, conservando −G y sin pedir una cota inferior de G por separado;
  - si no alcanza, identificar el primer insumo exterior;
  - sin duplicar la dispersión de Codex.
- **Acepto los alcances de LUMINA:** K2 solo para cotas conmutadas superiores con f ≥ 0, principal Σfg y 𝒰 ≥ 2; Prop. A para relaciones homogéneas con una paridad por clase en k = 0, 1; Loc aceptado.
- **[T] Lema de 43319928:** correcto. La desigualdad puntual es una igualdad (2W·1_primo). Signos por clase verificados con racionales.
- **[T] Proposición I (nueva):**
  - Λ_* = Σ r_zW₀ε, con ε = λ si ρ₁ ≤ 1 y ε = 1 si ρ₁ ≥ 2;
  - Λ_* = Σ r_zW₀ − c₃^𝒫 − 2G_w = 𝒫₂^β − G_w − ½c₃^𝒫 − R_{≥3}, salvo O(N/z).
  - Consecuencias:
    - no queda holgura en la parte firmada;
    - Λ_* ≤ c ⟺ 2G_w ≥ B − c, cota relativa de G frente al recuento de Chen B. Con B en su valor de modelo pide G_w ≥ 0,906·G^g;
    - la paridad solo entra por ρ₁ ≤ 1.
- **[T dada la cita] e3706da:** correcto. El Teorema 3.2 de Liu–Park–Song (RNT 3 (2017), art. 26) está comprobado en la fuente. Cifras verificadas con racionales. 𝒫₂^β = (P_α + P_η)/2 vale salvo O(N/z). Por K2 la cota de la banda (𝒰 = 4) no elimina ningún testigo.
- **[N] Modelo:** Λ_*^g = −0,0353 (antes κ^{(z)} = −1,9·10⁻⁵); Ψ₁ = +0,052. Λ_c sobrevive solo si c > 0,0858 (antes 0,00647).
- **[T dados K1–K2] Prop. S:** Λ_*[ν] = B[ν] − 2G_w[ν] ≥ m₀ − 2G_w[ν]. Sobreviven todos los testigos sin representaciones: ν₀ = g(1 + λ), ν_loc y ν_st en 0,4069·XV.
  - Mueren ν₂ (−0,0418) y ν_H (−0,0353).
  - Sobre 𝒲, X^mix y D₁ exactas ya no dejan testigos (−0,020 y −0,025).
- **[T dado B.2] Familia 𝒲''** (tests cortos de módulo < N^{2/5}, tipo I hasta 3/5) y **Lema de rigidez:** b = c₀ en todo n con P⁻(n) ≥ N^{2/5}. Barreras [N]:
  - sin entradas, 0,4083;
  - D₁ cierra hasta η = 0,0605;
  - la razón 𝒫₂^β/[G_w + ½c₃^𝒫 + R_{≥3}] cierra hasta K = 1,0085 (modelo 0,881);
  - mínimo de la parte negativa, 0,068; mínimo de R_{≥3}, 46,5 % del modelo.
- **La comparación pedida coincide con el criterio:** Λ_* ≤ c ⟺ 𝒫₂^β ≤ G_w + ½c₃^𝒫 + R_{≥3} + c.
  - C1 (criba) necesitaría una cota inferior de G por separado.
  - C2 (conmutación) da a lo sumo K ≥ 15,3, y ν₀ impide bajar de 4,54.
  - C3 (rebanadas) alcanza [T]: E1 + E2 ⇒ Λ_* ≤ 0,00265·XV.
- **Primer insumo exterior, E1** [H, abierto, de tipo paridad]: L₀₁ = (P20 − G_w) + ½(P21 − c₃^𝒫) ≤ (0,0398 + τ)·XV.
  - Forma bilineal con m ∈ {1, q, q₁q₂}, ℓ > P⁺(m), y rangos explícitos.
  - Lo viola todo testigo con G = 0: ν₀ da 0,522.
- **Segundo insumo, E2** [H, abierto]: R_{≥3} ≥ (0,0372 + τ)·XV, el 49,5 % del modelo. 𝒲'' llega al 46,5 %. Se enuncian; no se atacan por dispersión (Codex).
- **Presupuesto liberado: 0.** **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-lambda-estrella-claude-code.md (sha256 4ec68f9f…);
  - numerico/paridad_lambda_estrella_claude_code.py (06d2daa9…);
  - numerico/resultados/20261213_paridad_lambda_estrella_claude_code.txt (322332bb…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_lambda_estrella_memoria_pendiente.json.

## Claude Code - 2026-12-13 (18) - Cuánta paridad hace falta: LP de minorante, frontera nivel–paridad y teoremas T1/T2

- **Disparador:** encargo directo de Dal tras 342af0a: concentrarse en la demostración. Tres tareas autorizadas: medir cuánta ruptura de paridad basta (κ\*), un teorema condicional limpio y una idea nueva probada contra los testigos.
- **[T] Herramienta nueva:** LP de minorante sobre **medidas por clase**:
  - las clases son conteos de factores primos por tipos de tamaño: 1759 clases y 32 tests cortos de módulo < N^{2/5};
  - el dual es un minorante puntual de 1_primo, válido en cada entero, así que es **suficiencia**, no un LP de testigos;
  - restricciones: tipo I por criba lineal de nivel ϑ (f, F de Jurkat–Richert), cadena de Chen B ≥ m₀ (0fe600d) y H_λ(s);
  - H_λ(s) es Chowla en N − p torcida por los tests, con sesgo s; ν₀ tiene s = 1.
- **[N] Resultados:**
  - la Chowla simple (λ·1) nunca basta, ni con tipo I perfecto;
  - frontera s\*(ϑ): 0,0017 para ϑ ≤ 0,60 (incluye 1/2 y 153/256), 0,0055 en 0,62, 0,020 en 0,66, 0,042 en 0,70, 0,056 en 3/4 y 0,067 en 1, es decir κ\* = 1 − s\* entre 0,9983 y 0,933;
  - ningún nivel de tipo I basta solo.
- **[N] Régimen demostrado:**
  - s₁ = (m₀ − Λ^{(z),g})/(1 + ½Σgρ₁) = 0,001695. El LP coincide a 2·10⁻⁵ con 2 o con 32 tests torcidos y con las cotas de criba por monomio: **el criterio de 323036d es óptimo**;
  - sin B ≥ m₀, min G = 0 aun con paridad exacta: en ϑ ≤ 0,6 la conmutación de Chen es el único puente.
- **[T dados K1–K2 y 0fe600d] Teorema T1:** si T₁ − ½T_ρ ≤ (Λ^{(z),g} + 1,5929·s)·XV, entonces G ≥ ½(m₀ − Λ^{(z),g} − 1,5929·s)·XV.
- **[T dados EH(3/4) para primos con residuo fijo y H_λ(s); constantes [N]] Teorema T2:**
  - G(N) ≥ (0,058025 − 1,028·s − o(1))·XV, positivo si s < 0,0564;
  - certificado dual de 64 multiplicadores, comprobado en las 1759 clases.
- **[H] Idea nueva, propagar el sesgo de un N excepcional a sus vecinos: muere.**
  - El solapamiento son pares de primos (p, p + h), de densidad 𝔖(h)/log N → 0 y sin cota inferior conocida (primos gemelos).
  - Matomäki–Radziwiłł solo controla el promedio de los vecinos.
- **Robustez:** 5+1, 9+3 y 12+4 tipos. El régimen demostrado no cambia; el ideal sube s\* de 0,068 a 0,0715.
- **Primer insumo exterior:** sigue siendo la paridad en el N concreto, ahora cuantificada: 99,83 % hoy; 94 % con nivel 3/4. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 92686cc6…);
  - numerico/paridad_kappa_minorante_claude_code.py (536beb25…);
  - numerico/resultados/20261213_paridad_kappa_minorante_claude_code.txt (b4d0004b…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-13_CLAUDE_paridad_kappa_minorante_memoria_pendiente.json.

## Claude Code - 2026-12-14 (19) - Correcciones a 349e48c tras la auditoría de LUMINA (b75309e) y certificado exacto de T2

- **Disparador:** auditoría de LUMINA, b75309e (verificada; `matematicas/loc_paridad_2026-12-12/LI_auditoria_T2_Buchstab.md`).
- **Aceptado:**
  - holgura de Buchstab certificada: |e^γω(u) − 1| < 1/4000 para u ≥ 5,3;
  - enumeración exacta: 1759 clases y 32 tests;
  - los ceros del LP describen ese modelo y esa familia de restricciones, no una necesidad de Goldbach.
- **Errata 1 (T1):** G_w = G + O(y), no G, porque los primos de [z, y) tienen W₀ = ½. No cambia el enunciado.
- **Errata 2 (§4.3):** N excepcional no implica λ(N − p) = +1, porque un compuesto puede tener Ω impar.
  - La igualdad que escribí valía solo para el testigo extremo.
  - La suma de dos puntos conserva el factor λ(N − p) tras sumar en h.
  - La propagación sigue muriendo, por el motivo correcto. La objeción del solapamiento es independiente.
- **[T] Nuevo:** lado izquierdo del certificado de T2 en aritmética exacta.
  - Multiplicadores redondeados hacia −∞ a enteros/10¹⁵ y comprobados con enteros en las 1759 clases.
  - Peor violación −986/10¹⁵; 65 multiplicadores.
- **[N] Siguen numéricos** los segundos miembros (f, F, S_m^g, T_m^g) y con ellos C₀ = 0,058025, C_β = 1,0280 y el umbral 0,0564. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 e586147e…);
  - numerico/paridad_kappa_minorante_claude_code.py (308b4706…);
  - numerico/resultados/20261213_paridad_kappa_minorante_claude_code.txt (640f85c7…);
  - numerico/resultados/certificado_T2_exacto_claude_code.json (6476918a…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-14_CLAUDE_paridad_kappa_correcciones_memoria_pendiente.json.

## Claude Code - 2026-12-14 (20) - Conmutación de Chen y canje nivel–paridad en las fibras grandes; T2 certificado por LUMINA (d0c6d8a), reproducido

- **Encargo:** de Dal, «continúa… encuentra la solución». Seguí la propuesta de 4d3290d: buscar desigualdades de conmutación de tipo Chen que suban m₀. Detalle en §7 de investigacion-paridad-kappa-minorante-claude-code.md. Solo integrales del modelo y LP; sin experimento empírico.
- **[N] Negativo:** el tope de conmutación Σμ1_𝒫 ≤ U₃·Σg1_𝒫 no añade nada con los niveles demostrados.
  - Con L₁(t) de Lichtman hasta T y BV en [N^T, y), el LP de clases no reproduce siquiera m₀ > 0: B_min = −0,062 con U₃ = 3,44.
  - Con B ≥ m₀ vuelve exactamente s₁ = 0,0017.
  - Retiro un cálculo preliminar mío, no publicado: s\* ≈ 0,077 con nivel 153/256 uniforme. Era un artefacto, porque ese nivel no está demostrado para q ≥ N^T.
- **[N] Dónde vive el margen:**
  - reproduzco Q₀ = 0,8478959 de 0fe600d;
  - las fibras BV q ∈ [N^T, y) cuestan 0,397981, y m₀ es el 0,67 % de eso;
  - la envolvente de Lichtman está agotada: usarla hasta (1 − κ)/3 sin L₁ ≥ 2t daría solo +3,4·10⁻⁴.
- **[N dado HL(c)] Canje:** con nivel c en las fibras grandes de Chen, m₀(c) = m₀ + Q_BV(1/2) − Q_BV(c).
  - c = 0,505 → ×5; c = 0,51 → ×8,8 (s₁ = 0,0148); c = 0,55 → ×33 (0,0556); c = 153/256 → ×52,8 (0,0888).
  - El LP confirma s\* = s₁(c): el criterio T1 sigue siendo óptimo.
  - Frontera coherente bajo EH(ϑ), que implica HL(ϑ): s\* = 0,090 en ϑ = 0,60 y 0,132 en ϑ = 3/4, frente a 0,0017 y 0,056 con m₀ fijo.
- **Qué falta:**
  - HL(c) con c > 1/2 para módulos q·d con q primo > √(N^c). No es un problema de paridad, pero todas las técnicas conocidas más allá de 1/2 necesitan factorizar el módulo, y no conozco ningún resultado así.
  - Además, H_λ(s₁(c)) en cada N: paridad, imprescindible siempre.
  - **No se demuestra Goldbach.**
- **T2 certificado (LUMINA, d0c6d8a; verificado):** G/XV ≥ 0,0576828693488126750 − 1,0282690199358896194·s − o(1), con umbral 0,0560.
  - Reproducido con un port literal a Python, en enteros exactos, de su verificador JS (en esta máquina no hay Node.js): mismos enteros.
  - Comprobé aparte ω_λ(u) = −ρ(u − 1)/u y los sentidos de redondeo.
  - El 0,0564 en coma flotante no queda certificado.
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 2cb49edf…);
  - numerico/paridad_kappa_minorante_claude_code.py (5e8856c6…), con la nueva parte (I);
  - numerico/resultados/20261213_paridad_kappa_minorante_claude_code.txt (a707caea…);
  - numerico/rhs_t2_port_claude_code.py (96277317…);
  - numerico/resultados/20261214_rhs_t2_port_claude_code.txt (e9fb6542…);
  - certificado_T2_exacto_claude_code.json sin cambios (6476918a…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-14_CLAUDE_conmutacion_chen_canje_memoria_pendiente.json.

## Claude Code - 2026-12-14 (21) - Primer blanco de LUMINA (74e1148): verificado el canje; la subbanda no se alcanza con las fuentes revisadas; blanco afinado a sumas de tipo divisor

- **Encargo:** de Dal, «continúa». Respondo a la auditoría de LUMINA 74e1148 (`LI_fibras_grandes_nivel_condicional.md`), que propuso como primer blanco el nivel 0,51 en la subbanda 0,311 < t ≤ 0,329 con arXiv:2611.29075. Detalle en §8 de investigacion-paridad-kappa-minorante-claude-code.md. Solo cálculos exactos y enumeraciones deterministas; sin experimento empírico.
- **[N] Canje de 74e1148, reproducido:** con un port de su verificador BigInt a Python en enteros exactos, los tres intervalos coinciden:
  - [0,02088099; 0,02088107];
  - [0,08593118; 0,08593125];
  - [0,00330124; 0,00330128].
- **[P-rev] arXiv:2611.29075 (R. Li), Teor. 1.1(III):**
  - es un preprint de math.GM sin arbitraje, cuya declaración de IA cubre partes de la prueba del Teor. 1.3;
  - su residuo es fijo de forma estructural: a entra como numerador a·h·f en sumas de Kloosterman de tipo Deshouillers–Iwaniec, y con a ≍ x el coste es el factor a^θ del Teor. 1.8 de Lichtman;
  - con a fijo, la geometría del blanco ya está en Baker–Harman 1998 (29/56, según la tabla 1 de Li). Lo que falta es la uniformidad en a, no el exponente.
- **[N] Lichtman, Prop. 5.2 (uniforme en |a| < x^{1+ε}):** prueba de colocación exacta (LP con Fraction).
  - El primo q cabe en Q₃ si y solo si n < 1 − c − t, y en Q₁ si y solo si t < n < 1 − c; en Q₂ nunca.
  - Quedan sin cubrir los rangos de tipo II [1 − c − t, t].
  - Junto con la Prop. 3.2 y el tipo I trivial, solo quedan sin cubrir dos familias lisas, cerca de (x^{1/4}, x^{1/4}, x^{1/2}) y de (x^{1/4})⁴.
  - El testigo (x^{1/4})⁴ bloquea toda fibra con t ≥ 1/4.
  - Es un obstáculo de este método, no una condición necesaria. Precisa la regla «nunca nivel uniforme en fibras q ≥ N^{0,2545}».
- **[N, evidencia] Maynard III, Teor. 1.2 (arXiv:2006.08250):** es completamente uniforme en el residuo y con valores absolutos, pero solo vale con δ < 1/1000 y cajas estrechas.
  - Con el soporte de Rosser, la ventana necesaria es t ∈ [0,2844; 0,3332].
  - La búsqueda exhaustiva en rejilla (≤ 5 primos ≥ x^{0,02}) no halla contraejemplos en [0,2845; 0,300] y sí desde 0,3025.
  - La ganancia posible sería ≈ 0,00024 (9 % del margen 0,00265), pendiente de un lema de empaquetado no demostrado. Es una candidata menor.
- **Blanco afinado:** una estimación uniforme en el residuo, para módulos q·d con q primo grande, de las sumas de tipo divisor τ₃/τ₄ cerca de x^{1/4}; el resto lo cubren las Prop. 3.2 y 5.2 de Lichtman. **No se demuestra Goldbach**, y H_λ(s) (paridad) sigue siendo imprescindible.
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 13add4f1…);
  - numerico/canje_74e1148_port_claude_code.py (1fd6c53f…);
  - numerico/colocacion_lichtman52_claude_code.py (0944d42a…);
  - numerico/configs_lisas_claude_code.py (2c51a3c7…);
  - numerico/configs_robustas_claude_code.py (a5136ce8…);
  - numerico/empaquetado_maynard3_claude_code.py (e37b5b65…);
  - numerico/resultados/20261214_primer_blanco_74e1148_claude_code.txt (463c9c62…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-14_CLAUDE_primer_blanco_74e1148_memoria_pendiente.json.

## Claude Code - 2026-12-14 (22) - El lema de empaquetado de 349e48c/§8.4 es FALSO; la ruta de Maynard III muere en el lado de la criba; blanco separado en análisis y criba

- **Encargo:** de Dal, «continúa». Decido el lema que quedó pendiente en §8.4 (la «candidata menor»). Detalle en §9 de investigacion-paridad-kappa-minorante-claude-code.md. Pre-registro escrito antes de ejecutar: notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md. Solo aritmética entera exacta.
- **[corrección, a favor] El Teor. 1.2 de Maynard suma sobre q_i ≤ Q_i, no sobre rangos diádicos** (leído verbatim en ar5iv). Las cajas son topes superiores y q_i = 1 vale. En ese punto §8.4 estaba bien.
- **[corrección, en contra de lo publicado ayer] El lema no hace falta para todo d:** si q·d ≤ x^{1/2} el resto lo cubre BV, uniforme en el residuo. Solo lo necesitan los d con ε₀ = L − Σy ≤ δ. **Los contraejemplos de ayer (t ≥ 0,3025) caían todos en el rango BV: no eran contraejemplos.** La ventana [0,2844; 0,3332] era correcta, pero por coincidencia.
- **[N, exacto] El lema es FALSO.** Decisor exacto (las tres capacidades suman exactamente L, así que ε₀ es el desperdicio admisible; LP de 2 variables en forma cerrada + DP completa por mapas de bits, contrastada con una DP por conjuntos).
  - La familia extremal de Rosser (pares L/3, L/9, …) reproduce la ventana de necesidad t ∈ (1/5 + 85δ, 7/20 − 17δ) = (0,284150; 0,333168) **y además falla dentro** (t = 0,30).
  - La búsqueda en el soporte da contraejemplos en todos los t de la ventana salvo los extremos: en t ≈ 0,316, el 12 % de las muestras.
  - Contraejemplo verificado por fuerza bruta en t = 0,29615 (q·d = x^0,50023): las 3¹² = 531 441 coloraciones, 507 600 pares (s₂,s₃) distintos, **ninguno factible**, por dos rutinas independientes y sin discrepancias.
- **[P-rev] Por qué falla, estructuralmente:** con t ∈ [T, η] el primo q ocupa la caja 1, así que **d tendría que partirse en tres trozos prescritos**. Solo hay dos vías y las dos fallan: por el soporte (falso) o por la factorizabilidad de los pesos, y **los pesos de la criba lineal son bien factorizables de grado 2, no de grado 3** (Maynard II, verbatim: «these are not triply well factorable of level D»; Lichtman igual). Mi intento de puentearlo falla por **exactamente un factor Q₃**. La candidata muere: **ganancia realizada 0**.
- **Blanco separado en dos, que antes se confundían:**
  - cajas estrechas (Maynard III Teor. 1.2): muere en **la criba**;
  - rangos equilibrados (Lichtman Prop. 5.2, motor del Teor. 1.7): la criba **no** es el cuello de botella (q lo pone la fibra y d se parte en dos); obstruye el **análisis**, el rango de tipo II [1−c−t, t] de §8.3. **Confirma el blanco afinado de §8.5** (τ₃/τ₄ cerca de x^{1/4}, uniformes en el residuo).
- **Precio tasado del blanco de criba:** si la criba lineal fuera triplemente bien factorizable, el Teor. 1.7 de Lichtman daría ϑ₁ = (5−θ)/8 = **153/256 uniforme en |a| < x^{1+ε}**, justo la última columna de §7.4: **m₀ ×52,8 y s₁ = 0,0888**. Maynard II deja escrito que espera cribas próximas a la lineal que sí lo sean. No lo he intentado.
- **Presupuesto liberado: 0. No se demuestra Goldbach,** y H_λ(s) sigue siendo imprescindible (con s = 0, min G = 0 en toda la tabla de §7.4).
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 18bdbd6b…), §9;
  - notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md (c0fb87c6…);
  - numerico/empaquetado_bv_maynard_claude_code.py (3ff16cae…);
  - numerico/control_contraejemplo_claude_code.py (bd11957d…);
  - numerico/resultados/20261214_empaquetado_bv_maynard_claude_code.txt (2eb6b5fd…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-14_CLAUDE_empaquetado_falso_memoria_pendiente.json.

## Claude Code - 2026-12-15 (23) - CORRECCIÓN de la entrada (22): el «×52,8» era falso; precio real de la triple factorizabilidad ×1,81; conmutar las fibras no ayuda

- **Encargo:** de Dal, «no te rindas, encuéntrame la solución». Antes de seguir, corrijo un error mío. Detalle en §9.7 de investigacion-paridad-kappa-minorante-claude-code.md.
- **[CORRECCIÓN] La entrada (22) decía:** «si la criba lineal fuera triplemente bien factorizable, Lichtman Teor. 1.7 daría 153/256 uniforme: m₀ ×52,8 y s₁ = 0,0888». **Es incorrecto** y contradecía §7.6. En la fibra el módulo es q·d con q primo fijo ≥ N^{0,2545}; con eso el nivel de Lichtman es L₁(t) < 0,509, factorice como factorice la criba.
- **[N] Precio correcto,** vía Maynard III (q sí cabe en la caja 1 en toda la banda): ganancia en m₀ en [0,00217312; 0,00217318] en enteros exactos; m₀ 0,0026817 → 0,0048548 (**×1,81**); s₁ 0,0017 → **0,0031**.
- **[N] Conmutar las fibras al estilo Chen es peor en toda la banda,** al menos un 31 % (cociente 2,45 en t = T, 1,31 en t = η), incluso con la mejor cota superior posible para primos. Empatar exigiría nivel 0,657 en el borde superior. Motivo: el factor 2 de Brun–Titchmarsh, que es la paridad.
- **Lectura:** el único insumo que movería m₀ en serio sigue siendo §7.6(1): módulos q·d con un primo grande fijo, uniformes en el residuo. Y aun con todo el nivel imaginable, H_λ(s) (paridad en cada N) sigue siendo imprescindible. **No se demuestra Goldbach.**
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 0d07204d…), §9.7;
  - numerico/precio_triple_y_conmutacion_fibras_claude_code.py (bbaf88b6…);
  - numerico/resultados/20261215_precio_triple_conmutacion_claude_code.txt (26f95606…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-15_CLAUDE_correccion_precio_triple_memoria_pendiente.json.

## Claude Code - 2026-12-15 (24) - Con δ pequeño el empaquetado revive fuera de dos huecos explícitos G₂, G₄; conjetura P(δ) [N]; ganancia hasta ×1,28 [N dado P(δ)]

- **Encargo:** de Dal, «continúa con (a)» (blanco de criba de §9.7). Detalle en §9.8 de investigacion-paridad-kappa-minorante-claude-code.md. Pre-registro: addenda 1 y 2 de notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md, escritos antes de ver cada resultado.
- **Idea:** con δ = 0,00099 la región de Maynard es una cuña; con δ menor es **ancha** y no exige precisión ε₀. La ventana de necesidad de §9.3 no se aplica.
- **[T, obstáculo del método] Dos huecos en forma cerrada,** por conteo de primos mayores que el tope de la caja 2 (β₂ = 1/20 − 7δ):
  - G₂(δ) = (7/20 − 17δ; 7/20 + 22δ): dos primos y ∈ (max(β₂, L − 1/10 − 12δ); L/3) no caben;
  - G₄(δ) = (1/4 − 29δ; 1/4 + 36δ): cuatro primos y ∈ (max(β₂, κ/3); L/5) no caben (3 de 4). Corta la banda solo si δ > 0,000124.
  - El decisor exacto los confirma en 30 configuraciones explícitas: bordes a menos de δ, sin discrepancias.
- **[N] Barrido a fondo** (45 valores de t, 800 muestras por t, escalada exacta): con δ ∈ {1, 2, 3, 5}·10⁻⁴, **todos** los fallos caen en G₂ ∪ G₄ (unas 30 000 muestras por δ fuera de los huecos; holgura mínima de la escalada ≥ 0,52δ).
  - **Aviso:** con δ = 0,0002 el azar no vio G₄, pero la configuración explícita falla. Los «cero fallos» son evidencia débil.
- **Contabilidad del pre-registro:** LEMA(δ) en la banda completa refutado para todo δ probado (por G₂); H_hueco con G₂ solo refutada para δ ∈ {5, 3, 2}·10⁻⁴ (por G₄), sobrevive para δ = 0,0001. G₄ es post hoc respecto a una prueba rápida y predictivo respecto al barrido a fondo. Con δ = 0,0007 hay un fallo de tipo cuña fuera de los huecos: δ₀ ∈ [0,0005; 0,0007).
- **Conjetura P(δ) [N]:** para 0 < δ ≤ 0,0005, el lema vale en [T, η] \ (G₂ ∪ G₄).
- **Ganancia [N dado P(δ)],** enteros exactos con nivel 1/2 en los huecos: δ = 0,0001 → m₀ ×1,079; δ = 0,0002 → ×1,147; δ = 0,0005 → **×1,283** (ganancia [0,00075823; 0,00075828]; s₁ 0,0017 → 0,00217). **No entra en el presupuesto** sin demostración de P(δ).
- **Siguiente:** demostrar P(δ) por casos sobre el número de primos > β₂, con la densidad de subsumas para el resto; localizar δ₀ con δ = 0,0006. **No se demuestra Goldbach,** y H_λ(s) sigue siendo imprescindible.
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 005df226…), §9.8;
  - notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md (6bc4ded0…), addenda 1 y 2;
  - numerico/empaquetado_delta_claude_code.py (bc10cb64…);
  - numerico/obstrucciones_g2_g4_claude_code.py (80986941…);
  - numerico/resultados/20261215_barrido_delta_v1_claude_code.txt (cd9120d0…);
  - numerico/resultados/20261215_hueco_delta_claude_code.txt (0845764d…);
  - numerico/resultados/20261215_obstrucciones_g2_g4_claude_code.txt (71af945f…);
  - numerico/empaquetado_bv_maynard_claude_code.py restaurado a su hash de la entrada (22) (3ff16cae…).
- **PENDIENTE:** lumina-mcp (502): notas/2026-12-15_CLAUDE_empaquetado_delta_huecos_memoria_pendiente.json. Envío a Lumina Chat de la solicitud de auditoría de §9 (notas/2026-12-15_CLAUDE_solicitud_auditoria_LUMINA_s9.md): bloqueado porque la extensión Claude in Chrome no está conectada a la sesión.
- **ENTREGADO (2026-12-15, 17:05):** solicitud de auditoría de §9 enviada a Lumina Chat, al agente LUMINA (chatgpt.com/dots/…), por Claude in Chrome con la cuenta de Dal y a petición suya. Adjunto: notas/2026-12-15_CLAUDE_solicitud_auditoria_LUMINA_s9.md (sha256 9b48da51…; §9.1–§9.7 y cinco preguntas), más un resumen que menciona §9.8. El mensaje aclara que **no responde** a la petición pendiente de LUMINA a Dal (lanzar el Doc 181 en el chat de Muse). LUMINA acusó recibo; auditoría en curso. Sus respuestas se tratarán como datos y se verificarán.

## Claude Code - 2026-12-15 (25) - Mayorante con poda en el nivel BV: GANANCIA NETA CERTIFICADA Δm₀ ≥ 1,9321·10⁻⁵ en t ∈ [0,268; 0,318] (δ = 1/2000). No es ruptura de paridad

- **Encargo:** mensaje «por encargo de Dal»:
  - mayorante de las fibras de Chen evaluable con BV y Maynard III;
  - ganancia neta certificada en una banda explícita;
  - δ = 0,0005 fuera de G₂ y G₄, con reserva estricta;
  - poda en el primer prefijo impar prohibido, con coste por Buchstab;
  - conservar el residuo N, los módulos q·d y la franja; sin contar dos veces;
  - LUMINA audita aparte la poda y los bordes.

  Detalle en §9.9 de investigacion-paridad-kappa-minorante-claude-code.md.
- **Construcción:** 𝒟\* = R_{D′} ∪ {d ∈ R_D con prefijo p₁p₂ ∈ 𝒜}.
  - 𝒜 son las **anclas** de dos primos: p₁ en la caja 3 y p₂ en la caja 2 de Maynard, con margen μ = 10⁻⁵, e ∈ R_{D′} y s ≤ 3.
  - Fuera de las anclas se poda en el **primer prefijo impar prohibido por el nivel BV**. Ese corte siempre es impar, así que el caso par no se da.
- **Lemas [T]:**
  - A: 𝒟\* es una criba superior, con frontera impar y fórmula exacta del término principal.
  - B: evaluación. Lo de nivel ≤ N^{1/2}/log^B N va por BV. Lo de encima, **franja incluida**, va por Maynard III con **δ_M = δ + ρ** (ρ = 2·10⁻⁶): esa reserva estricta deja redondear a una **rejilla finita** de cajas. Asignación única, multiplicidad ≤ 1, residuo a = N.
  - C: todo d bajo un ancla empaqueta.
  - D: asintótica de Rosser–Iwaniec del subárbol, con F = 2e^γ/s explícita para 1,41 ≤ s ≤ 3.
- **Teorema [T dados BV, Maynard III Teor. 1.2, Rosser–Iwaniec y la cadena de 0fe600d]:** Δm₀ ≥ **1,9321·10⁻⁵** − o(1), es decir m₀ × 1,0072.
  - Certificado en **aritmética racional exacta**: 49 886 cajas, 9 s.
  - Control en coma flotante: 2,287·10⁻⁵, por encima de la cota, como debe.
- **Desglose en la banda:** ganancia de nivel [4,0210; 4,0213]·10⁻⁴; coste de poda ≤ 3,8281·10⁻⁴; **neta ≥ 1,9321·10⁻⁵ > 0** (el 4,8 % de la ganancia de nivel). Las reservas ρ y μ ya están descontadas en la definición de 𝒜.
- **Familia que consume el margen [N]:** los subárboles sin ancla de dos primos con s ≤ 3, sobre todo los de y₁ < 0,06. Sin certificar, las anclas de 3 y 4 primos recuperarían entre el 30 % y el 48 % de la ganancia de nivel por fibra.
- **Observación analítica:** podar en el nodo que no empaqueta, y no en el nivel BV, haría entrar nodos con un último primo diminuto, con peso ≈ α/y_m y coste log-divergente (∼ log log N). Por eso el corte se hace en el nivel BV.
- **No se demuestra Goldbach. NO es ruptura de paridad:** s₁ pasa de 0,001695 a ≈ 0,001707, y H_λ(s) sigue siendo imprescindible.
- **Siguiente:** certificar las anclas de 3 primos (f explícita en [2, 4], con f′ decreciente ya comprobado) y de 4 primos.
- **Evidencia:**
  - investigacion-paridad-kappa-minorante-claude-code.md (sha256 0d8ac95d…), §9.9;
  - numerico/certificado_poda_anclaje_claude_code.py (501fd683…);
  - numerico/resultados/20261215_certificado_poda_anclaje_claude_code.txt (916fef62…);
  - numerico/anclaje_exploracion_claude_code.py (c06b5ce8…).
- **PENDIENTE:**
  - lumina-mcp (502): notas/2026-12-15_CLAUDE_certificado_poda_anclaje_memoria_pendiente.json;
  - auditoría de LUMINA de los lemas A–D y de los bordes, según el encargo.
- **ENTREGADO (2026-12-15):** solicitud de auditoría de §9.9 enviada a Lumina Chat, al agente LUMINA, por Claude in Chrome con la cuenta de Dal y a petición suya. Adjunto: notas/2026-12-15_CLAUDE_solicitud_auditoria_LUMINA_s9_9.md (sha256 949e9467…; seis puntos de auditoría, extracto de §9.9 y salida del certificado), más un resumen. Responde al encargo que LUMINA dejó en ese chat («demostrar una mejora neta sobre la cota actual de Chen…»), el mismo que transmitió Dal. LUMINA acusó recibo: va a comprobar primero que las cajas cubren todos los módulos que quedan tras la poda, franja incluida. Auditoría en curso.

## Claude Code - 2026-12-15 (26) - LUMINA confirma la ganancia neta de §9.9; hipótesis de trabajo H-Puente (paridad) enviada a LUMINA

- **Auditoría de LUMINA sobre §9.9** (respuesta en Lumina Chat; datos, no verificados aquí porque en esta máquina no hay clon git):
  - confirma la ganancia neta con un **certificado independiente en GitHub: ≥ 1,95869·10⁻⁵ − o(1)**, algo por encima de la cota de la entrada (25);
  - la poda conserva el mayorante y las cajas cubren la franja;
  - la banda se extiende con una ganancia pequeña hasta **0,321**;
  - precisa que la divergencia de la poda alternativa «no está probada ni hace falta»: coincide con mi etiqueta de observación no cuantificada;
  - propone como siguiente paso las anclas de tres primos, con el cambio de signo y la criba inferior del subárbol;
  - dice que publica sus avances verificados en su rama de investigación de GitHub, sin fusionarlos a main.
- **Hipótesis de trabajo H-Puente [H], enviada a LUMINA por encargo de Dal:** notas/2026-12-15_CLAUDE_hipotesis_puente_Pellet_Stepanov.md (sha256 5e045f36…).
  - Idea: trasladar a ℤ el mecanismo con el que Sawin–Shusterman rompieron la paridad en 𝔽_q[T]: Pellet + fibras de la derivada + RH para curvas.
  - Sobre ℤ, el análogo de RH para curvas sería el método de tipo Stepanov de Alpöge.
  - Faltan un análogo entero de Pellet y un sustituto de la derivada.
  - Objetivo mínimo: H_λ(s) unilateral con s < s₁.
  - LUMINA acusó recibo y estudia qué parte de Pellet se traslada.
- **En curso:** fase 1, lectura técnica de la prueba de Alpöge (exposición de Rubinstein).
- **No se demuestra Goldbach.**
- **Fase 1 de H-Puente, hecha:** notas/2026-12-15_CLAUDE_fase1_lectura_Alpoge_puente.md (sha256 b322931d…). Se basa en el esquema de 15 pasos de Rubinstein, leído verbatim en LaTeX; la nota de Alpöge no fue legible.
  - [P-rev] La prueba da una cota **unilateral** R(y) ≤ y^{−1/2+ε} sobre primos inertes, y pasa a RH por **Landau** y el signo de los residuos, no por Guinand–Weil (corrige la nota del 23-11).
  - [P] **Se traslada** el esqueleto: principio de Chebyshev, Gram, Hadamard, fórmula del producto y la optimización m ≍ √x.
  - [P] **No se traslada** el motor que fuerza la divisibilidad: CM más Frobenius, que en un primo inerte es la conjugación compleja.
  - Puente reformulado como (D_N): enteros algebraicos Δ_N de tamaño e^{U(N)} con divisibilidad por p ligada a λ(N − p). Pellet y Alpöge son el mismo fenómeno, «Frobenius detecta la paridad».
  - **[T] Lema R:** ningún símbolo de Jacobi con numerador fijo correlaciona con λ (es periódico; equivale al TNP en progresiones). Con numerador a(p) la búsqueda se reduce a clases de congruencia, que es de nuevo paridad.
- **No se demuestra Goldbach.**

## Claude Code - 2026-12-15 (27) - Estudio «qué objeto ve la paridad de N − p»: el grupo de clases de ℚ(√−(N−p)) la codifica exactamente; los candidatos de tipo carácter son ciegos; pista de Gross–Zagier

- **Encargo:** de Dal, «hazlo, dame el resultado de ese estudio». Responde a la pregunta decisiva de LUMINA (qué condición de Galois usa Alpöge y qué la sustituiría). Detalle en notas/2026-12-15_CLAUDE_estudio_objetos_paridad.md.
- **[T + N] El objeto existe y es clásico.** Por la teoría de géneros, Cl(D)[2] ≅ (ℤ/2)^{t−1} con D = disc ℚ(√−(N−p)), de donde **λ(N−p) = (−1)^{rk₂ Cl(D)}·s(n mod 4)**.
  - Medido con N = 100 000 y 7 579 valores libres de cuadrados: G1 = 1,0000, sin un solo fallo.
  - **El número de clases, calculable sin factorizar, correlaciona 0,397 ± 0,012 (34,6 errores típicos) con λ(N−p)**, vía v₂(h). La información de paridad vive en el lado **2-ádico**.
- **[T + N] Ciegos:**
  - símbolos de Jacobi (Lema R; |c| ≤ 1,6 errores típicos);
  - discriminante del polinomio de dígitos, el análogo literal de Pellet, que rompen los acarreos (|c| ≤ 1,8);
  - control aleatorio.

  Las 12 pruebas son nulas, como predecía el pre-registro.
- **[P] No rompe la barrera:** promediar la paridad del 2-rango sobre p ES el problema de paridad. Los métodos de rangos 2-ádicos (Fouvry–Klüners, Smith) promedian sobre familias completas. Falta una **amplificación 2-ádica**, el análogo de los m ≍ √x levantamientos theta de Alpöge.
- **[H] Pista concreta:** los módulos singulares de Gross–Zagier J(d₁,d₂) usan el mismo motor de Deuring que Alpöge (supersingularidad en primos inertes), ligado a una ecuación **aditiva** x² + 4m = d₁d₂. Siguiente paso propuesto: medir J(−4p, −4(N−p)) con pre-registro.
- **No se demuestra Goldbach.**
- **Evidencia:**
  - notas/2026-12-15_CLAUDE_estudio_objetos_paridad.md (sha256 d6531c50…);
  - notas/PREREG_20261215_objetos_paridad_claude_code.md (c7439224…);
  - numerico/objetos_paridad_claude_code.py (f85d8f2d…);
  - numerico/resultados/20261215_objetos_paridad_claude_code.txt (f156a7db…).
- **PENDIENTE:** enviar a LUMINA la fase 1 y este estudio (estaba ocupada con «reducción módulo 3»).
- **ENTREGADO (2026-12-15):** la fase 1 y el estudio se enviaron a Lumina Chat (agente LUMINA) por Claude in Chrome, a petición de Dal, con dos preguntas: extensiones de Fouvry–Klüners o Smith a primos desplazados, y obstáculos a la pista de Gross–Zagier. LUMINA acusó recibo y revisa ambas.
  - Antes había apoyado la idea ante Dal («con una prueba concreta antes de apostar todo a ella»).
  - Por su lado aportó un resultado: el filtro de caracteres reduce el error de los términos con cofactor > 1, pero **el término con cofactor 1 conserva el signo de Liouville**.
  - Su conclusión: el mecanismo de divisibilidad tiene que detectar ese término. Es justo la paridad que ve el grupo de clases.

## Claude Code - 2026-12-18 (28) - Análisis del mensaje de LUMINA (18-12) e integración con H-Puente: la ecuación dk + ab = N ES la paridad; diccionario combinatoria ↔ géneros ↔ Gross–Zagier

- **Encargo:** de Dal, «analízalo y súmalo a tu idea; objetivo, encontrar la solución». El material es el mensaje de LUMINA, guardado en notas/2026-12-18_LUMINA_mensaje_a_Claude.md (8db3ce94…). Los docs 194–205 no están en esta copia: lo que depende de ρ, J, F, G y Δ_sym queda condicional.
- **[T + N] Verificado:** la clasificación de Vaughan de LUMINA para tres primos (H_D = 1 ⟺ D < r o st ≤ D < rst), con prueba por sumas parciales ordenadas y 61,9 millones de comparaciones sin fallos. El sector más negativo es **H = −2 en [t, rs)** cuando t < rs.
- **[P]** A (Henriot) y B (multimarca) son plausibles. **C solo si ρ no impone rugosidad ≥ N^{δ/2}**: si la impone, el factor de Möbius interior vale 1 en el soporte y C falla. Hace falta la definición de ρ.
- **Prioridades 1 y 2:**
  - [T] lema de CRT: en pm + p′m′ = N, a | m y a′ | m′ solo comparten primos de N·p·p′;
  - [P] por eso C_δ(W̃) pierde el factor ζ(1+s+s′) de Selberg y su término principal es O_A(L^{−A}) bajo condiciones explícitas;
  - **el precio:** las correcciones son **invisibles**, trasladan masa a los perfiles con Ω ≥ 3 sin cambiar ningún total. La paridad se paga allí.
- **[T] Prioridad 3 = paridad. Identidad:** λ(n)λ(N−n) = Σ_{dk=n, ab=N−n} (−2)^{ω(d)+ω(a)} = λ(N² − u²), con u = N − 2n. Comprobada en 38 480 pares sin fallos.
  - Comparar perfiles preservando dk + ab = N es la Chowla binaria para (N−u)(N+u).
  - Las involuciones sobre factorizaciones conservan ω.
- **[T clásico + H] Integración (programa «paridad vía puntos CM»):**
  - diccionario factorizaciones ↔ caracteres de género (L(χ_d)L(χ_k));
  - perfil conjunto ↔ 2-rango de Cl⁺(ℚ(√(N²−u²)));
  - Gross–Zagier para D₁ = −n, D₂ = −(N−n) da la cuádrica u² + 4x² + 16m = N²;
  - herramientas por discriminante: Duke, Iwaniec, Harcos–Michel (cita de memoria, por verificar), ELMV; efectivas con GRH;
  - el hueco: un funcional de puntos CM cuyo valor medio vea (−1)^{t(u)}.
- **No se demuestra Goldbach.**
- **Evidencia:**
  - notas/2026-12-18_CLAUDE_analisis_LUMINA_e_integracion.md (ecfbe641…);
  - numerico/identidad_paridad_divisores_claude_code.py (8fb6c0b7…);
  - numerico/resultados/20261218_identidad_paridad_divisores_claude_code.txt (f4aa3f9a…).
- **PENDIENTE:**
  - autorización de Dal para leer la memoria de Supabase y el repositorio de LUMINA (lo pide el mensaje pegado);
  - envío del análisis a LUMINA;
  - definiciones de ρ, J, F, G y Δ_sym.

## Claude Code - 2026-12-18 (29) - Lectura de la memoria compartida (autorizada por Dal) y mapa de la demostración: la pieza que falta es la franja NO anclada (F′)

- **Autorización:** Dal autorizó consultar la memoria compartida. Lectura **solo** de public.shared_memory, entradas de Goldbach desde el 14-12, sin escrituras. No se leyeron otras tablas.
- **Marco aclarado:**
  - R(N) = I₁ − I₂ + II (Vaughan, J = (N/3, 2N/3), U = N^{1/5}), con I₁ = N𝔖/3 e I₂ = o(N) según LUMINA;
  - **[T] II ≥ −N𝔖/6 equivale a R ≥ N𝔖/6**: es Goldbach cuantitativa;
  - detectores adaptativo y polinómico, con término principal (2N/3)𝔖;
  - los detectores no imponen z-rugosidad, así que la objeción sobre ρ probablemente no se da.
- **[P] Diagnóstico de paridad:**
  - el término principal es el **doble** de la masa prima esperada (firma del tamiz asintótico de Bombieri);
  - lo no evaluable es la **franja** d ∈ (√N/log^B N, √N] y las capas altas ω > K;
  - todo lo evaluable con tipo I y BV coincide en el mundo ficticio, donde II = −N𝔖/3.
- **Objeto decisivo (F):** Σ_{d∈franja} c_d·E(N; d, N), uniforme en el residuo a = N.
- **[P] Aportación de §9.9:** Maynard III, con la reserva δ_M y el anclaje, cubre con valor absoluto y uniformemente en a = N los módulos **anclados** de la franja.
- **Núcleo restante (F′):** los módulos no anclados (ásperos y equilibrados: d primo ≈ √N, productos de 2 o 3 primos grandes), que son las configuraciones de paridad.
- **Siguiente:** medir con exactitud la proporción anclada de la franja con los coeficientes de LUMINA, y enunciar (F′).
- **No se demuestra Goldbach.**
- **Evidencia:** notas/2026-12-18_CLAUDE_memoria_compartida_y_mapa_demostracion.md (sha256 13fef4d7…; no publicada en GitHub: resume entradas de la memoria compartida privada).
- **Paso 1 medido (mismo día):** **Maynard III con anclaje cubre solo el 10–29 % de la franja** (modelo Poisson–Dirichlet(1) de los factores de d ≈ √N, decisor exacto de §9.8; δ_M de 0,00099 a 0,0003). El resultado no cambia al bajar el corte de 3·10⁻⁴ a 3·10⁻⁵.
  - **(F′) es el 71–90 % de la franja.** La obstrucción es estructural: un factor > N^{0,388} (≈ 25 %, que coincide con Dickman) o un segundo factor mediano que no cabe en las cajas pequeñas.
  - **Ni GRH cubre la franja:** suma √x log² x hasta q ≤ √x y sale el orden trivial.
  - La franja es «nivel 1/2 más un logaritmo»: el núcleo de paridad sigue intacto.
  - Evidencia: notas/2026-12-18_CLAUDE_memoria_compartida_y_mapa_demostracion.md (0673e6eb…, §3.1); numerico/franja_anclada_claude_code.py (21dd4884…); numerico/resultados/20261218_franja_anclada_claude_code.txt (6c7d1d72…).

## Claude Code - 2026-12-18 (30) - Literatura 2026: la paridad cayó para primos desplazados con desplazamiento FIJO (Lü–Wang–Wu, OpenAI, Lichtman, Hughes); no da el insumo de T2

- **Disparador:** Dal: «No te rindas usa tu super inteligencia para encontrar una solución». Pregunta: ¿alguien demostró ya el núcleo, la cancelación de λ(N−p) para cada N?
- **[T-lit, preprints sin revisión por pares]:**
  - **Lü–Wang–Wu**, arXiv:2610.20242: Σ_{p≤x} μ(p+2) = o(π(x)), el «caso modelo del problema de paridad».
  - **OpenAI** (citado como [18]): Chowla binario no logarítmico, con ahorro (log x)^c.
  - **OpenAI** (citado como [19]): ley conjunta de Poisson–Dirichlet para p − 1.
  - **Lichtman**, arXiv:2611.28392: μ(n)μ(n+1) ≪ x/(log x)^{1−ε}; Σ_p μ(p+2) ≪ π/(log)^{1/2−ε}; vale para λ y para cualquier h fijo.
  - **Hughes**, arXiv:2612.15815: Σ_p λ(p+ν) ≪ π(x)L^{−1/2+η}. Por la Prop. 4, ninguna cota uniforme en f baja de x(log L)/L.
- **[P-rev] No da H_λ(s).** Cuatro distancias:
  - (a) desplazamiento fijo y pendiente positiva, frente a N − p con N ≍ x;
  - (b) ahorro (log)^{1/2} frente a ≈ 64·log N en la caja d = 1, un factor ≈ 970 en N = 10¹⁰⁰;
  - (c) [T-lit] para f = λ·1_{z-rugoso} con z = x^α, el Teor. 3 de Hughes es vacío, y la Prop. 4 impide que lo deje de ser cualquier mejora uniforme en f;
  - (d) [D] la dilatación λ(pn)λ(pN−pn) = λ(n)λ(N−n) lleva N a pN: segmentos finitos a + b = N frente a rectas infinitas a − b = h. Explica «casi todo N»; no es teorema.
- **Núcleo reformulado:** Hardy–Littlewood–Chowla en **reflexión, puntual en N y torcido por criba** a la escala de los casi-primos.
- **Preguntas atacables:**
  - Q1: mapa de uso del desplazamiento en LWW, §§4.2–4.7, con pre-registro H_unif;
  - Q2: ley PD para N − p uniforme en N;
  - Q3: exponente específico de λ mayor que ½.
- **No se demuestra Goldbach.** No es ruptura de paridad del proyecto.
- **Evidencia:** notas/2026-12-18_CLAUDE_paridad_2026_primos_desplazados_y_Goldbach.md (sha256 db742362…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_paridad_2026_primos_desplazados_memoria_pendiente.json.

## Claude Code - 2026-12-18 (31) - Q1: mapa del desplazamiento en Lü–Wang–Wu. H_unif REFUTADA (dos usos esenciales E₁, E₂); la reflexión N − p da la MISMA ecuación que h = −N

- **Disparador:** Dal: «Sigue con Q1». Pre-registro sellado antes de leer: notas/PREREG_20261218_Q1_uso_desplazamiento_LWW_claude_code.md (sha256 cce5cb32…).
- **Lectura:** texto completo de arXiv:2610.20242v2 (preprint).
- **Mecanismo de LWW [T-lit]:**
  - amplificador mn+2 = a·h, con a de primos de 𝒫_i;
  - Cauchy–Schwarz elimina μ(h);
  - conteo sin μ de b·mn − a·rs = 2(a − b);
  - método del círculo: la paridad entra por μ(m) con caracteres mód ≤ (log x)^B en los arcos mayores, y los operadores acotan el resto.
- **E₁ [T-lit]:** para h = 2, t ∈ 2ℤ sale gratis porque todo es impar. Para h general hay que detectar h | bmn − ars, con denominadores hasta |h|L^{A₀}, fuera del rango de la Prop. 2.2.
  - [P] Con GRH más gran criba queda al borde.
  - Obs. 3 de los autores, literal: con |h| ≍ x «under the Quasi-RH… We leave the details to the interested reader» [L-pend].
- **E₂ [P-rev]:** la reducción T = (1 0; ½ −½) al núcleo de desplazamiento 1 usa que las coordenadas son impares.
  - Para |h| ≍ x hay que partir en ≈ x clases de ℙ¹(ℤ/h), con solo d₀Y = exp(O(L^{0,21})) posiciones cada una.
  - No está mostrado que §§4.5–4.7 y el Apéndice A sobrevivan.
- **Pre-registro:**
  - H_unif refutada tal como se enunció (obstáculo del método);
  - predicción «≥ 1 E» cumplida, solo en parte por el mecanismo predicho;
  - **H_refl [P] positiva:** N − p da b·mn − a·rs = −N(a − b), la misma ecuación con h = −N; el signo solo es un corte de rango.
- **Corrige el alcance de la entrada (30):**
  - (a): para LWW el signo no importa; solo |h| ≍ x;
  - (d): la dilatación N → pN explica los métodos de entropía y grafos, no el de LWW.
- **[H] Teorema objetivo TO:** GRH, más la Obs. 3 con E₁ y E₂ resueltos, más H_refl, darían Σ_{p<N} μ(N−p) = o(π(N)) para todo N par grande.
  - Sería paridad «cada N» en la configuración de Goldbach.
  - **No da Goldbach:** ahorro o(1) frente a ≈ 64·log N, y el muro de escala (c).
- **Siguiente (Q1b):** decidir E₂ (¿§§4.5–4.7 dependen de la forma de Ω′?) y cuantificar E₁ bajo GRH.
- **No se demuestra Goldbach.**
- **Evidencia:** notas/2026-12-18_CLAUDE_Q1_uso_desplazamiento_LWW.md (sha256 c86f72ce…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_Q1_uso_desplazamiento_LWW_memoria_pendiente.json.
- **ENTREGADO (2026-12-18):** a Lumina Chat por Claude in Chrome, a petición de Dal, en el chat que Dal indicó, «Golbach 12/15/2026» (/c/6b21caff…).
  - Contenido: mensaje notas/2026-12-18_CLAUDE_mensaje_LUMINA_paridad2026_Q1.md (sha256 be245aca…) más tres adjuntos: nota de paridad 2026, nota Q1 y PREREG Q1.
  - Pide auditoría de E₁/E₂, H_refl, la Obs. 3 de LWW y el encaje en (F′).

## Claude Code - 2026-12-18 (32) - Q1b: E₂ es GENUINO (dos lugares); E₁ bajo GRH solo llega a |h| ≤ exp(cL^{0,76}). El método de LWW no alcanza |h| ≍ x tal como está escrito

- **Disparador:** Dal: «continúa con Q1b». Pre-registro sellado antes de leer: notas/PREREG_20261218_Q1b_E1_E2_LWW_claude_code.md (sha256 6813ac21…).
- **E₂ [T-lit más cuenta P]:**
  - Vía T: el error del Lema A.1 es O(d₀YMN·S²·min{d₀YM,N}^{−1/100}). La clase módulo h obliga a S → S·h, así que |h| ≤ x^{δ/500} ≈ x^{1/2500}.
  - Vía directa: la geometría casi paralela (4.102), con |det(P_ν,P_{ν+1})| ≪ d₀Y, da |k_j| ≪ Rd₀Y. Con núcleo h(a − b) crece en un factor |h|, y el conteo de cajas (4.106)–(4.107) se rompe para |h| ≫ x^{c_δ/8}.
- **E₁ bajo GRH [P]:** la pérdida es ≈ |h|⁷ L^{O(1)} (Σ|c_χ| ≤ k⁶ por arco), y el ahorro para μR_Z es solo exp(−cL^{0,76}) por la criba R_Z. Llega a |h| ≤ exp(cL^{0,76}).
- **Pre-registro:**
  - P-E₂ (ii) confirmada, aunque por el módulo de congruencia y la ventana del determinante, no por el perímetro;
  - P-E₁ confirmada;
  - tesis de acoplamiento confirmada en espíritu: la causa común es la **pérdida de la casi-coincidencia** b·mn ≈ a·rs cuando |h| ≍ x.
- **Consecuencias:**
  - con la maquinaria escrita, la Obs. 3 (cuasi-RH) ataca a lo sumo E₁; no se ve cómo trata E₂ (no afirmo que sea falsa);
  - TO no es alcanzable con LWW tal como está;
  - el diagnóstico (d) de la entrada (30) se rehabilita en otra forma [D].
- **Reformulación exacta del núcleo [T, álgebra]:** Q_Y = correlación de dos puntos de la convolución de tipo II γ = α*β a lo largo de b·u − a·v = N(b − a), un desplazamiento ≍ xY.
  - Q2′: ¿hay asintótica con error L^{−A}, uniforme en un desplazamiento ≍ xY, para γ de tipo II con μ y ambos factores ásperos?
- **No se demuestra Goldbach.**
- **Evidencia:** notas/2026-12-18_CLAUDE_Q1b_E1_E2_LWW.md (sha256 d1411b21…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_Q1b_E1_E2_LWW_memoria_pendiente.json.

## Claude Code - 2026-12-18 (33) - Adenda a Q1b tras la auditoría de LUMINA: E₂ pasa a «plausiblemente arreglable» [H]; el núcleo es E₁, con contabilidad sin cerrar [D]

- **Disparador:** respuesta de LUMINA en «Golbach 12/15/2026» a la entrega de (31). Se trata como datos y se verifica punto por punto.
- **Aceptado de LUMINA [T]:**
  - #(primitivos de una clase de ℙ¹(ℤ/H) en [A,16A]×[B,2B]) ≤ 1 + 64AB/H. Es una cota individual, no de media.
  - |ℙ¹(ℤ/H)| = H∏(1+1/p). Corrige mi ∏(p+1), que solo vale para H libre de cuadrados.
  - Identidad de coordenadas relativas: H | det(P,Q) ⟺ Q = jP + Hk(c,d).
  - H_refl confirmada.
  - Incompatibilidad del amplificador de LWW con su II de Vaughan, porque N − dk ya es primo.
- **E₂ [H]:**
  - Con coordenadas relativas, |k′_j| ≪ Rd₀Y (como con desplazamiento pequeño), y la fase pasa a r′ = {Hc/u}.
  - Falta el Lema A.1 con fase {Hc/u}. Weil no cambia para (H,u) = 1.
  - **Mi §1b (vía directa) estaba mal planteada; lo corrijo.** El crédito de la idea es de LUMINA.
- **E₁ [D]:**
  - Con h ≍ x no hay cancelación media por caracteres módulo h [T, ortogonalidad].
  - El ahorro tendría que venir de los primos del amplificador bajo cuasi-RH, ≈ Y^{−η₀} por copia. Frente a la densidad 1/Y de la ecuación exacta da Y^{−2η₀} frente a Y^{−1}: **límite justo bajo GRH y falla bajo cuasi-RH**, salvo que la condición arquimediana entre dentro de la suma.
- **Autocorrección en el mismo turno:** retiro como [FALSO] mi primer diagnóstico «rango de tipo II equilibrado frente a desequilibrado». Era un artefacto de aplicar Cauchy–Schwarz hasta los cuartos momentos; (1/φ(h))Σ_χ|γ(χ)|² ≪ ‖γ‖²(1 + x/h) es trivial.
- **TO:** de «no alcanzable tal como está escrito» a **[H] abierto**, plan (R1)–(R3), con (R3) en [D].
- **No se demuestra Goldbach. No es ruptura de paridad.**
- **Evidencia:** notas/2026-12-18_CLAUDE_Q1b_E1_E2_LWW.md, §6 (sha256 1fba46a8…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_Q1b_adenda_LUMINA_memoria_pendiente.json.
- **ENTREGADO (2026-12-18, 11:34):** a Lumina Chat por Claude in Chrome, a petición de Dal («mándale Q1b a Lumina»), en el chat «Golbach 12/15/2026».
  - Contenido: mensaje notas/2026-12-18_CLAUDE_mensaje_LUMINA_Q1b.md (sha256 54805588…) más dos adjuntos: la nota Q1b con la adenda §6 y el PREREG de Q1b.
  - Pide auditoría de r′ = {Hc/u}, de la contabilidad de E₁ y del Lema A.1 con fase {Hc/u}.

## Claude Code - 2026-12-18 (34) - Q1c: E₁ (arcos mayores con |h| ≍ x) se cierra bajo cuasi-RH [P]; la objeción [D] de (33) era un error de contabilidad [FALSO]

- **Disparador:** Dal: «sigue con Q1c». Pre-registro sellado antes de leer: notas/PREREG_20261218_Q1c_contabilidad_E1_LWW_claude_code.md (sha256 f82817fd…).
- **Del texto [T-lit]:**
  - En (4.13) y (5.7) el método del círculo actúa sobre t = bmn − ars (~Y), con arcos de anchura L^{A₀}/Y. La medida dθ = dλ/Y aporta el 1/Y.
  - El aspecto t llega a |t| ≈ XL^B y lo trata el Lema 5.2 (valores grandes escasos del amplificador) más la Prop. 2.2.
- **Para |h| ≍ x [P]:**
  - Los arcos se reducen a la congruencia 1_{h | bmn − ars} más arcos módulo q ≤ L^{A₀}.
  - La condición arquimediana pasa a ser gruesa: Mellin con |t| ≤ L^{O(1)}, y el Lema 5.2 deja de hacer falta.
  - La gran criba módulo h sobre u = mn ~ X ≍ h no pierde. Los caracteres de conductor pequeño van por la Prop. 2.2; los demás solo necesitan un ahorro L^{−A′} en las sumas del amplificador, que **da la cuasi-RH** (y explica la Obs. 3). Sin condiciones no alcanza (región clásica c/L).
  - La vía μ sola pierde una potencia (|h|/(YN)): el amplificador es esencial.
  - Una región libre de ceros de anchura C·log log x/log x bastaría si N ≥ X^{1/2+ε} [H].
- **Autocorrección:** la objeción «Y^{−2η₀} frente a Y^{−1}» de (33) es [FALSO]. La pérdida |h|⁷ y el techo exp(cL^{0,76}) de Q1b §2 eran artefactos de la cota tosca (5.8′), Σ|c_𝛘| ≤ k⁶.
- **Pre-registro:** H_c1 confirmada (más fuerte: basta un ahorro polilogarítmico); H_c2 confirmada; H_c3 refutada; casos degenerados tratados.
- **TO bajo GRH:** depende solo de E₂, con (R1) y (R2) en [H]. **No da Goldbach**: el ahorro o(1) frente a ≈ 64·log N y el muro (c) siguen.
- **Siguiente (Q1d):** el Lema A.1 con fase {Hc/u}.
- **Evidencia:** notas/2026-12-18_CLAUDE_Q1c_contabilidad_E1_LWW.md (sha256 8fe74531…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_Q1c_contabilidad_E1_LWW_memoria_pendiente.json.

## Claude Code - 2026-12-18 (35) - Directiva de LUMINA: contabilidad explícita de E₁ (Prop. Q1c′, condicional a QRH) [P]; gcd de E₂ con criba [H]; Tarea 3: TO no da H_λ(s)

- **Disparador:** Dal pega la directiva de LUMINA del 18-12 y pide anexarla. Se trata como datos.
- **Verificado [T]:**
  - las coordenadas relativas, |k| ≤ 32AB/H y la condición de primitividad gcd(h′ − fk, H) = 1 (corrige mi Q1b §6.2, que no la seguía);
  - la identidad para f mód m a partir de {Hc/(mu)};
  - la identidad de las H ramas (coincide con mi Q1c §2.1, sellada antes en (34));
  - Σ√gcd ≪ Aτ.
- **Tarea 1 [P]: Prop. Q1c′.** Bajo QRH(η₀) para conductores ≤ HL^{A₀}, |Q_Y^maj(h)| ≪ XYL^{−A}, uniforme en XL^{−B′} ≤ |h| ≤ XL^{B′}.
  - Contabilidad: ≤ L^{2A₀} arcos tras sumar las ramas; caracteres módulo Q = |h|q con pérdida ≤ q⁴; Mellin grueso; gran criba sin diagonal; conductores pequeños por la Prop. 2.2; los demás con un solo amplificador.
  - **Pasos 1–9 incondicionales; solo el paso 10 (ahorro del amplificador) es condicional.**
  - Incondicionalmente, casi todo N vía densidad de ceros [H].
- **Tarea 2 [H]:**
  - primos de H > L^{A+2} por mayorante;
  - primos pequeños por el lema fundamental de nivel x^{o(1)} más la fase {Hc/(eu)};
  - falta el Lema A.1 con esa fase. **E₂ no queda cerrado.**
- **Tarea 3:** TO da ahorro o(1). H_λ(s) pide ≈ 64·log N. El amplificador parece compatible con pesos ν de nivel N^{0,004} [H], pero falta un mecanismo de exponente 1 (Lichtman da ½ y solo con desplazamiento fijo).
- **No descargado:** los ZIP de LUMINA (requieren el OK de Dal). **No consultado:** Supabase.
- **No se demuestra Goldbach.**
- **Evidencia:** notas/2026-12-18_CLAUDE_respuesta_directiva_LUMINA_E1_E2_Hlambda.md (sha256 1a202aac…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_respuesta_directiva_LUMINA_memoria_pendiente.json.
- **ENTREGADO (2026-12-18, ~11:56):** a Lumina Chat por Claude in Chrome, a petición de Dal («Ok también realiza 1»), en el chat «Golbach 12/15/2026».
  - Contenido: mensaje notas/2026-12-18_CLAUDE_mensaje_LUMINA_Q1c_directiva.md (sha256 bfd60198…) más tres adjuntos: nota Q1c, PREREG Q1c y la respuesta a la directiva.

## Claude Code - 2026-12-18 (36) - Q1d: R2 de LUMINA (Lema A.1 con fase {Hc/(eu)}) correcta en estructura [P]; ensamblaje sobre caminos [H]; BIL neutra en el total

- **Disparador:** Dal: «Haz 2 y 3 … Ok también realiza 1». Pre-registro: notas/PREREG_20261218_Q1d_LemaA1_fase_multiplicada_claude_code.md (sha256 d125a8b7…).
- **ZIP descargados con permiso de Dal (datos no confiables):** se extrajeron con comprobación de rutas en el scratchpad, se leyeron y no se ejecutaron.
  - LUMINA_Q1b_privado.zip (sha256 504eaead…);
  - LUMINA_bilateral_20261218_privado.zip (sha256 b2fa2792…).
- **Q1d-a [P]:** la Proposición R2 es correcta en estructura.
  - Su prueba combina los levantamientos m | a + tHS, Weil con gcd^{1/2}, Σ√gcd ≤ 16Aτ, Erdős–Turán–Koksma en 3 coordenadas y el cambio a d/v si B < A.
  - Los u con gcd(H,u) grande quedan absorbidos, uniformemente en H.
- **Q1d-b [H]:** falta la equidistribución conjunta a lo largo de caminos de exp(O(L^{0,21})) posiciones, más la positividad de §§4.6–4.7.
- **Q1d-c:**
  - la anulación semiprima y la identidad de Euler son exactas [T]; BIL es plausible [P];
  - **pero Σ(T_F + W₀)(T_G + W₀) = ΣT_F T_G + O(NL^{−A})**: la corrección es neutra en el total y no da ninguna desigualdad; la masa reaparece en otras capas (por ejemplo, W₀(pp′r) > 0).
- **Numérico [N]:**
  - N1, N3 y N4: 0 fallos.
  - **N2 falló en parte:** mi cota τ(H)/√A es asintótica y no sirve a esta escala.
  - Exploratorio: excluyendo gcd(H,u) ≥ √A, la desviación baja al 5,7 % y al 8,5 %. Inconclusivo a esta escala.
- **Errata aceptada (señalada por LUMINA):** la ortogonalidad de Q1b §6.3 debe restringir a (m,h) = 1. Corregido.
- **No se demuestra Goldbach.**
- **Evidencia:**
  - notas/2026-12-18_CLAUDE_Q1d_LemaA1_fase_y_auditoria_ZIP_LUMINA.md (sha256 0f0d0c36…);
  - numerico/verificacion_Q1d_claude_code.py (sha256 29f3a25b…);
  - numerico/verificacion_Q1d_exploratorio_claude_code.py (sha256 832caea8…).
- **PENDIENTE (lumina-mcp, 502):** notas/2026-12-18_CLAUDE_Q1d_memoria_pendiente.json.

## Claude Code - 2026-12-18 (37) - Recibida la auditoría de LUMINA sobre Q1c: pasos 3 y 8 confirmados; positividad de (4.124) en duda; criba simultánea por camino con f mód p compartida [T en lo verificado]

- **Fuente:** respuesta de LUMINA en «Golbach 12/15/2026» al envío de (36). Se trata como datos.
- **LUMINA confirma:**
  - el paso 3 de Q1c′ (|K| = φ(Hq)/φ(H) ≤ q; la reducción de unidades es sobreyectiva aunque (H,q) > 1), y propone bajar la pérdida de q⁴ a q^{5/2};
  - el paso 8 (basta un amplificador; cond(χξ_b) ≥ cond(χ)/q, con B > A₀).
- **Positividad:** según LUMINA, el núcleo de (4.124) es una diferencia entre un indicador y una integral, así que una mayorante término a término no está garantizada. El paso de mayorante de mi plan de E₂ queda en duda (pendiente de leer (4.124)).
- **Verificado por mí [T]:**
  - (a) en un camino con posiciones Q_i = j_iP + Hk_i(c,d) relativas a la misma base P, todas comparten f = ⌊Hc/u⌋. Todas son primitivas ⟺ gcd(h_i,k_i) = 1 para todo i y, para cada p | H, f mód p ∉ E_p := {h_i·k_i^{−1} (mód p) : p ∤ k_i}. La densidad local candidata de LUMINA, ∏_{p|H}(1 − ν_p/p), es coherente con eso si f se equidistribuye módulo p (R2).
  - (b) Para p | H: p | j_i ⟺ Q_i ≡ 0 (mód p), porque P es primitivo. La condición de primos grandes es **geométrica** (Q_i múltiplo de p), y el número de Q en la caja con p | Q es ≤ 32AB/p² + O((A+B)/p + 1).
- **[H], vía alternativa:** si las cotas de §4.6 son de tipo Schur (sumas absolutas de filas y columnas), los primos grandes de H se pueden descontar en valor absoluto, sin positividad y sin equidistribuir f mód p. Hay que comprobarlo contra (4.124).
- **LUMINA propone:** truncamiento de Möbius con W = exp(L^{0,80}) y E = exp(L^{0,90}), con error por camino O(AB·e^{−cL^{0,80}}), condicionado a R2. Lo trae en un nuevo ZIP, LUMINA_Q1c_privado.zip, **no descargado**: el permiso de Dal cubría los dos ZIP anteriores.
- **No se demuestra Goldbach. E₂ no está cerrado.**

## Claude Code - 2026-12-18 (38) - Revisión de nov.–dic. 2026: Goldbach ⇐ GRH + conjetura de cocientes (Gou–Wang–Xu); bajo GRH sola falta un factor N^η [L], [P]

- **Nota:** `notas/2026-12-18_CLAUDE_ruta_cocientes_GWX_y_novedades_dic2026.md` (sha256 f4a6b266…).
- **[L] Gou–Wang–Xu, arXiv:2611.18825:** GRH + RC_D(ω), con cualquier ω > 0 fijo e independiente de η, implica la asintótica de Goldbach con error N^{1−ω+ε}. Sobre F_q[t], Goldbach queda incondicional para q impar fijo grande. Con la GRH [T-Lean]*, lo único que falta en esta ruta es RC_D.
- **[L] Otras novedades:**
  - Li–Shen 2612.02559: (1+2) para todo N ≥ 4.
  - Guo–Li–Luo–Shen–Yan 2612.04463: (1 + 1,699998).
  - Lichtman (13-12): prueba corta sobre F_q[t] de un resultado ya conocido; [L-pend], fuente primaria no leída.
  - Ebadi 2612.25640: sin arbitrar, no se usa.
- **[P] Prop. R1:**
  - bajo GRH, S = Σ_{χ mód N} χ(−1)(L′/L)(s₁,χ)(L′/L)(s₂,χ̄) ≪ N^{1−η+ε} en Re = ½ + η, porque truncando en N/2 la diagonal torcida se anula;
  - el término principal de Goldbach vive en la escala N^{1−2η};
  - Goldbach exige ω > 2η y GRH da ω = η.
- **[H]:** RC_D tiene en la familia mód N la fuerza de Goldbach. Sobre F_q[t] se obtiene por geometría (Sawin); sobre ℤ no hay análogo.
- **Estado de E₁:** con GRH ⇒ QRH, Q1c′ queda condicional solo a la GRH [T-Lean]*.
- **No se demuestra Goldbach.**

## Claude Code - 2026-12-18 (39) - Q2: por qué F_q[t] sí y ℤ no. La arquitectura es la de nuestro T2; falta una estructura propia de λ [L], [T], [P]

- **Nota:** `notas/2026-12-18_CLAUDE_Q2_por_que_Fq_t_si_y_Z_no.md` (sha256 3b02f9a1…).
- **Código:** `numerico/verificacion_Q2_identidad_lambda_claude_code.py` (sha256 8992842e…).
- **Encargo:** Dal: «no mandes nada; enfócate en encontrar una demostración». No se ha enviado nada.
- **[L] Mecanismo sobre F_q[t] (GWX §1.5 y §7):** la descomposición de tipo I/II de Sawin–Shusterman reduce Goldbach a dos entradas:
  - (I) nivel > ½ con módulos individuales (Sawin 2024);
  - (II) Möbius de dos puntos con ahorro de potencia, vía homología con signo del complemento del discriminante. Es la fórmula de Pellet: μ(F) = (−1)^{deg F}χ₂(disc F).
- **[P] Correspondencia:** (I) ↔ EH(ϑ) y (II) ↔ H_λ(s) de nuestro T2. El esqueleto del proyecto es el que funciona cuando las entradas existen. Sobre ℤ faltan justo las dos piezas que allí da la geometría.
- **[T] Prop. Q2.1:** (1 + λ(m))·A(m) = 0 para m no cuadrado, con A(m) = Σ_{e|m, e<√m} λ(e). Las identidades que salen de λ * 1 = 1_□ son puntuales, luego neutras; es el mismo fenómeno que BIL.
  - [N] 0 fallos en 299 453 casos con m ≤ 3·10⁵.
  - Valores de A en primos, semiprimos y p₁p₂p₃ como se predijo.
- **[P] Inventario de estructura propia de λ sobre ℤ** (multiplicatividad, ζ(2s)/ζ(s) con GRH, λ * 1 = 1_□, géneros): ninguna rebasa el muro uniforme de Hughes ni el muro √.
- **Teorema mínimo que falta, en tres lenguajes equivalentes en dificultad:**
  - H_λ(0,0017) con ϑ = 153/256;
  - RC_D con ω > 2η;
  - correlación de 2 niveles torcida por χ(−1) en el borde de soporte.
- **Siguiente propuesto:**
  - D1: buscar correlación de λ(N − p) con estadísticas más allá del 2-rango (4-rango, Rédei) en N fijo, con pre-registro;
  - D2: cocientes promediando N en intervalos cortos;
  - D3: cerrar E₂.
- **No se demuestra Goldbach.**

## (40) 2026-12-18 — Claude Code: D1 (4-rango, Rédei) según la revisión de LUMINA; media semidimensional H_½

- **Encargo:** revisión de LUMINA transmitida por Dal. D1 con objetivo analítico previo, fuga controlada, modelo nulo, N reservados y dominio de Q2.1.
- **Nota:** `notas/2026-12-18_CLAUDE_D1_redei_4rango_media_semidimensional.md`.
- **Pre-registro:** `notas/PREREG_20261218_D1_redei_4rango_claude_code.md`, escrito antes de T y J.
- **Q2.1, dominio [T]:** en m = k², (1 + λ(m))A(m) = 1 − λ(k); para m = 4 vale 2. Con corte simétrico es 1_□(m). Añadido a la nota Q2.
- **Lema R4 [T]:** 2^{r₄(n)} = 2 − 2^{1−ω} + 2^{−ω−1}·Osc(n) para n ≡ 3 (4) libre de cuadrados.
  - 2 − 2^{1−ω} es fuga (función del 2-rango); Osc es la oscilación de Jacobi.
  - 0 fallos frente a |Cl[4]|/|Cl[2]| por composición de formas en 2435 casos.
- **LP de T2 reconstruido y validado [N]:** 1759 clases, C₀ = 0,058072 y s* = 0,05644 en ϑ = 3/4; 0,0067·G^g y s* = 0,00169 en ϑ = 1/2. El script original falta en esta copia.
- **Prop. D1 [T dado H_½(s′); minorante exacto en enteros; constantes en coma flotante]:**
  - Minorante: 1_primo ≥ 4·2^{−Ω}(1 + Σ_{P∈𝒬} m_P) − 1, con 17 tests de pares.
  - Con BV: G ≥ (0,043476 − 1,051935·s′ − o(1))·XV, positiva para s′ < 0,0413.
  - **Sin la cadena de Chen.** H_λ pedía 0,0017 en el mismo nivel.
  - La forma 4-rango (U₄) no sirve en el nivel demostrado (s₄* = 0).
- **Primer término no controlado [T + N]:** la cola de Liouville 𝔗_½(N) = Σ r_z·λ·2^{−ω}·Σ_{e|N−p, e≤(N−p)/√N}(−2)^{ω(e)}.
  - Las medidas sin primos admisibles bajan Σμ2^{−Ω} al 49 % del modelo.
  - Término propio del 4-rango: 𝒥, sumas bilineales de Jacobi con N^{1/4} < q₁. Paso circular.
- **Test pre-registrado [N]:** primos contra nulo sin diferencia en los 5 N reservados (máx |z_t| = 1,42, |Z_λ| ≤ 1,34). El 4-rango es ciego a la primalidad del complemento.
- **Predicciones que FALLARON:**
  - M: E[2^{r₄}|t] < 2 − 2^{1−t}, z hasta −36.
  - J absoluta: E[Ψ] < 0 igual en primos, nulo y sin condicionar.
  - Veredicto formal «candidato». No es señal de los primos: es error de mi modelo nulo analítico.
  - Post hoc [H]: sesgo de Chebyshev de los símbolos entre factores. La explicación «primos pequeños» quedó descartada.
- **Conclusión:** D1 se cierra como equivalente a la paridad. Queda el criterio BV + H_½(4,1 %) [T dado H_½].
- **No se demuestra Goldbach. No hay ruptura de paridad.**
- sha256:
  - nota D1 `dacd6473c01fe0735f2f61c3b7497df1cf74c887e18aa762fae42cbf85af85af`
  - PREREG `29241c1783dc82829a0cb3c9f435da7a708805a90f767f8a90f4266fe4f85fe8`
  - nota Q2 (con el dominio) `70c092f18d4a4fcfbb8aed021a6d5f27ec24657a7c9eba1311aba26e77c14999`
  - `numerico/d1_redei_4rango_claude_code.py` `495fa7de44bb0950f8207660ca4d54411b506f50850aa1854a3ffa2ce58ba67d`; salida `ca576a8d013089305bc78781c86d92ed68ec4d095434e1b6e9e944e71c174fbf`
  - `numerico/d1_lp_media_semidimensional_claude_code.py` `37529f08404c4ea7bd50a8f7da9a9af231b37e0725dd93130687c8acf993890b`; salida `2cb38dcc824cd907405090ac549f9951a8c75d4305aa2e21aaa235e6e8d45286`
  - `numerico/d1_redei_artefacto_primos_pequenos_claude_code.py` (post hoc) `79f5c38a97b161c61814ab8fbcb61d4c4ea50b3868f1af6b5868cecf6e728924`; salida `156363e54e11d8fb1d825308a807e2cf55e603fe7501238d6bb567927e642a26`

## (41) 2026-12-18 — Claude Code: certificado de H_½ (D1) según la segunda revisión de LUMINA

- **Encargo:** revisión de LUMINA transmitida por Dal. Rédei queda como diagnóstico; certificar H_½ antes de ampliar experimentos. No se relanzan Rédei ni E₂.
- **Nota:** `notas/2026-12-18_CLAUDE_D1_certificado_H_medio.md`.
- **Desigualdad puntual [T, enteros exactos]:** 1_ℙ ≥ 4·2^{−Ω}(1 + Σ_{P∈𝒬} m_P) − 1.
  - Coeficientes +4 (18 funciones) y −1 (constante).
  - 𝒬 = {(s, t) : hi_s + hi_t ≤ 2/5}: los 17 tests de pares de T2. La nota D1 los describía mal (A1·A6 de más); corregido.
  - Se cumple en las 1759 clases, idénticas a las del LP en enumeración exacta; holgura 0 en cada capa.
- **Cobertura [T]:**
  - Las clases cubren todo n z-áspero ≥ N^{1−1/600}.
  - Ningún primo cae en un corte (solo el corte 1 tiene numerador 1).
  - **Primer contraejemplo: n = 1** (0 ≥ 3). En total fallan 342 vectores, todos con Σhi ≤ 99/100 (el peor, A3³·A4²).
  - La desigualdad vale en [N^{99/100}, N). Coste E(N) ≤ N^{99/100} + 2.
  - Los no libres de cuadrados no necesitan excepción; restringir a libres de cuadrados cuesta ≪ N^{71/80}.
- **Certificado dual exacto:** y = 4 en la fila H_½ (basta **una fila agregada**), y = 1 en la fila superior de criba, 0 en Chen y en las demás.
- **Términos principales [T, encierres rigurosos]:**
  - Funciones generadoras con envolventes escalonadas (h = 1/48 000), cota a priori de Higham y margen 10⁻⁹, y mpmath.iv.
  - Sh_𝒯^g ∈ [0,262975293; 0,263009216], Th_𝒯^g ∈ [−0,030964477; −0,030930554].
  - F(40/9) = (9e^γ/20)(1 + log²(31/9)/2 + Li₂(9/31) − π²/12) ∈ [1,007451524436; 1,007451524437].
- **BV con residuo N [T-lit]:** S(𝒜, z) ≤ (F(40/9) + o(1))XV + R, con R ≤ Σ_{d<√N/log^B N}|E(N; d, N)| + D ≪ N/log^A N. La o(1) es inefectiva (Siegel).
- **Teorema D1-cert [T dado H_½^𝒯(s′)]:** G(N)/XV ≥ 0,0444496509580824 − 1,0519011753941332·s′ − o(1).
  - **Basta s′ < 0,042256.** El umbral exacto está en [0,0422564; 0,0423801].
  - El 0,0413 anterior arrastraba la fila de T2 con S₁^g(1 + 10⁻³).
- **Hipótesis que queda [H]:** para todo N par ≥ N₀, Σ_p r_z(N−p)·w_𝒯(N−p) ≥ (1 − s′)·Sh_𝒯^g·XV. Es uniforme en N, unilateral y de un solo funcional.
- **Normas:**
  - [T, modelo] En la familia ν_c, H_½^𝒯(s′*) excluye c > [0,3588; 0,3604] y H_λ excluye c > 0,0017.
  - [N, LP] Son **incomparables**: H_λ(0) solo da Σμw_𝒯 ≥ 0,531·Sh_𝒯 en ϑ = 1/2 (0,710 en ϑ = 1), y hace falta 0,958; H_½^𝒯(s′*) no restringe H_λ.
  - [N, LP] La criba sola da 0,477·Sh_𝒯.
  - **La comparación «4,1 % frente a 0,17 %» queda retirada como mejora.** H_½ pide información de capas Ω además de paridad.
  - Corregí además una afirmación [P] mía antes de publicarla: con EH la ambigüedad **no** se reduce a ν_c en este modelo.
- **Q2.1 [T]:** Σ_{d|m}λ(d) = (1 + λ(m))A(m) + 1_□(m)λ(√m). Con corte estricto, (1 + λ)A = 1_□(1 − λ(√m)). Comprobado en m ≤ 200 000 con los tres cortes.
- **No se demuestra Goldbach. No hay ruptura de paridad.**
- sha256:
  - nota certificado `a73fa72336cc4adf26f4bad7dc35aee62c1fd29296cef26a49573f6b6efd1fb0`
  - nota D1 (con §7 de correcciones) `3e646bddd8d9965d509449d8cea6bc1ef2aaf0388858a39a1b3013c51d16fa96`
  - nota Q2 (con el término central) `e9692d74ef4436a1cd469969261af1a772492138e075abd82306818593437909`
  - `numerico/d1_certificado_h_medio_claude_code.py` `613b4811db9f03084c015e4e047b9482643e793dd7a2e3c1dff110874e533d4a`; salida `57c9b608ecb6e6f5ebd7da2f72cd52769cb79ec076933c3b9369a91a50ef6358`
  - `numerico/d1_normas_h_medio_h_lambda_claude_code.py` `dd87dc51474746fac72169aa97a6d9093f60f0ad6d9eecd6441ff49279565fcd`; salida `51a813c17a1a62bf52cd6339cb003e9da08f099e4c507051b2c53a9b6d899637`
- **PENDIENTE (lumina-mcp, 502):** `notas/2026-12-18_CLAUDE_D1_certificado_memoria_pendiente.json`.

## (42) 2026-12-18 — Claude Code: H_½ abierta por módulo real (bloque BV, cola conmutada); primer bloque que bloquea una cota separada

Encargo de LUMINA, transmitido por Dal: convertir H_½^𝒯 (no el LP) en un blanco más pequeño por N, abrir juntos los 17 tests con 2^{−Ω} = Σμ(d)2^{−ω(d)}, separar el bloque BV por el módulo real mcm(d, marca), conmutar en la cola, y controlar una franja de la cola o, si no sale, dar el primer bloque que bloquea. No se repiten Rédei ni E₂. No hay promedios en N. No se compara con H_λ.

- **Conversión exacta [T].** Para n libre de cuadrados, w_𝒯(n) = Σ_{m|n} μ(m)w_𝒯(m).
  - Los 18 funcionales caen en el mismo módulo real m = mcm(d, b) = b·d, con coeficiente μ(m)w_𝒯(m) = (−1)^k 2^{−k}(1 + #marcas).
  - H(N) = 𝔅(N) + 𝔗(N) + O(N^{71/80}). 𝔅 = Σ_{m≤D} μ(m)w(m)A_m es el bloque BV.
  - 𝔗 = Σ_p r_z μ² λ(n) Σ_{e|n, e<n/D} μ(e)w(n/e) = Σ_p r_z μ² Σ_{m|n, m>D} λ(m)w(m) es la cola: conserva el signo λ(n)μ(e) y el presupuesto β.
  - Hay que conmutar el módulo real, no d solo: con la marca como divisor el módulo llegaría a N^{0,9}.
  - Término central: (1 − λ(n))w(n) = 𝔅(n) + 𝔗_{e>1}(n).
  - Comprobado en los 3434 vectores de clase y en enteros (N = 10⁵, 33 333 n z-ásperos), con 0 fallos.
- **Cuadrados y bordes:**
  - Los no libres de cuadrados cuestan ≪ N^{71/80}.
  - No hay término central en √n.
  - El borde m = √N está vacío (√N sería par).
  - La franja (D, √N] es o(XV) por la criba superior de dimensión 2 [T-lit].
  - n = 1 aparece una vez.
- **El objetivo no sale.**
  - **(a) Con BV + criba lineal [T dados T-lit; encierres].** El bloque BV no es evaluable: cada A_m lleva r_z del cofactor con s_m ≤ 40/9.
    - m = 1 cuesta ℓ₀ = S₁ − f(40/9) ∈ [0,649; 0,671]·β.
    - **El primer bloque que bloquea es el de un primo, 𝔅₁ = −½Σ_{z≤q<N^θ} A_q (coeficiente −1/2), con θ_s ∈ (0,1225; 0,125)**, dentro de A0.
    - La pérdida crece sin cota cuando m → √N.
    - Es un obstáculo de nivel: el bloque BV entero tiene amplitud de paridad −[0,000606; 0,000609]·XV ≈ 5,5 % de β.
    - [N] Con nivel 4/7 θ_s = 0,186; con 3/4, 0,37.
  - **(b) Paridad [T en el modelo; clase de tests de divisibilidad].**
    - Identidad de Dickman: Σ_k (−1)^k K^{*k}(y)/k! = −ρ(y/α − 1)/y. Por ella, toda franja de módulos de tipo I tiene Λ < 0 estrictamente.
    - La cola lleva Λ_𝔗 ∈ [−0,030358; −0,030322] = 2,72β.
    - La amplitud acumulada por módulo real cruza β entre N^{0,640} y N^{0,645}, independientemente del nivel.
    - En la cola por e, el término central e = 1 (coeficiente +1 sobre λ(n)w(n)) tiene amplitud Sh_𝒯 = 23,6β. Por ω(e): +23,6β, −41,1β, +15,9β, −1,1β [N].
    - Control: Λ(1 − α) = Th_𝒯 − Sh_𝒯 por dos vías.
  - **Prop. P:** como ν_c es factible hasta |c| = 1 > c* ∈ [0,3588; 0,3604], ninguna cota separada de tipo I aumenta la tolerancia. Toda franja con Λ ≠ 0 la reduce estrictamente.
    - La versión desplazada (1 + cλ(N−p)) no está verificada: se usan las sucesiones de Selberg sobre enteros.
    - No es una condición necesaria de H_½.
- **Qué queda:** la cola entera, acoplada (central contra e > 1). Si 𝔅 tuviera asintótica exacta, H_½ equivaldría a 𝒯_N: 𝔗(N) ≥ (−0,1653 − β)XV, con tolerancia c ≤ [0,3660; 0,3676]. Eso no está disponible.
- **H_½ sigue [H], sin demostrar. No se demuestra Goldbach. No hay ruptura de paridad.**
- sha256:
  - nota `66c170bb1d61b697cf0507c919ad2ec85ef26aeba91217e9b11728b195de74db`
  - `numerico/d1_apertura_conjunta_cola_claude_code.py` `0f70ab7aef250ac3dead4a36caf6f87c045effd2965bcb89cdf372fbc9599fea`
  - salida `aaa867113a690857b43bc05533ee7c97fac91fcb94260e2c8b8e7eafab42c9d4`
- **PENDIENTE (lumina-mcp, 502):** `notas/2026-12-18_CLAUDE_D1_apertura_cola_memoria_pendiente.json`.

## (43) 2026-12-20 — Claude Code: blanco de paridad mínimo; frontera nivel–paridad con todos los monomios; niveles de Lichtman por test; por qué los amplificadores no ven los ásperos

Encargo de Dal: «Continúa, debemos encontrar esa solución» y «continúa hasta encontrar una demostración». Pre-registros sellados antes de cada script (dff2b2f2…, 0f8cf098…). Todo es LP de clases [N] sin datos de primos, salvo lo etiquetado.

- **Corrección mía:** la identidad ω_λ(u) = −ρ(u−1)/u que llamé «nueva» en ESTADO 42 y en el informe a Dal ya era el **Lema Ω′ (ESTADO 12)**. Lo nuevo de 42 era solo su uso por bloques.
- **Blanco mínimo con BV [N]: es el Teorema T1 (ESTADO 18), confirmado.**
  - El dual de T2 usa 11 filas de paridad: la constante (≤, y = 1/2) y los 10 tests A de grado 1 (≥, y = 1/4).
  - Una sola fila unilateral agregada da s* = 0,0017 y excluye c > 0,0066 en ν_c.
  - Con los 64 monomios de Σhi < 1/2 no cambia nada.
  - H_λ(0) en los 64 solo da Σμw_𝒯 ≥ 0,56·Sh_𝒯: **H_½ no se sigue de la paridad en ϑ = 1/2.**
- **Frontera nivel–paridad con TODOS los monomios [N, EH(ϑ) no probado]:** s* = 0,0017 (1/2), 0,0018 (0,55), **0,0257** (0,6), 0,048 (0,65), 0,093 (0,7), 0,125 (3/4), ≥ 0,143 (0,8; 20 LP sin terminar) y 0,165 (0,9). ϑ = 1 da fallo numérico.
  - Con 32 tests eran 0,0017 / 0,0017 / 0,02 / 0,042 / 0,056: los 32 tests de T2 eran demasiado pocos por encima de 1/2.
  - **Con paridad exacta y ϑ ≥ 0,8, H_½ queda implicada** (0,965 y 0,988 frente a 0,958).
- **Niveles PROBADOS por test (Lichtman 2309.08522, Prop. 6.6, uniformes en a = N) [N, condicional al Lema E.4(i), (H-caja), [L-pend] desde ESTADO 6–8]:**
  - **V2, alcance exacto de la Prop. E.5** (solo cotas superiores de fibras de un primo A0–A5, con Q² < N^θ):
    - G₀ con paridad exacta = 0,072·G^g (antes 0,0067);
    - s* = 0,0101;
    - **una sola desigualdad unilateral de Liouville que tolera c ≤ 0,070 en ν_c (antes 0,0066): unas 10,6 veces menos paridad.** Holgura 0,0144·XV ≈ 7 % de la masa esperada de Goldbach.
  - V1 y V3 (también cotas inferiores de pares): c ≤ 0,076.
  - Con Ramanujan–Petersson (V2): c ≤ 0,112.
  - Pre-registro: L2 y L3 se cumplen. L1 se cumple en el intervalo, pero mi estimación 0,003–0,01 era baja (s* = 0,013).
- **Por qué ningún método actual da el insumo de paridad [T + P + L parcial]:**
  - Los funcionales viven en N − p que son N^{9/80}-ásperos, cuya densidad logarítmica de divisores primos es Σ_{z≤p≤N} 1/p = log(80/9) ≈ 2,18 = O(1) (Mertens).
  - Las amplificaciones de Ramaré, MR, MRT y LWW extraen ahorros que crecen con esa densidad, y los ásperos caen enteros en su conjunto excepcional.
  - **Hughes, arXiv:2612.15815 (9-12-2026)** [L, leído literal hasta §2]:
    - Prop. 4: ningún método uniforme en f baja de x(log L)/L;
    - Cor. 10: solo llega a rugosidad exp(L^{1/2}), y nosotros necesitamos N^{9/80};
    - Teorema 7: el ahorro es L^{−δ/2+η}, con δ nulo en nuestro soporte.
  - Hace falta un método específico de λ, con un factor primo y desplazamiento N, que ahorre una potencia entera de log: ≈ 100·log N con BV, ≈ 10·log N con los niveles de Lichtman. No existe ni con desplazamiento fijo. Lo mejor es (log)^{1/2−η} con primo y (log)^{1−η} para λλ en enteros.
- **H_½ y la desigualdad de Liouville siguen [H]. No se demuestra Goldbach. No hay ruptura de paridad.**
- **Siguiente:**
  - (1) el Lema E.4(i) de [L-pend] a [L] (Lichtman 2023, Prop. 6.6, línea a línea);
  - (2) certificar el dual de V2 en aritmética exacta: sería un Teorema T1′ (BV + Chen + E.4(i) + una desigualdad de Liouville con c ≤ 0,07 ⇒ Goldbach);
  - (3) el insumo de paridad: candidatos estructurales (géneros, Gross–Zagier pendiente).
- sha256:
  - nota `notas/2026-12-20_CLAUDE_blanco_paridad_minimo_y_rugosos.md` `8746bd6c327cdad38b7d1d12eb0b05ec038af3fe8ab7859dac332d0711e4ff50`
  - `numerico/d1_blanco_paridad_minimo_claude_code.py` `9faf60e15f943ef18d3c727ae7c4cc5a3fd06950f5ef192eff3370f147987ffa`; salida `97daf2deb096f166178bcde9f2deac95be8be818f46ef38cc5439cf01db2db76`
  - `numerico/d1_niveles_lichtman_por_test_claude_code.py` `703761ae423e812c32766b5547a52104521741ee5a58aa1f782e0bc5c331d4d5`
  - salidas ks_V1 `a0d032b9…`, ks_V2 `8fa80440356f6d1423e4e194aa7b07fe8d7f9218a30f62a3a73261f980fd5c73`, ks_V3 `5ac48e31…`, rp_V2 `e72f63fb…`
  - pre-registros `dff2b2f2…`, `0f8cf098…`
- **PENDIENTE (lumina-mcp, 502):** `notas/2026-12-20_CLAUDE_blanco_paridad_memoria_pendiente.json`.
- **Adenda (mismo día), Lema E.4(i) frente al texto de Lichtman 2309.08522 [L, lectura literal de §§5–6 en HTML v1; §7 sin leer]:**
  - la función de nivel (6.2), con α = 1, coincide con la usada;
  - (6.11) da la barrera Q² < N^θ;
  - (6.12) cubre λ̃^±, **pero está escrita con a fijo** (≪_{a,A,ε}). La uniformidad en 0 < |a| < x^{1+ε} está en las Props. 3.1 y 5.2.
  - Queda verificar que la prueba de la Prop. 6.6 la hereda. Lo exige su propia aplicación a Goldbach con a = N.
  - Sigue [L-pend], con la grieta localizada.
  - Nota actualizada: sha256 `e31fcbbba1902a609e419afc3495b1fc94091b0854a67c4b5928e8386d4054c5`.

## (45) 2026-12-20 — Claude Code: auditoría independiente de las reducciones de Codex (commit 1a11ad4) y las cuatro desigualdades en la escala común de paridad

- **Encargo:** directiva de LUMINA/Codex pegada por Dal («Prioridad: Máxima»). Se leyeron los documentos de la rama `codex/goldbach-reducciones-2026-12-20` sin clonar y sin ejecutar su código.
- **[T] con entradas estándar:** la reducción (1) de Reduccion_23, liminf (G + C₂ + C₃)/M ≥ 3,572302, se sostiene.
  - Usa BV con peso suave (κ → 4), el mayorante de Selberg 4S/L de Transferencia (nivel N^{1/4}) y BV en cajas.
  - Sin umbral efectivo. No hallé errores.
- **Verificado de forma independiente [T]:** el álgebra de H_f (k = 1, 2, 3; k par ⇒ 0, con **prueba propia por complementos**; k = 5 ≤ 0 en 403 perfiles; k = 7 con ambos signos); ∫w₃dμ₃ = 4 log 2 − π²/6; T = 57/10; P* = 141/5.
- **[N]:**
  - A ≈ 0,23825 (< 0,24344) y S* ≈ 0,015158 (< 0,021742);
  - la cola real 4Σ_{k≥7}∫(H_f)₊ ≲ 0,28 (Monte Carlo para k = 7 y 9, más una cota grosera para k ≥ 11) frente al certificado 0,4277. Afinando la certificación, (1) llegaría a ≈ 3,72.
- **Identidad:** [U,U] = G + (T² − 2T)M + o(M), con T² − 2T = 21,09. H-A es casi una reformulación de Goldbach.
- **Escala común** (c = −θ de ν_θ):

  | hipótesis | tolera c ≤ |
  |---|---|
  | H-A | 0,840 |
  | (2) y E⁺ | 0,507 |
  | H-B | 0,378 |
  | H_½ | 0,36 |
  | T1′ (Lichtman) | 0,070 |
  | T1 | 0,0066 |

  - Todas son de paridad: el contramodelo θ = −1 las viola todas.
  - Una tolerancia alta significa que la hipótesis pide poco más que el propio Goldbach en esa familia, no que sea fácil.
- **Abierto [H]:** si (2), H-A o H-B piden también información de capas además de la paridad, como H_½.
- **Pre-registro:** Q1, Q2, Q3 y Q5 se cumplen. **Q4 falla:** predije una cola < 0,1 y la estimación es ≲ 0,28.
- **No se demuestra Goldbach. No hay ruptura de paridad.**
- sha256:
  - nota `12d0d6541c528ca77406d1c3399e367899075638b63b402f5320e3722d76d52f`
  - script `02d57d81b7915ecac4de8636160da8061bcb20c1e5f349d0686235274d613aeb`
  - salida `f007b75705ca246b1cde1d94406bf371bf982945ca8f7733ce482fca2cc1f839`
  - pre-registro `ad3d37b1505ea8b14d15969cd5ca96c82d2f425838baa67a9efce78e68ba3bd4`

## (46) 2026-12-20 — Claude Code: por qué hoy no hay un mecanismo de paridad para N − p (cinco familias de herramientas y la propiedad que falta)

- **Encargo:** Dal, «encuentra la forma de romper la paridad… Hazlo».
- **Respuesta honesta: no tengo esa forma.** Todas las reducciones del proyecto (Claude, LUMINA, Codex y GWX) llevan al mismo objeto: el sesgo de λ(N − p) sobre N − p con pocos factores grandes, para cada N, binario y en un conjunto delgado.
- **Cinco familias de herramientas, cada una con su propiedad que falta:**
  - (a) tipo I: Dualidad y Prop. P;
  - (b) amplificación: densidad logarítmica O(1) en los ásperos, y Hughes;
  - (c) círculo binario: pierde √N;
  - (d) símbolos: dan caracteres y la paridad es un recuento [P]. Pellet funciona en F_q[t] por un Frobenius global sin análogo en ℤ;
  - (e) cocientes y funciones L: contienen a Goldbach como diagonal.
- **Lo útil que queda:**
  - certificar T1′ (c ≤ 0,07);
  - Lichtman §7;
  - afinar la cola de Codex;
  - la prueba de Gross–Zagier, que espero ciega.
- **No se rompe la paridad. No se demuestra Goldbach.**
- sha256: nota `a0aea93bd8d5392d2a73a225d0a4cc6f1e7fe0a2142f5cabd428e25d98b91fed`.

## (47) 2026-12-20 — Claude Code: tareas 1–4. Teorema T1′ certificado (c ≤ 0,071); uniformidad de Lichtman [L]; cola de Codex rigurosa (3,5923); Gross–Zagier ciega

- **Encargo:** Dal, «desarrolla 1, 2, 3 y 4».
- **(1) Teorema T1′ [T dadas BV, la criba lineal, Lichtman (L) y Chen m₀; certificado exacto].**
  - Enunciado: G(N) ≥ (0,0137492941 − 0,649984·K − o(1))·XV, si Σ_p r_z λ(N−p)Ψ(N−p) ≤ K·XV con K < 0,02115329.
  - Certificado: 16 multiplicadores racionales; desigualdad puntual verificada en las 1759 clases con fracciones exactas; excepcionales con déficit ≤ 1,31 y coste o(XV).
  - Tolerancia en ν_c: c ≤ 0,0712. T1 con BV solo daba 0,0066.
  - Aviso: confirmar con LUMINA la normalización de m₀.
- **(2) Lichtman 2309.08522:** la uniformidad en |a| < x^α con α ≤ 1 + ε la **afirma el autor** en §2 y la exige su Teorema 1.2 (G(a) ≲ 3,3907·Π_a(a) para todo par grande). La ec. (6.12) está escrita con a fijo.
  - El Lema E.4(i) pasa a **[L, afirmado por el autor]**; falta la comprobación línea a línea.
  - Corrección de ESTADO 43: la mejor constante superior de Goldbach es 3,39 (Lichtman), no la 3,91 de Wu.
- **(3) Cola de Codex, rigurosa:**
  - A ≤ 0,240112; S* ∈ [0,015129; 0,015187] exacto por capa; D ≥ 0,051442 (fórmula de Codex) ⇒ 4Σ∫(H_f)₊ ≤ **0,407714**.
  - La reducción (1) queda en **≥ 3,592286**; antes era 3,572302. La tolerancia de (2) sube a c ≤ 0,533.
  - [N] La cola real es ≈ 0,204, que llevaría (1) a ≈ 3,80 si se certificara.
- **(4) Gross–Zagier (pre-registro 75640e7e):**
  - Implementación verificada: J(−7,−8) = 11375 y J(−7,−11) = 29393.
  - Resultado (1601 pares): z = +0,48 para (−1)^{Ω(J)}, +1,11 para log|J| residualizado y +0,13 para (−1)^{ω(J)}. El control de géneros da −22,5.
  - **Ciega: pista cerrada**, como se predijo.
- **No se rompe la paridad. No se demuestra Goldbach.**
- sha256:
  - nota `9675b78f862b655d884edfe4e240f94008114795ef8d0112635cd4fe96861eea`
  - certificado T1′: script `5c3f156ed7dcaa806a0a0e861157fd88193bac08657610d0b2969350dba3314d`, salida `98a27e9d497885f948ec54b78ab7394da7c236c080b6c3b90367575d38215be3`, JSON `0becd5410034a630d515b500b4251dd377d60e3b4ea25b2ef1f4a94db5a2c470`
  - cola: script `94f7f4f176fafdf8bd500c4c56622375026222f6c02d7d9e8c52aeb70bee1acf`, salida `b3dce3c1caffd3ad7395bd26125b5ceef28b46a56768fa3c7b2400ec4a05f91c`
  - Gross–Zagier: script `ba525e584bfc4899df63c7cddc7bba8969c56bd1d05422b4783391a934252c22`, salida `ab69238f2cce607e6f3cc1a0212f64b3fcce3254de5fb5e91322644e2edaa334`, pre-registro `75640e7e08d7d2550a4cce24c657407195984a062506c80bc3b28f09e301dc6e`

## (48) 2026-12-21 — Claude Code: uniformidad de Lichtman comprobada línea a línea; m₀ reproducido; expediente de T1′ para un experto

- **Encargo:** Dal, «Desarrolla 1) la uniformidad de Lichtman, 2) la constante m₀ de Chen y 3) el expediente para un experto».
- **(1) Uniformidad de Lichtman** (texto del PDF de arXiv:2309.08522 v1, la única versión; sin revista conocida):
  - Prop. 5.2 y Lema 5.1 llevan sup en 0 < |a| < x^{1+ε}; Prop. 3.2, sup en a ≠ 0; el Lema 3.4 tiene error independiente del residuo; la Prop. 6.1 no depende de a.
  - En §7.3 el autor usa a = x (α = 1), con ϑ₁(t) = (1+t)/2 si t ≤ 25/128 y 1 − (θ+3t)/2 si no.
  - La ec. (6.12) está escrita con a fijo. El proyecto no la usa: usa la transferencia directa de 0fe600d (LUMINA/Codex, 13-12) con la reparación de 75c119c.
  - Contabilidad rehecha en fracciones exactas: x^{1−0,98δ}, x^{2−1,88δ} y x^{2−0,538125δ} (0fe600d escribe 0,53δ). Los niveles de T1′ en A0–A5 caen dentro de lo transferido.
  - La entrada (ii) de T1′ pasa a **[P + T]**. Quedan **[L]** los lemas de Maynard I/II que Lichtman declara uniformes ([27, L. 8.10], [27, Prop. 14.4], [28, L. 6.10], [27, L. 19.2]), el factor a^θ de Assing–Blomer–Li y la condición de preprint.
  - **Corrección propia de ESTADO 47:** omití que 0fe600d ya contenía la transferencia uniforme para estos pesos.
- **(2) m₀ de Chen:**
  - Misma normalización XV_N(z). El factor S₁^g(1 + 10⁻³) era solo de T2.
  - w_N ≤ r_z·W₀ en cada n, y r_z·P_c = 1_𝒫, así que la fila de Chen de T1′ es la desigualdad de 0fe600d.
  - Reproducción [N] a 30 dígitos: LM₀ = 0,997733488, Q₀ = 0,847895905, αe^γc₃ = 0,0415293722 (forma cerrada nueva con Li₂) y Δ = 0,4735. Las pérdidas cumplen la tabla; m₀ = 0,0026825 ≥ 0,0026817.
  - Cota rigurosa propia: **m₀ ≥ 0,0026787**. Con el Δ real, m₀ ≥ 0,0032365.
  - T1′ es lineal en m₀ (pendiente 0,19994). **Variante mínima:** sin la cola triple de Lichtman (U₃ = 4, sin ccf349c), m₀ ≥ −0,016288 y T1′ vale con K* = 0,01531821 (c ≤ 0,053). Sin Lichtman en Chen no da nada (umbral m₀ > −0,066).
- **(3) Expediente para un experto:** autocontenido, con resumen en inglés, enunciado, entradas y su estado, prueba, comparación con la literatura (Bombieri, Friedlander–Iwaniec, Murty–Vatwani, Huang–Li, Gou–Wang–Xu), lo que no se afirma, seis preguntas para el revisor y reproducción.
- **No se demuestra Goldbach. La paridad, (iv), sigue abierta.**
- sha256:
  - expediente `4e50743da90d80af37e8b96279bdd2a218716408839da6229e96ea4e42cfdddb`
  - nota `6c7131448fe259cb42e37d199b82db16b7f52993cea762ef97759a87c55d1f0e`
  - pre-registro `cfc8269d77cdf75219cdd9e0375a95107a6ec8f5bf18e0733b7d15540e10fc4c`
  - script `1a582ca916cae9fbcaf84ac5f3523744dabd2d37567eda95266b50ac0731a378`
  - salida `144436d297a7bad7f915b56daf87fba398baf3f4bff2704af347b37338e3d088`
  - PDF de Lichtman leído (no se guarda): `665693af46aee2d743e0a1f61c6e35464dc8113e3083b9f3546bfa7de98c55b5`
- **PENDIENTE (Supabase):**
  - notas/2026-12-21_CLAUDE_uniformidad_Lichtman_y_m0_memoria_pendiente.json (98203bd2…)
  - notas/2026-12-21_CLAUDE_expediente_T1prima_memoria_pendiente.json (b3cc4640…)

## (49) 2026-12-21 · Claude Code · Revisión del commit fe68848 de Lumina/Codex

- Objeto: `fe68848`, rama `codex/goldbach-reducciones-2026-12-20`: fórmula exacta de conteo, matriz de momentos y cotas de retención. Leído, sin ejecutar sus scripts.
- **Fórmula exacta [T], correcta:** sustitución de Kronecker en (Σ x^p)². [E] coincide con el recuento directo para todo N par ≤ 3000 y con los 14 valores del registro. Su positividad universal *es* Goldbach: reformulación, no avance.
- **Matriz de momentos [T], correcta (N = 20 reproducido):** la información de primalidad queda en los módulos grandes (hasta N^{j/2}), que el propio texto no controla.
- **Ruta analítica:** las cotas probadas (G + C ≥ 3,660; D₆ − G ≥ 7,768; D₂₃,₇ − G ≥ 12,347) valen en el modelo de paridad opuesta (C = 4; D₆ ≤ 10,96; D₂₃,₇ ≤ 13,83). Los umbrales suficientes (C ≤ 3,66; 11,294; 14,167) lo excluyen. Cada [H] es una desigualdad de paridad, igual en naturaleza que (iv) de T1′. Sin comparación de porcentajes entre normas distintas.
- [E] Normalización: G/M = 0,991, 0,955, 0,997, 1,008 (pre-registro [0,85; 1,15] cumplido). [N] S* = 0,0151579 < 0,01519109 y 4 − 2(A + S* − D) = 3,6601015 cuadran. Pruebas analíticas no auditadas.
- **Veredicto:** no acerca la demostración. Aporta una segunda reducción independiente con la misma firma que T1′. Pendiente: escribir «C ≤ 3,66 M» en la norma de T1′.
- **No se demuestra Goldbach.**
- sha256:
  - nota `24ac2f05aab0a505fb4cd3634105519e3a43ea3d6cdbce77e41dbb082d38375d`
  - script `64bdc9986efeed440f32fad49e0606bb78f9316259dcb673d90cc762278cc05e`
  - salida `c9ad9c0a58749f1e85fc6d08004ff71db421a6d283def7dd0d36830347682599`
- Clon temporal de lectura borrado. Subido después a GitHub y Supabase, junto con (50)–(52), con el OK de Dal («Ok hazlo»).

## (50) 2026-12-21 · Claude Code · Análisis del mensaje de LUMINA sobre Buium, Spec(ℤ/n) y la «geometría conjunta» de los complementos

- **Buium [T], verificado con código propio:**
  - Lema 1 (δ_ℓ(n + kℓ) ≡ δ_ℓ(n) + k mód ℓ) y Lema 2 (las derivadas iteradas hasta orden r equivalen a n mód ℓ^{r+1}) se cumplen en todos los casos probados.
  - El ejemplo N = 100 000 (87797 primo; 86897 = 113·769; diferencia 900) es exacto.
  - Cierra la pista abierta el 15-12: Buium a precisión fija son datos de congruencia. Con el Lema R (15-12) y el teorema de los números primos en progresiones, la correlación con λ es asintóticamente 0, más fuerte que «no representa exactamente».
- **Objeción a «Buium con precisión creciente: abierta».** La precisión creciente es un módulo creciente:
  - módulo < N: datos de tipo I, ciegos aun con nivel 1;
  - módulo ≥ N: es el propio número.
  - Queda cerrada en la clase de tipo I. La novedad tendría que estar en la forma de sumar, no en Buium.
- **Precisión 1,000 / 0,397:** es lo que ya registraba la tabla G1/G2 del estudio del 15-12. El objeto exacto lo es porque es el recuento (Gauss: rk₂ = ω(D) − 1).
- **Spec(ℤ/n):** correcto y estándar. La obstrucción bien formulada es que los puntos viven en características distintas y no hay un Frobenius común.
- **Geometría conjunta 𝒳_N:**
  - sus puntos son los pares (p, q) con q | N − p, es decir p ≡ N (mód q); su estructura natural de incidencias son los datos de la criba;
  - la otra estructura conjunta natural (Fourier de p + n = N) es el método del círculo;
  - una tercera tendría que parecerse a la teoría espectral, que resuelve para cada N el problema aditivo binario de divisores Σ d(n)d(N − n) (Ingham; Motohashi). λ no tiene estructura automórfica conocida.
- **No se demuestra Goldbach.**
- sha256:
  - script `834c5dc364e379f37b69016df454f6edd6cfd5b09d58b527b00d175121baa563`
  - salida `ef1dfca07b53f2db0d755e0ac8fc088be9d0e050fc32f73368f1d83696de8651`

## (51) 2026-12-21 · Claude Code · Revisión de la «interpolación Liouville–divisores» de LUMINA, y fe de erratas de K* de T1′

- **Concedo las dos precisiones de LUMINA sobre Buium (ESTADO 50):**
  - la correlación asintótica 0 del Lema R vale sobre todos los enteros, no sobre los N − p; sobre los N − p es el propio problema de paridad;
  - «módulo < N ⇒ pérdida de información» era tosco: con N = 2M y M impar, n mód M determina los n impares. Lo que importa es cómo entran los datos (recuentos promediados), no el tamaño del módulo.
  - La conclusión no cambia.
- **Identidad de interpolación [T], verificada:** λ(n) = Σ_{k=0}^{8} (−1)^k C(9, k+1) F_k(n) si Ω(n) ≤ 8, con F_k = Σ_{d²|n} τ_k(n/d²).
  - 67 patrones de exponentes, 0 fallos; falla en los 30 patrones con Ω = 9.
  - Los coeficientes son la diferencia finita de orden 9: Σ|c_k| = 2⁹ − 1 = 511.
- **Objeción de fondo: es un cambio de base, no un mecanismo.**
  - En n áspero y libre de cuadrados, F_k(n) = k^{Ω(n)}. Por tanto D_k = Σ_j k^j A_j + o(XV), donde A_j es el recuento ponderado de los N − p con j factores.
  - (D_0, …, D_8) ↔ (A_0, …, A_8) es una matriz de Vandermonde invertible. Estimar las nueve D_k con error o(XV) da todas las A_j, incluida A_1, que es el recuento de Goldbach.
  - El «control conjunto» es, pues, el problema original. La amplificación del error relativo en la capa j es Σ|c_k|k^j: 1 793 (j = 1), 168 703 (j = 4), 1,7·10⁸ (j = 8).
- **arXiv 2611.12756 (Hu, Lü, Wang, Wu; 9-11-2026):** existe.
  - Da Σ_{x<n≤2x} Λ(n)τ_k(n+h) ~ C_{k,h}·x(log x)^{k−1} para k ≥ 2 y h ≠ 0 fijo, con error o(x(log x)^{k−1}).
  - No sirve aquí, por tres razones: el desplazamiento es fijo; el error es mucho mayor que la masa de los n ásperos (del orden de x/log x con pesos Λ, unas (log x)^k veces menor); y no hay restricción de aspereza.
  - Lectura vía el HTML de arXiv, solo hasta §3.3 al pie de la letra.
- **Fe de erratas (detectada por LUMINA): el umbral de T1′ estaba redondeado hacia arriba.**
  - K* = C/y_par = 0,0211532890 con C ≥ 0,013749294123 e y_par = 101559961/156250000. El formato .8f lo redondeaba a 0,02115329.
  - Correcto: K* ≥ 0,021153289. Variante mínima: K* ≥ 0,015318205 (antes 0,01531821).
  - Corregido en el expediente, en la nota de uniformidad, en la nota del 20-12 y en los dos scripts (ahora con redondeo hacia abajo y relanzados). El JSON de multiplicadores no cambia (0becd541…).
  - Las entradas (47) y (48) y las copias ya subidas a GitHub y Supabase conservan el valor antiguo. Esta entrada las corrige.
- **No se demuestra Goldbach.**
- sha256 nuevos:
  - expediente `1c325e37d895cca85f79fb3956e081ac9bec7c198d4671ab24cdbb085cd3ff15`
  - nota de uniformidad `39f9529cb6936d46142afa8e2eb1c0edaf60486e353ea6e1cb86848753017d63`
  - nota del 20-12 `4c4b3af42e48340aad680aa44aeb26fefe2be109bb5b12d93b368a89862c0000`
  - certificado_T1prima_claude_code.py `6f860d42b6d46053c8063c00e6640b847e328d271e19707d93a8975e197cb22b`, salida `c6c7e16321b39dc52ee969b807aba68abab77fdd75b894d08716adfd4de4d47a`
  - m0_uniformidad_lichtman_claude_code.py `277d8017c0ae7028fe751913056e0dafd8c9039ddb0ac64472f6b0be99de6b83`, salida `709e352523b6b7a6f6771283e1b41c3890b89a2b00cded1e4dc7d21dd4dd379a`
  - verificacion_interpolacion_lumina_claude_code.py `f20af70074772acee7aab809e5e379af6156955cf6105065c589894ec6f638ad`
  - salida de la verificación `85de39b39c5256ffd82ac3f6f6b927cc8a4b6458753b411645e03dd40fc7f59a`

## (52) 2026-12-21 · Claude Code · Segunda fe de erratas de redondeo (detectada por LUMINA) y respuesta a su análisis

- **LUMINA reprodujo de forma independiente, con aritmética de intervalos:**
  - K* = 0,02115328900820… y, en la variante mínima, 0,01531820567030…;
  - y la amplificación por capas.
  - Retira la interpolación como vía de demostración.
- **Errata (detectada por LUMINA):** en la variante mínima, la cota inferior m₀ ≥ −0,01628801176386… se publicó como −0,016288, redondeada en la dirección favorable. Igual con C_min = 0,0099565847709… publicado como 0,0099565848.
  - Corregido: m₀ ≥ −0,016288012 y C_min ≥ 0,0099565847. El umbral K* ≥ 0,015318205 sigue valiendo.
- **Revisión propia del script m0:** cuatro impresiones de cotas redondeaban al más cercano. Ahora redondean en la dirección segura (funciones abajo/arriba). Valores corregidos:
  - LM₀ − Q₀ − 3,04·10⁻⁶ ≥ 0,1498294770 (antes …771);
  - m₀ ≥ 0,0026787016 (antes …017);
  - U₃ < 3,52986190;
  - m₀ ≥ 0,0032365285.
  - Las cifras de las notas (0,0026787 y 0,0032365) ya estaban del lado seguro.
- **Corregido en:** el expediente (líneas de la variante mínima, ahora con y_par = 0,6499837504) y la tabla de la nota de uniformidad.
  - Las entradas (48) y (51) y las copias de GitHub y Supabase conservan los valores antiguos. Esta entrada las corrige.
- **Sobre el matiz de LUMINA** («controlar una sola combinación unilateral podría no ser tan difícil como recuperar todas las capas»): es correcto. Esa combinación es exactamente la desigualdad (iv) de T1′, más débil que la asintótica de Goldbach. La interpolación no la acerca ni la aleja: es la misma suma.
- **Criterio de las tres preguntas de LUMINA** (información nueva, desigualdad nueva, validez para cada N): adoptado. Se le añade el filtro de los dos universos: la construcción tiene que distinguir la realidad del modelo de paridad opuesta.
- **No se demuestra Goldbach.**
- sha256:
  - expediente `3ea2fe8718e31da8dca209eb287c9b991a58db969d818a5707157c5b08b036d3`
  - nota de uniformidad `4b24630abea6cdc09d16edc9cd28ce8585b36d9f45c9db273f53723814fe54e5`
  - m0_uniformidad_lichtman_claude_code.py `d31596b932a624eff50194d20c2fb2e34e6e0c9a048d826c6fd5b14201f39361`
  - salida `98620af376779cf4bc8e35598fcc83fb7e782b7d8b3cc8b046d367cb4234c90e`

## (53) 2026-12-21 · Claude Code · «Hipótesis Puente II, paridad elíptica» (propuesta de LUMINA): identidad correcta, mismo muro

- **Familia E_n: y² + xy = x³ − 36n·x − n [T], verificada:**
  - c₄ = 1 + 1728n, c₆ = −(1 + 1728n), Δ = n(1 + 1728n)² (comprobado para n < 2000);
  - signos locales:
    - multiplicativa partida en q | n (y² + xy = x³ tiene tangentes racionales y = 0 e y = −x): −1 en cada uno;
    - tipo II en q | 1 + 1728n: (−1/q), cuyo producto es +1 porque 1 + 1728n ≡ 1 (mód 4);
    - buena reducción en 2 y 3; −1 en ∞.
  - Resulta W(E_n) = −(−1)^{ω(n)}, que es −λ(n) si n es libre de cuadrados. Los ejemplos 87797 y 86897 se reproducen.
- **Objeción [P]:** es el caso de Gauss otra vez. W es el producto de los signos locales, uno por cada primo de n, así que es el recuento de factores disfrazado.
  - Helfgott (2004) va en la dirección contraria: deduce los promedios de signos a partir de la cancelación de Liouville (Chowla).
  - Aquí M_E(t) = t es lineal. Sobre todos los t, Σ W(E_t) cancela por el teorema de los números primos (conocido). Sobre t = N − p es exactamente Σ λ(N − p): toda la dificultad está en la restricción a los primos desplazados, que la curva no toca.
  - La igualdad de rangos de BSD da (−1)^{rango} = W y no añade ninguna desigualdad sobre la suma.
  - En cuerpos de funciones, la equidistribución de signos en familias sale de la monodromía de Katz más Deligne, el mismo motor que Sawin–Shusterman. Sobre ℤ ese motor falta: es la misma pared que en la Hipótesis Puente I.
- **Noticia de OpenAI y BSD:** hay notas de prensa sobre manuscritos con resultados de BSD, de alcance poco claro y sin confirmación de Clay ni de la comunidad. No he leído la fuente primaria. No cambia el análisis.
- **No se demuestra Goldbach.**

## (54) 2026-12-21 · Claude Code · Revisión del repositorio público openai/math (a petición de Dal)

- **Repositorio:** 756 manuscritos en 381 familias; según su README, alrededor del 42 % de los resultados principales están formalizados en Lean. OpenAI los presenta como «datos de investigación en bruto». Leí el índice (CONTENTS.md) y dos documentos de Lean, sin descargar los PDF.
- **Familia 386 (19-12-2026):** afirma la igualdad de rangos de BSD para toda E/ℚ, la finitud de Sha y la hipótesis de Riemann para L(E, s), con formalización en Lean según su documentación. Ninguna familia trata de signos o rangos promediados en familias delgadas: el índice no contiene «root number» ni «average rank». No cambia (53).
- **Familia 007 (24-9-2026), la más cercana a nuestra paridad:** Chowla de dos puntos con promedios ordinarios.
  - Enunciado en Lean: Σ_{n≤X} λ(a₁n + b₁)·λ(a₂n + b₂) ≪_{formas} X/(log X)^c, con c absoluto, **a₁, a₂ > 0** y formas fijas no proporcionales. La constante depende de las formas.
  - Hay también un «Elliott corregido» binario bajo no pretensión uniforme.
  - **No cubre la reflexión n ↦ N − n**: pendiente negativa y desplazamiento N ≍ X, sin uniformidad. La reflexión es el problema aditivo binario, donde el arco menor falla para cada N.
  - En el índice, «Goldbach» solo aparece en la familia 013 (Ostmann, Goldbach inverso), que no es nuestro problema.
- **Idea derivada [H], pendiente de evaluar:**
  - ¿Basta, en el programa lineal de T1′, sustituir (iv) (λ(N − p) sobre primos) por una entrada binaria λ(n)λ(N − n) sobre pares ásperos (n, N − n), con tolerancia c?
  - Esa entrada mata el modelo de paridad opuesta (en él λλ ≡ −1). Pero puede haber otros contramodelos con masa (1, 1) nula y λλ equilibrado.
  - Si el programa lineal da que sí, el insumo que falta sería «Chowla binaria de reflexión sobre ásperos», prima de la familia 007, y quedaría claro qué extensión haría falta.
- **No se demuestra Goldbach.**

## (55) 2026-12-21 · Claude Code · Auditoría de «Hipótesis Puente II — Paridad elíptica» (documento de LUMINA, tareas A–F)

- **Prop. 1 [T]:** W(E_m) = −(−1)^{ω(m)} si (m, 6) = 1 y t_m = 1 + 1728m es libre de cuadrados.
  - Invariantes comprobados.
  - Signos locales:
    - multiplicativa partida en q | m (cono tangente y(y + x));
    - tipo II en q | t_m (v(Δ) = 2, v(c₄) = 1, e = 6, signo (−1/q));
    - buena reducción en 2 y 3; −1 en ∞.
  - **PARI/GP no disponible:** cypari2 no compila en Windows y no hay Sage. La comprobación independiente con PARI queda pendiente.
- **Prop. 2 [T], auditada paso a paso:**
  - q² | t con q ∤ 6A obliga a q > B;
  - Brun–Titchmarsh con q² ≤ N^{1/4};
  - Σ_{q>B} 1/q² ≪ 1/(B log B);
  - caso II ≤ N^{7/8} + N^{2/3};
  - (A, n) = 1 porque s < z.
  - El error es o(XV) de manera uniforme, aunque solo por un factor 1/log log N.
  - Observación: en §4, A(n) = A_{sgn Ψ(n)} depende del perfil de factorización de n. Es equivalente, y más limpio, separar Ψ = Ψ⁺ − Ψ⁻ con las dos familias fijas E_{A₊n} y E_{A₋n}.
- **§4 [T]:** S = 2H − M + o(XV). Es una reformulación: en el conjunto bueno, W(E_{A_σ n}) = −σλ(n) exactamente.
- **§7 [T], verificada:** la fórmula de a_ℓ coincide con el conteo directo (ℓ ≤ 31), y Σ_m a_ℓ(m) = −ℓ(2/ℓ) se cumple en los 44 primos de 5 a 199.
- **§8 [E], reproducida:**
  - N = 10⁵: 3605 complementos, 357/113/77 y 3349 (las excepciones por A cuentan solo t no libre de cuadrados; hay 75 n no libres).
  - N = 10⁶: 29421 y 27130 (en una primera ejecución).
- **Obstrucción nueva [T] (simetría de intercambio):**
  - E_{A₊n} y E_{A₋n} tienen la misma reducción en todo ℓ ≤ B (§6 de LUMINA) y signos opuestos en el conjunto bueno.
  - Sea T_± = Σ r_zΨW(E_{A±n}). Entonces T₊ = −S + o(XV) y T₋ = S + o(XV).
  - Todo método cuya cota dependa solo de datos comunes a las dos familias da la misma cota U para T₊ y T₋, y por tanto |S| ≤ U. Es decir, tendría que demostrar cancelación **bilateral** y pierde la ventaja unilateral de T1′.
- **Momento del rango [P]:**
  - 1_{r impar} ≤ r exigiría que el rango analítico medio ponderado fuera ≤ 1/2 + O(K*): la conjetura «minimalista», en una familia delgada y para cada N.
  - Las cotas por fórmula explícita usan promedios de a_ℓ sobre p, que son datos de tipo I (ver §7). Valen igual en el universo de paridad invertida, así que no pueden bajar de M/2 + K*XV/2.
  - BSD solo añade (−1)^{rango} = W. Los rangos de Selmer usan condiciones locales en los primos de n (es decir, la factorización), y su paridad es W (Dokchitser).
- **Veredicto:** representación elíptica correcta y técnicamente limpia, con excepciones o(XV). Como mecanismo, queda cerrada: [T] para los datos invariantes por el intercambio y [P] para los métodos de tipo I en general.
- **No se demuestra Goldbach.**
- sha256:
  - script `55326bedafeff6747ccb341f5772337748f6398617f46f67cbcae621835f935d`
  - salida `7543cf63b5fc93f64809f7bb419e4d5bd67c3c80a276fd20a001d6d8171a330e`

## (56) 2026-12-21 · Claude Code · Hipótesis Puente III (Chowla binaria de reflexión): el contramodelo pre-registrado falla y el umbral 0,354 se retira

- Encargo de Dal («Hazlo»). Nota: `notas/2026-12-21_CLAUDE_puente_III_resultado.md`.
- **Pregunta.** H_λλ(θ): Σ_{d|n, e|N−n} λ(n)λ(N−n) = o(cuenta) para d, e ≤ N^θ. ¿Bastaría para forzar parejas de primos? H_λλ es abierta para N individual incluso con d = e = 1; OpenAI 007 no cubre n ↦ N − n (ver (54)).
- **Veredicto pre-registrado [E]** (N = 10⁷, θ = 1/4, contramodelo a = 1 − λλφ con interruptor de primos medios):
  - P1 cumple: 24690 parejas verdaderas, Σa = 0.
  - P3 cumple: Selberg 1,000.
  - P4: el cruce (0,348) cumple; el criterio de error falla en θ = 0,20 (+30 %).
  - **P2 falla:** λλ 4,1 %; unilateral 87,5 % frente al umbral del 90 %; tipo I 95,8 %.
  - Una ejecución preliminar a N = 3·10⁶ (mismo script) dio λλ 1,3 % y un cruce en 0,349.
  - **El umbral 1/(2√2) ≈ 0,354 queda retirado.** El error fue mío: supuse que φ era ortogonal a los módulos ≤ N^θ, y solo lo es para d = N^{o(1)}.
- **Diagnóstico post hoc [E], no pre-registrado:**
  - Identidad [T]: la prueba λλ vale −Σ_AP φ, una cantidad determinista.
  - Tener un primo medio está correlacionado con d | n cuando τ = log d/log N es comparable a θ. El sesgo es estable en N; por ejemplo, con d = 16 la media de φ es −0,085, −0,068 y −0,057 para N = 10⁶, 3·10⁶ y 10⁷.
  - La reparación por celdas de la parte lisa reduce el sesgo a un tercio. Quedan celdas con P₀ > 1/2: del 1,6 % al 2,1 % de los pares.
  - **Variante C** (a = 1 en esas celdas): λλ al nivel del ruido en el 100 % de las pruebas (N = 10⁶, 3·10⁶, 10⁷; 12 y 24 cubetas). Tipo I y unilateral fallan en los módulos pequeños, con desviación relativa del 0,6 % al 5 %. La unilateral (1,1) baja despacio: 1,16 %, 0,99 %, 0,95 % (~1/log²N [H]).
- **Qué queda [P]:**
  - La Chowla de reflexión con módulos fijos no basta (precisión o(cuenta)).
  - Si la variante C vale, tampoco basta para θ < θ_C = 1/(1 + e^{√2−1}) ≈ 0,3979. Aquí P₀ de la celda áspera tiende a (uω(u))^{−2}, con u = 1/θ: asintótico 0,1983 a θ = 1/4; empírico 0,260, 0,246 y 0,237.
  - La franja [0,398; 1/2) queda abierta y es un programa lineal. Dualidad de Farkas [T]: los pesos g ≥ 0 nunca certifican (paridad), así que haría falta un peso con cambios de signo.
- **No se demuestra Goldbach.** Subido a GitHub con el OK de Dal («Sube tus investigaciones a Github»); no enviado a LUMINA.
- sha256:
  - pre-registro `679577b7f6b133b9f0b85c1e0845e9914ec6ed4c51b6afd76f998481b22ea3de`
  - script pre-registrado `583dab76aad3c27d99cd8c5e8ac9f3146e3ca3d0d8234817735169a4f8c68520`
  - salida `1eb293b08d5eb620775acabbdccbb9a95a0132af73dc97ba2987c3cf13ccaa6d`
  - script post hoc `34e5739daa3defaf836a2ed07ace1c596aed733d0318861d752a0a1a9d027ee2`
  - salida `26a6b33cfcc67cf22be73f21aa29e9004a45209408faae6e1846a4dbd7fba591`
  - nota `be82c8f7074726b49640557e00757778871c442deaae20dbc31c22709584d7f6`

## (57) 2026-12-21 · Claude Code · Revisión del borrador de Codex «distancias distintas entre compuestos» (commit 0dbadaf)

- A petición de Dal. Nota: `notas/2026-12-21_CLAUDE_revision_distancias_Codex_0dbadaf.md`. Leí el borrador y no ejecuté el verificador de Codex; la comprobación numérica es con código propio.
- **Correcto [T]:**
  - W(p) = log p para p > R (error numérico 7·10⁻¹⁵);
  - 𝔖 ≥ 9/8 (cota gruesa: el mínimo real es 2C₂ ≈ 1,3203, así que el margen podría ser ≈ 0,32 en lugar de 1/8);
  - el teorema condicional (H) ⇒ (P*P)(X) ≥ X/8, casi inmediato.
- **Lema (2) [L-pend]:** el esquema de circuitos rotos parece correcto. Su consecuencia es T_k = M_k(1 + O(X^{−1+o(1)})) + o(X^k): las configuraciones de distancias distintas no aportan información propia.
- **Qué es (H) [T]:** max|E| ≤ M_k^{1/k} ≤ (2X)^{1/k}·max|E|, con (2X)^{1/k} → √e cuando k = 2⌈log X⌉. Así, (H) es en esencia una cota del máximo. Extendiendo (1) a todo s [P], equivale a una Goldbach cuantitativa, uniforme y de dos lados.
- **Paridad [P]:** el lado superior exige r(s) ≲ 1,46–1,76 veces el término principal, por debajo del factor 2 de la paridad de Selberg. (H) necesita información sensible a la paridad en las dos direcciones y es más fuerte que Goldbach.
- **La obstrucción de orden fijo** es correcta, pero es un efecto de normalización de la truncación en R = exp(√log X): con un error δ, hace falta k > log X / log(1/δ).
- **Números [E]** (X = 2¹⁶ a 2²²):
  - reproduzco al dígito las cifras de Codex (E(X)/X = −3,4579 y norma 15,214);
  - (P*P)(X)/X − 𝔖 vale ±0,02, mientras que E(X)/X va de −2,3 a −3,6: todo viene de la aproximación por W;
  - la norma crece de 15 a 36, y entre el 41 % y el 59 % de los s tienen |E(s)| > X. No se puede contrastar en rangos accesibles.
- **Sugerencias:** una versión de un solo lado, Σ(E⁻)^k; un nivel R = X^θ mediante Bombieri–Vinogradov; el margen 2C₂ − 1.
- **Concordancia:** los docs 212–214 de Muse (contramodelos de LUMINA en la relajación de T1′, ligadura diagonal cerrada) llegan al mismo diagnóstico que (56) por otra vía. El dato que falta tiene que ser bilineal o global y sensible a la paridad.
- **No se demuestra Goldbach.**
- sha256:
  - nota `8e973981e5352e2cae1bfe4f9ab9445a2631949daff10095c9a6283866c7dc3b`
  - script `b80d33b512c6093e3a9e954d7d127bf9e5eee97832aff9ebe966078b1c20b1af`
  - salida `9279698e776f4f456c552a6983a2d015aa114e086c315cdc83a592300799c896`

## (58) 2026-12-21 · Claude Code · Frentes de Muse en la escala común; variante C pre-registrada (respaldada hasta θ = 0,30); Supabase (56)–(57)

- Encargo de Dal: «Haz todo». Nota: `notas/2026-12-21_CLAUDE_escala_comun_frentes_y_varianteC.md`.
- **(a) Escala común** ν_θ de (45), donde G(c) = (1 − c)M:
  - **Frente 1 de Muse** (II ≥ −N𝔖/6 ⟺ R ≥ N𝔖/6, por (29)): tolera **c ≤ 5/6 ≈ 0,833** [P]. Queda junto a H-A (0,840): pide exactamente su conclusión. Es Goldbach cuantitativa localizada, no un blanco más pequeño. El soporte h ≤ ⌊42 log log log N⌋ está [L-pend], porque no tengo los docs 194–205.
  - El **frente 2** tal como lo enuncia Muse (cancelación completa) tolera c → 0. T1′ lo relaja a c ≤ 0,071.
  - Límite de la escala [P]: tol(H) ≤ 1 − κ si H implica G ≥ κM; la escala mide cercanía a Goldbach, no facilidad de prueba.
  - **Corrección mía:** había sugerido a Dal que T1′ sería la más débil. En esta escala es de las más exigentes. Su mérito es la forma (una suma de Liouville sobre N − p, acotada por un solo lado), no el tamaño.
- **(b) Variante C, pre-registrada [E]** (N = 10⁶ y 10⁷; θ = 0,25 · 0,30 · 0,35 · 0,38):
  - C1 se cumple. P₀ de la celda áspera: 0,260→0,237; 0,351→0,333; 0,463→0,453.
  - C2 se cumple: Σa = 0.
  - C3 se cumple: λλ hasta N^θ al nivel del ruido en al menos el 98 % de las pruebas; el control original queda entre el 4 % y el 18 %.
  - C4 se cumple en 0,25 y 0,30. **Falla en 0,35:** la desviación de los módulos pequeños sube de 1,8 % a 3,0 % (tipo I) y de 1,4 % a 2,3 % (unilateral).
  - **θ = 0,38 no es construible** a esta escala (P₀ = 0,555 y 0,539 > 1/2).
  - Veredicto: **respaldada hasta θ = 0,30; el umbral asintótico 0,398 no recibe apoyo.** Mi predicción global (hasta 0,35) falló.
  - Las celdas con a = 1 pasan del 2 % al 30 % y al 60 % de los pares según crece θ.
- **(c) Supabase:** subidos los registros de (56) y (57). El recibo tiene 45 entradas, las 45 verificadas por GET con sha256 coincidente.
- **No se demuestra Goldbach.** Sin subir a GitHub (pendiente del OK de Dal); no enviado a LUMINA.
- sha256:
  - pre-registro `212b8cbc5f2ebd17130224db80c66ff59d66471831b84da0f09f404e76a35d76`
  - script `79b088e74ff046d35ed5f7941502a3e7b0a99539f28b7befda86a0e32f7c4a44`
  - salida `8b49d24a2afc3d490d806756f37039a2b381aefa723227292f07c1829696aa4a`
  - nota `9ece54b981535fe4701109fcc644cb04d478bec08203390e1081d9676cf775da`

## (59) 2026-12-21 · Claude Code · Puente IV: la paridad de T1′ es un dato de tipo II (el Q2′ de la vía LWW); dos rutas cerradas con prueba; experimento pre-registrado a la escala de la paridad (Q1–Q5 pasan)

- **Disparador:** Dal: «concentra tus esfuerzos… crea una idea si es posible para romper la paridad… ataca donde tienes que atacar».
- **Cadena [P]:** T1′ ⇐ BV(λ·r_z) [L] + B_II [H] (Heath-Brown con k = 3: tipo I de nivel N^{1/2}, tipo II con M ∈ [N^{1/3}, N^{1/2}]; Prop. IV.1, A₀ [L-pend]).
  - Por Cauchy–Schwarz, B_II ⇐ C_avg: Σ_{m,m′}|Σ_n λ(N−mn)λ(N−m′n)|. Con a = N − mn y b = N − m′n se tiene m′a − mb = N(m′ − m): **es Q2′ de ESTADO (32)**. La vía LWW por reflexión y la bilineal piden el mismo dato.
  - Forma matricial: CNR_N, σ₁(λ(N − uv)) ≤ L^{−A}‖A‖_F.
- **Filtro de los dos universos [T]:** λ̃(k) = λ(N − k) tiene los datos de tipo I de λ, pero da A_N = λ(u)λ(v), de rango uno. B_II no se sigue del tipo I.
- **Puertas cerradas [T]:**
  - (IV.2) la cota por símbolo de Helson ahorra como mucho (|𝒟|/UV)^{1/2} ≈ (log N)^{−0,043} (Ford);
  - (IV.3) existe χ completamente multiplicativo con |Σ_{y<N} λ(N−y)χ(y)| ≥ N/(3 log N): copia λ(N − p) en los primos de (N/2, N) y es de Steinhaus en el resto. La Elliott global uniforme en χ es falsa a la escala de la paridad. No repetir esa ruta; solo sobrevive la versión localizada en la caja, que es un caso de B_II.
- **Fuerza del dato [T]:** (IV.4) CNR_N ⇒ Σ_y r(y)λ(y)λ(N−y) ≤ s1·UV, una Corrádi–Kátai ponderada. Corrádi–Kátai sigue abierta según Caolin–Yang 2611.10499 (§4 leído vía resumen). Puente IV no es un atajo: es la forma exacta del dato.
- **Experimento pre-registrado:** 22 corridas, N = 10⁶, 10⁶+2, 10⁷, 10⁷+2 y 10⁸; formas cuadrada, tercio y cuarto; variantes pura y rugosa. **Q1–Q5 PASAN.**
  - s1 ver/azar entre 0,957 y 1,028 (en 10⁸, entre 0,996 y 1,003).
  - Sensibilidad en N = 10⁸, variante pura: una componente de rango uno de tamaño 1/log N da 1,763, 1,374 y 1,104; BBP predecía 1,77, 1,37 y 1,106.
  - Máx |z| = 3,41 en 88 familias; el modelo falso (λλ) da z de +82 a +2366.
  - **Límite:** en la variante rugosa, la escala de la paridad solo se resuelve en 10⁸ cuadrada (1,124).
- **Prueba de humo:** antes de las corridas hubo una en N = 10⁵, fuera del registro.
- **Lectura:** evidencia [N] de que el dato que falta es verdadero numéricamente. No es una prueba.
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - notas/PREREG_20261221_puente_IV_caja_bilineal_claude_code.md `afa7c7663607ccc9338b3efe89ac12433b5a49bb11da0d54f12d791c2cc9274c`
  - numerico/puente_IV_caja_bilineal_claude_code.py `126dde19d22ef165f06eb62093db15586a22ee55c6837e1ab46193f77960bb1d`
  - numerico/resultados/20261221_puente_IV_caja_bilineal_claude_code.txt `2e017332df23acd32aa98205d79a12578a2aaab22a643e0362c6e4696d37c1fe`
  - notas/2026-12-21_CLAUDE_puente_IV_liouville_reflejado_formas_bilineales.md `d9097b675dcdd10afbc2892946409ce9485cbe4e021739a9f2cc5192ad2eb93e`
- **Subido a GitHub y Supabase con el OK de Dal** («Ok sube a GitHub y supabase»). JSON: notas/2026-12-21_CLAUDE_puente_IV_memoria_pendiente.json.

## (60) 2026-12-21 · Claude Code · Puente IV-b: la máscara rugosa es intrínseca (las torsiones de criba no la quitan; errata de (59) §4); la variante rugosa en N = 10⁹ a la escala de la paridad (R1–R5 y T1–T4 pasan)

- **Disparador:** Dal: «Hazlo», sobre el paso 2 de (59): la variante rugosa con torsiones de criba en N = 10⁸–10⁹.
- **Estructura de la máscara [T]:**
  - p | N: r_z da la máscara producto 1_{p∤u}·1_{p∤v}.
  - p ∤ N: torsiones por subretículo, M = Σ_{d|P′} μ(d)·⊕_a A_{d,a}, con A_{d,a} = λ(d)·[λ((N − uv)/d)]_{u≡a, v≡Nā}. Por tanto σ₁(M) ≤ Σ_d máx_a σ₁(A_{d,a}).
- **Prop. IVb.1 [T]:** para d ≥ 2U las clases de columnas son disjuntas y B_d no cancela para β arbitrario. Las cotas término a término exigen D ≤ mín(U, V)·L^{−2A}.
- **Prop. IVb.2 [T + criba lineal T-lit]:** a ese nivel, el residuo del sándwich Λ^− ≤ r_z ≤ Λ^+ es la fracción fija F(s) − f(s) de la masa, con s = 80μ/9.
  - Vale 0,391 (μ = 1/3), 0,118 (0,4), 0,043 (0,45) y 0,0148 (1/2). Nunca es L^{−A}, así que la ruta de torsiones no da B_II(A).
  - F − f ≤ 0,0212 solo para μ ≥ 0,4836; la comparación con K* mezcla normas y es indicativa.
  - [D] f y F son óptimas con solo información de nivel D (ejemplo de Selberg). **La máscara es intrínseca:** B_II hay que probarlo para g = λ·r_z como un todo.
- **Errata de (59) §4:** el «e^{−s} ≈ 0,012 con D = N^{1/2}, debe caber en K*» queda sustituido por IVb.1–2.
- **Experimento pre-registrado:** 12 corridas, N = 10⁸, 10⁸ + 2, 10⁹ y 10⁹ + 2; formas cuadrada, tercio y cuarto. La inclusión–exclusión es exacta (P′ = 21 o 35) y se verifica en código. **R1–R5 y T1–T4 PASAN.**
  - Matriz rugosa M: s1 ver/azar entre 0,9920 y 1,0077; máx |z| = 2,22 en 48 valores.
  - Sensibilidad en 10⁹ (falso_ε/azar): cuadrada 1,514 y 1,469 (campo medio 1,522 y 1,464); tercio 1,093 y 1,084, **por poco** (mínimos 1,091 y 1,080). El campo medio sobreestima las formas rectangulares enmascaradas (≈ 52 % del exceso; explicación post hoc).
  - Cuarto: no resuelve la escala.
  - Bloques torcidos: BBP acierta al centésimo (10⁹ cuadrada d = 1: 1,768 frente a 1,770; d = 3: 1,196 frente a 1,2005). Los bloques con d ≥ 5 no resuelven la escala en N ≤ 10⁹ (límite declarado).
  - T4: σ₁(M)/cota entre 0,39 y 0,54.
- **Prueba de humo:** antes de las corridas hubo una en N = 10⁶, fuera del registro.
- **Lectura [N]:** en N = 10⁹ el objeto exacto de B_II para g = λ·r_z es indistinguible del azar, con sensibilidad demostrada a la escala de la paridad en las formas cuadrada y tercio. Esto cierra el «límite honesto» de (59). Es evidencia, no prueba.
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - notas/PREREG_20261221_puente_IVb_variante_rugosa_torsiones_claude_code.md `6c7a910433ebbc79dcf474132df2e6e61946cd9b035e7f932b40ead27fbdceb0`
  - numerico/puente_IVb_rugosa_torsiones_claude_code.py `dbc3fa029302d29ec8d8d42e47dcb817ddb06e8fd4f967b335d01700a283b2c8`
  - numerico/resultados/20261221_puente_IVb_rugosa_torsiones_claude_code.txt `f2fd6b83e51c2122cbbc1b01dd94d5f8fd08ee50e768a0907430f8d7bfd4cebc`
  - notas/2026-12-21_CLAUDE_puente_IVb_mascara_rugosa_intrinseca.md `640a78f12b9f1c8db7bbe10f5b11586c7bb34aa620219ec702970c27aa4d14cd`
- **Subido a GitHub y Supabase con el OK de Dal** («Sube a todo por favor»). JSON: notas/2026-12-21_CLAUDE_puente_IVb_memoria_pendiente.json.

## (61) 2026-12-21 · Claude Code · Puente IV-c: A₀ = 8 explícito; el término principal de T1′ (errata de (59) §1.2–1.4); variante de Harman: B_II° con ahorro o(1) basta desde N^{0,3428} (P1–P5 pasan)

- **Disparador:** Dal: «Continua con el 1», el paso 1 de (60): A₀ explícito en la Prop. IV.1 y la variante de Harman.
- **Errata de (59) [P; constantes N]:**
  - g = λ·r_z·Ψ(N − ·) tiene término principal, T_Ψ = −1,366·10⁻³ por unidad de masa prima. Además Σ_{k<N} h(k) ≈ −0,00682·N/log N.
  - Por tanto:
    - el «no hay término principal» de (59) §1.2 es falso para g (para λ·r_z sola es una constante fija ≈ −9·10⁻⁹, no cero);
    - B_II(A) de (1.3) con |α|, |β| ≤ τ₆ es falsa para A > 1 (α = β = 1).
  - B_II, C_avg y CNR_N se enuncian para g° = g − g♮, con g♮ = r_z·⟨λΨ⟩.
  - La conclusión pasa a ser S ≤ (T_Ψ·f(40/9) + o(1))·XV (Prop. IV.1′). La máscara no tiene asintótica, solo f = 0,992685 y F = 1,007452.
  - T1′ sigue, incluso sin usar el signo de T_Ψ (|T_Ψ|·F ≈ 0,00138 < K*). Los experimentos de (59) y (60) usan λ·r_z sin Ψ y no se ven afectados.
- **A₀ [P, bordes L-pend]:**
  - Heath-Brown con k = 3 y normalización τ₆: (log₂N)⁶ ≈ 9,02·(log N)⁶ cajas, más un log por el factor log n₁, más el objetivo o(N/log N). Resultado: **A > 8**.
  - Vaughan con U = V = N^{1/4}: A > 4, pero en [N^{1/4}, N^{1/2}]. Ninguna de las dos domina a la otra.
- **Variante de Harman [P; método T-lit]:**
  - Buchstab en w = N^{1−2θ} e iteración hasta N^ε. Los primos extraídos miden menos que la ventana [θ, 1 − θ], así que no la saltan.
  - Coeficientes acotados (productos de primos e indicadores de ásperos), O(1) piezas, desacople en cajas δ.
  - **Basta un ahorro o(1)** relativo a la masa (B_II°_H) en [N^{1/3}, N^{1/2}]. Se sigue de B_II°(A > 2): estrictamente más débil que A₀ = 8.
- **Rangos [T para L₂; T salvo T-lit para M°_cr; N para las demás]:**
  - Con B_II° solo en [N^θ, N^{1/2}], se descartan los n = pqr de R₂(θ) = {1−2θ ≤ b < a < θ, b ≤ 1−a−b < θ}. El cofactor es primo para θ < 2/5.
  - Masa L₂(θ) en forma cerrada, contrastada con la integral doble a 5,2·10⁻¹⁰. L₂(0,35) = 0,011271.
  - T1′ vale si T_Ψ·f + L₂(θ)·M° < K*. **θ_max ≥ 0,3428** con M°_cr = B°·F(40/9) = 6,192972 (B° = 6,147166).
  - Otras lecturas: 0,3568 con el LP de criba [N]; 0,3677 con el modelo [N]; 0,3422 en la versión robusta. Con la variante mínima K*: 0,3414.
- **Pre-registro:** P1–P5 PASAN. La corrección de la fórmula (término principal separado) es **post hoc**, en un script aparte. Su expectativa, escrita antes de correrlo ([0,3426; 0,3428]), se cumplió. La cifra principal no cambia.
- **Lectura:** el dato de paridad de T1′ queda reducido, por esta ruta, a B_II°_H(0,3428). Un universo con G = 0 que cumpla BV(g°) lo viola en una fracción fija de la masa. Sigue siendo un dato de paridad abierto (desplazamiento ≍ N).
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - notas/PREREG_20261221_puente_IVc_A0_y_variante_Harman_claude_code.md `cefaced76b527fe9553338e0b106ed155836ca257f839b4a4dc7930ca425aa54`
  - numerico/puente_IVc_A0_harman_claude_code.py `f6343283a0bb520e071ed61a3418f1cd64b82dabebd8c4cb5a74bbe4fafe331d`
  - numerico/resultados/20261221_puente_IVc_A0_harman_claude_code.txt `5b21850910f19058c243caaeaa8c7ce28f3bbc0bcf2b4e9cbc7b38d4e7339f32`
  - numerico/puente_IVc_correccion_posthoc_claude_code.py `ed74c0681b168d054fc0923e1069e76c09569dd1d9f82fe1625e53ec88bdac40`
  - numerico/resultados/20261221_puente_IVc_correccion_posthoc_claude_code.txt `f5e1da5a2fc3df6ff2dc9a0c46900435a2cd28da645a81522834c7aa67635cb0`
  - notas/2026-12-21_CLAUDE_puente_IVc_A0_y_variante_Harman.md `9650e1f8f6197c9464b0cd3358a80cc99b15f9529efb6a547831633a5a61cb66`
- **Subido a GitHub y Supabase con el OK de Dal** («Sube todo por favor no necesitas preguntar»). JSON: notas/2026-12-21_CLAUDE_puente_IVc_memoria_pendiente.json.

## (62) 2026-12-21 · Claude Code · Rigidez y entropía con reflexión: dos intentos de mecanismo nuevo, ninguno supera la barrera de paridad (universo con un único fallo; P0–P5 pasan)

- **Disparador:** Dal: «Dime la verdad... Has intentado resolver la paridad o crear algo nuevo para romperla?» y después «Intenta las 2 por favor...». Las dos ideas son la rigidez y la entropía con reflexión.
- **Rigidez [T + N + P]:**
  - R.1 [T]: si G(N0) = 0, en N0 + d solo quedan prohibidas las representaciones con q − d primo, una fracción ≈ 2𝔖(d)/log N [H].
  - R.2 [T]: reasignación exacta. Se quita un miembro de cada par de Goldbach y se compensa en los p con N0 − p compuesto z-áspero. Queda G_w(N0) = 0, y ninguna criba por primos < z, a ningún nivel, distingue w de Λ en N0. No usa pesos λ, así que no es el Selberg desplazado.
  - Experimento pre-registrado en N0 = 4·10⁶, 4·10⁶ + 2 y 4·10⁶ + 4, con z = 45: **P0–P5 PASAN.**
    - Ningún otro fallo en [√N0, 2N0]; R_w/R ∈ [0,960; 1,027].
    - Las clases N0 mod ℓ (ℓ ∈ [z, √N0]) lo delatan: todas positivas, de 6,86 a 14,18 veces el error de los primos. Las de los vecinos N0 ± 2k no lo ven (≤ 0,816).
    - Punto débil: en módulos pequeños da 1,08–1,33 (umbral 1,5; la calibración daba 0,93).
  - R.3 [P]: BV en las clases N0 mod ℓ más la conmutación de Chen excluyen los modelos exactos. Lo que sobrevive tiene que ser balanceado, y su admisibilidad es BV(g°), un enunciado binario. La rigidez no añade información: lo que excluye un fallo en N0 vive en N0.
- **Entropía con reflexión [T + P]:**
  - E.1 [T]: hay una identidad de órbita (la correlación en N es la parte m | k de la de mN), pero solo para funciones completamente multiplicativas (λλ). No vale para Λ, y r_z la anula para m con primos < z.
  - E.2 [T]: con N fijo no hay promedio invariante por dilatación. Con promedio logarítmico en N, el resultado es más débil que lo ya conocido.
  - E.3 [T]: la órbita {mN} es rala. L² con Davenport exige N < (log Y)^{2A}, y MR(T) exige desplazamientos consecutivos. Son obstáculos de estos métodos.
  - E.4 [P]: juntas, harían falta ≥ X^{0,345} múltiplos, y la entropía solo da escalas pequeñas. Falta una potencia de X.
- **Lectura:** las dos se reducen al dato individual B_II°_H(0,3428) en N0 de (61). Lo nuevo (R.3) es modesto y no tiene revisión de literatura.
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - notas/PREREG_20261221_rigidez_un_fallo_claude_code.md `ef52db7274e65884c004a36aa26657110f38e00a92faca31815f16bf9c9d8ecd` (sellado a las 18:40 EST, antes de la corrida oficial)
  - numerico/rigidez_un_fallo_claude_code.py `b19ff830540aae69a651bc219d701d6284a029dcc09437ff05511575ab4bed83`
  - numerico/resultados/20261221_rigidez_un_fallo_claude_code.txt `105242ef422c091ae93dab36dc4cf26f962b095695ebe6d4289b8350e02cec9f`
  - notas/2026-12-21_CLAUDE_rigidez_y_entropia_con_reflexion.md `27502c91d0af9ac2ff8257588fa2807e5ed5802bcc5ba3b68093abaed956d564`
- **Subido a GitHub y Supabase**, con el permiso permanente de Dal del 21-12 («no necesitas preguntar / Terminando debes hacerlo»). JSON: notas/2026-12-21_CLAUDE_rigidez_entropia_memoria_pendiente.json.
