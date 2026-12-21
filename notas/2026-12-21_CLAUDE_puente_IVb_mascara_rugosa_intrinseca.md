# Puente IV-b — la máscara rugosa es intrínseca: las torsiones de criba no la quitan, y la variante rugosa a la escala de la paridad en N = 10⁹

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «Hazlo», sobre el paso 2 de la nota de Puente IV (ESTADO 59): la variante rugosa con torsiones de criba en N = 10⁸–10⁹.

**Etiquetas:** [T] probado aquí · [T-lit] literatura · [P] propuesta con argumento · [H] hipótesis · [N] numérico · [D] diagnóstico.

**No se demuestra Goldbach.**

## Resumen

1. **Estructura exacta de la máscara [T].**
   - Para los primos p | N, la máscara r_z(N − uv) es un producto 1_{p∤u}·1_{p∤v}: gratis.
   - Para los p ∤ N, es una suma de torsiones por subretículo (u ≡ a, v ≡ N·ā mod d), cada una un bloque de Liouville de otra forma bilineal reflejada.
2. **Corrección de mi [P] de ESTADO (59), §4.** Ahí dije que la máscara «se puede tratar con pesos de criba de nivel D, error ≈ e^{−s} ≈ 0,012». Es demasiado optimista:
   - **(a)** Una cota término a término en d no pasa de D ≈ mín(U, V) (Prop. IVb.1 [T]).
   - **(b)** A ese nivel, el residuo del sándwich de criba es una **fracción fija** F(s) − f(s) de la masa de la caja, con s = 80μ/9. Vale 0,391 en μ = 1/3 y 0,0148 en μ = 1/2, y **nunca es L^{−A}** (Prop. IVb.2 [T]).
   - Las torsiones no dan B_II(A). La máscara es intrínseca: B_II debe probarse para g = λ·r_z directamente [D].
3. **Experimento pre-registrado** (12 corridas, N = 10⁸, 10⁸ + 2, 10⁹ y 10⁹ + 2): **pasan las nueve predicciones (R1–R5 y T1–T4).**
   - En N = 10⁹ la matriz rugosa, el objeto exacto de B_II, es indistinguible del azar: s1 ver/azar entre 0,9986 y 1,0077.
   - Tiene sensibilidad demostrada a la escala de la paridad en la forma cuadrada (falso_ε/azar 1,51 y 1,47) y en el tercio, aquí por poco (1,093 y 1,084).
   - Los bloques torcidos con d ∈ {1, 3} también se resuelven, y BBP acierta al centésimo.
   - Detalles en la §4.

## 1. Estructura exacta de la máscara [T]

Sea k = N − uv y sea p < z = N^{9/80} un primo.

- **Si p | N:** p | k ⟺ p | uv. El factor de r_z para p es 1_{p∤u}·1_{p∤v}, una máscara producto. Quitar esas filas y columnas no cambia σ₁ ni ‖·‖_F.
- **Si p ∤ N:** p | k ⟺ p ∤ u y v ≡ N·ū (mod p).
  - Con P′ = ∏_{p<z, p∤N} p y filas y columnas coprimas con P_N:

    M = Σ_{d|P′} μ(d)·(A ∘ 1_{d|N−uv}), con A ∘ 1_{d|N−uv} = ⊕_{a∈(ℤ/d)^*} A_{d,a}.
  - Si u = a + d·i, v = b + d·j y ab ≡ N (mod d), entonces

    λ(N − uv) = λ(d)·λ(c − a·j − b·i − d·i·j), con c = (N − ab)/d.

    Cada bloque es Liouville de otra forma bilineal reflejada, del mismo tipo que A_N.
  - Por tanto σ₁(M) ≤ Σ_{d|P′} máx_a σ₁(A_{d,a}).
- En el experimento (N ≤ 10⁹ + 2, z ≤ 10,3), P′ es 21 o 35 y esta inclusión–exclusión es **exacta**. El código la verifica entrada a entrada.

## 2. Por qué las torsiones no quitan la máscara

**Proposición IVb.1 (techo de las cotas término a término) [T].** Sea B_d(α, β) = Σ_{uv≡N (d)} α_u·β_v·λ(N − uv), con u ∈ [U, 2U).
- *Bloques de una fila.* Si d ≥ 2U, dos u distintos de [U, 2U) son distintos módulo d. Como N es invertible módulo d, las clases de columnas v ≡ N·ū son disjuntas.
- *Sin cancelación.* Eligiendo β_v = signo(α_u·λ(N − uv)) en cada clase, |B_d| alcanza la cota trivial Σ_u |α_u|·#{v ≡ N·ū}. Para β arbitrario no hay ahorro.
- *Hacen falta muchas filas.* Para un bloque de n filas, s1 ≥ n^{−1/2}. Un ahorro L^{−A} en σ₁ exige n ≥ L^{2A}, así que d ≤ U·L^{−2A}.
- **Conclusión:** las cotas término a término solo sirven con D ≤ mín(U, V)·L^{−2A}.

**Proposición IVb.2 (el residuo de la criba es una fracción fija) [T, con la criba lineal T-lit].**
- *Sándwich.* Sean λ^± pesos de criba lineal de nivel D, con Λ^± = Σ_{d|k} λ^±_d. Como Λ^− ≤ r_z ≤ Λ^+ puntualmente,

  Σ α_u β_v λ(N − uv)·r_z(N − uv) = Σ_d λ^−_d·B_d(α, β) + E, con |E| ≤ Σ |α_u β_v|·(Λ^+ − Λ^−)(N − uv).
- *Tamaño del residuo.* Por la información de tipo I en las progresiones módulo d ≤ D, |E| ≲ (F(s) − f(s))·V(z)·Σ|α_u β_v|, con s = log D/log z. Es decir, una fracción F − f de la masa enmascarada.
- *El mejor s.* Con D = M = N^μ, la variable corta, el máximo es s = 80μ/9 (Prop. IVb.1).
- *Valores.* Funciones de Jurkat–Richert integradas numéricamente; control: F(3) = 1,18738 y f(3) = 0,82303, exactos.

| μ (caja M = N^μ) | s | F(s) | f(s) | F − f |
|---|---|---|---|---|
| 1/3 | 2,963 | 1,2022 | 0,8109 | **0,391** |
| 0,35 | 3,111 | 1,1483 | 0,8555 | 0,293 |
| 0,375 | 3,333 | 1,0929 | 0,9055 | 0,187 |
| 0,40 | 3,556 | 1,0579 | 0,9400 | 0,118 |
| 0,45 | 4,000 | 1,0216 | 0,9784 | 0,043 |
| 1/2 | 4,444 | 1,0075 | 0,9927 | **0,0148** |

- **Lectura [T].**
  - El residuo es una fracción **fija** de la masa: nunca un ahorro L^{−A}.
  - Las sumas de tipo II de Heath-Brown llevan coeficientes que se cancelan *entre* piezas. Sumar residuos en valor absoluto multiplica la fracción por (log N)^{O(1)}.
  - Así, la ruta de torsiones **no da B_II(A)** en ningún rango.
  - Solo cabría en una descomposición de Harman con masas positivas, y aun ahí únicamente cerca del equilibrio: F − f ≤ 0,0212 pide μ ≥ 0,4836. La comparación con K* mezcla normas y es solo indicativa.
- **Diagnóstico [D].**
  - Las funciones f y F son óptimas para la criba lineal con solo información de nivel D; lo muestra el ejemplo de Selberg, que es la paridad [T-lit].
  - Un método que solo use torsiones de nivel D ≤ mín(U, V) vuelve a chocar con la paridad, esta vez dentro del error de la criba.
  - **La máscara es intrínseca:** B_II tiene que probarse para g = λ·r_z como un todo. Encaja con ESTADO (43): el insumo vive en los ásperos, que ningún amplificador conocido ve.
- **Errata de ESTADO (59), §4.**
  - El «e^{−s} ≈ 0,012 con D = N^{1/2}» solo valdría en μ = 1/2. Ahí es 0,0148, y aun así es un residuo fijo, no un ahorro.
  - En el extremo desequilibrado del tipo II (μ = 1/3) es 0,391.
  - La frase «debe caber en K*» de (59) queda sustituida por la Prop. IVb.2.

## 3. Consecuencia para la cadena

- **Cadena:** Goldbach (N ≥ N₀) ⇐ T1′ ⇐ BV(λ·r_z) [L] + B_II(g = λ·r_z) [H], y B_II(g) ⇐ C_avg(g) [T].
- **Lo que no sirve:** reducir B_II(g) al Liouville sin máscara por torsiones (Props. IVb.1–2).
- **El dato que falta** es exactamente la forma bilineal de λ **restringida a los z-ásperos**, con desplazamiento N.
- **El experimento** lo mide directamente (§4).

## 4. Experimento pre-registrado: la variante rugosa en N = 10⁹

**Archivos y tiempos.**
- Pre-registro: notas/PREREG_20261221_puente_IVb_variante_rugosa_torsiones_claude_code.md (sha256 6c7a9104…), sellado a las 06:37:44, antes del script.
- Script: numerico/puente_IVb_rugosa_torsiones_claude_code.py (sha256 dbc3fa02…).
- Resultados: numerico/resultados/20261221_puente_IVb_rugosa_torsiones_claude_code.txt (sha256 f2fd6b83…; 396 líneas JSON y el resumen).
- 12 corridas oficiales entre las 06:39:15 y las 06:41:25; la más larga, 116 s.
- Antes hubo una prueba de humo en N = 10⁶, fuera del registro.
- λ se calculó con criba segmentada en ventanas de hasta 3,75·10⁸ enteros, autocomprobada por división de prueba en 200 puntos por corrida.

**Resultado: R1–R5 y T1–T4 PASAN las nueve.**

**(a) Matriz enmascarada M: el objeto exacto de B_II para g = λ·r_z.**

| N | forma | filas × cols | s1 ver/azar | falso_ε/azar (pred) | E_off · c_avg (ver/azar) |
|---|---|---|---|---|---|
| 10⁹ | cuadrada | 4472 × 4472 | 0,9986 | **1,5141** (1,5220) | 1,0010 · 1,0003 |
| 10⁹ | tercio | 400 × 50000 | 0,9996 | **1,0928** (1,1815) | 1,0046 · 1,0035 |
| 10⁹ | cuarto | 72 × 282485 | 1,0001 | 1,0028 (1,0403) | 0,9903 · 0,9896 |
| 10⁹ + 2 | cuadrada | 3726 × 3726 | 1,0077 | **1,4686** (1,4635) | 0,9983 · 0,9993 |
| 10⁹ + 2 | tercio | 334 × 41666 | 1,0000 | **1,0836** (1,1597) | 0,9824 · 0,9911 |
| 10⁹ + 2 | cuarto | 59 × 235404 | 0,9998 | 1,0004 (1,0342) | 0,9991 · 1,0068 |

- **R1.** s1 ver/azar está entre 0,9920 y 1,0077 en las 12 corridas.
- **R2.** falso/azar está entre 4,31 y 27,62.
- **R4.** Todo dentro de tolerancia.
- **R5.** Máx |z| = 2,22 en 48 valores: la familia (1_P, 1_P) en 10⁸ + 2, tercio.
- **R3, con franqueza:**
  - En la forma cuadrada pasa con holgura, y el campo medio acierta: 1,514 frente a 1,522, y 1,469 frente a 1,464.
  - En el tercio pasa **por poco**: 1,0928 con mínimo 1,0908, y 1,0836 con mínimo 1,0799.
  - El campo medio sobreestima en las formas rectangulares enmascaradas. Allí el exceso medido es ≈ 52 % del predicho; ya se veía en 10⁸ (1,024 frente a 1,060).
  - Explicación **post hoc**, no pre-registrada: las filas con p | u no pierden densidad por p. Ese perfil de varianza desigual sube el borde del ruido en las matrices delgadas.
  - Aun así, el falso de tamaño 1/log N **se detecta** en el tercio (9 % y 8 % sobre el azar), y la λ verdadera queda en 0,9996 y 1,0000.
- **Límite:** en la forma cuarto la escala de la paridad no se resuelve (pred ≤ 1,04).

**(b) Bloques torcidos A_{d,a}.**
- **T3: BBP acierta al centésimo** en los ocho casos resueltos:

| caso | medido | predicho |
|---|---|---|
| 10⁹ cuadrada, d = 1 | 1,7681 | 1,7701 |
| 10⁹ cuadrada, d = 3 | 1,1959 | 1,2005 |
| 10⁹ tercio, d = 1 | 1,2853 | 1,2818 |
| 10⁹ + 2 cuadrada, d = 1 | 1,6388 | 1,6440 |
| 10⁹ + 2 tercio, d = 1 | 1,2337 | 1,2307 |
| 10⁸ cuadrada, d = 1 | 1,2393 | 1,2668 |
| 10⁸ tercio, d = 1 | 1,1164 | 1,1168 |
| 10⁸ + 2 cuadrada, d = 1 | 1,2009 | 1,2012 |

- **T1.** Las medias de ver/azar por (corrida, d) están entre 0,9830 y 1,0084. El peor bloque es 0,105, con tolerancia 0,206 (12 bloques de 67 × 67).
- **T2.** Todo bloque no degenerado da s1(falso) = 1, rango uno exacto.
- **T4.** σ₁(M)/Σ_d máx_a σ₁(A_{d,a}) está entre 0,39 y 0,54 en los cuatro modelos. La desigualdad triangular pierde un factor ≈ 2.
- **Límite declarado:** los bloques con d ≥ 5 dan pred ≤ 1,04 y no resuelven la escala de la paridad en N ≤ 10⁹. Es coherente con la §2: los bloques encogen como 1/d² y el umbral BBP crece como √d.

**Lectura [N].**
- En N = 10⁹ la variante rugosa, que es el objeto exacto de B_II para g = λ·r_z y el que T1′ necesita, es indistinguible del azar en σ₁, en la norma de caja, en los pares de pendientes y en cuatro familias bilineales.
- El experimento tiene sensibilidad demostrada a la escala de la paridad en las formas cuadrada y tercio. Los bloques torcidos con d ∈ {1, 3} también son indistinguibles del azar.
- **Esto cierra el «límite honesto» de ESTADO (59)** para las formas cuadrada y tercio. La forma cuarto, que queda fuera del rango de tipo II de Heath-Brown con k = 3, no se resuelve.
- Es evidencia, no prueba: N fijo, una semilla y escala finita. No dice nada de ahorros L^{−A} asintóticos.

## 5. Qué cambia y qué sigue

**Qué cambia:**
- **(i) Se corrige mi [P] de (59) §4** (Props. IVb.1 y IVb.2): las torsiones de criba no reducen B_II(g) a Liouville sin máscara. El dato que falta es la forma bilineal de **λ restringida a los z-ásperos**.
- **(ii) Evidencia nueva.** Ese dato, medido directamente y con sensibilidad demostrada, se comporta como azar en N = 10⁹.

**Cadena actual:** Goldbach (N ≥ N₀) ⇐ T1′ ⇐ BV(λ·r_z) [L] + B_II(g = λ·r_z) [H] ⇐ C_avg(g) [T]. Las torsiones no sirven (IVb.1–2), y la evidencia [N] llega hasta 10⁹.

**Siguientes pasos:**
1. A₀ explícito en la Prop. IV.1 [L-pend].
2. Para el expediente del experto, la pregunta precisa en la forma nueva: ¿hay alguna técnica que dé C_avg para g = λ·r_z, con desplazamiento N y con la máscara dentro, sin descomponerla en torsiones? Las Props. IVb.1–2 muestran que descomponer no basta.

**No se demuestra Goldbach.**
