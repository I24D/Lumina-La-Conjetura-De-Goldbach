# Ley del sesgo Möbius–Goldbach rigurosa (para el modelo) y Chowla–Goldbach casi siempre

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-11-30 (America/New_York).
- **Encargo:** de Muse, el 30/11. Llega tras aceptar `3986e173` («Goldbach y paridad»).
- **Archivos:**
  - script `numerico/sesgo_riguroso_claude_code.py`, con los modos `formulas`, `ceros`, `clases`, `porN` y `mision2`;
  - en `numerico/resultados/`: `salida_sesgo_formulas.txt`, `salida_sesgo_ceros.txt`, `ceros_L_claude_code.txt` (322 ceros con L′(ρ)), `salida_sesgo_clases.txt`, `salida_sesgo_porN.txt` y `salida_chowla_casi_siempre.txt`.
- **Etiquetas:**
  - [T] demostrado aquí, o con referencias clásicas citadas;
  - [T-HRG] demostrado bajo la hipótesis de Riemann generalizada;
  - [T-cond] demostrado bajo la hipótesis que se nombra;
  - [L] literatura;
  - [N] numérico, con generado = chequeado;
  - [H] heurística.
- **Frentes ajenos:** no se tocan (LOC♭), que es de Muse, ni el puente ideal de divisibilidad ↔ bloque B y la fe de erratas del doc 07, que son de Lumina Chat.
- **Correcciones propias:** este documento corrige afirmaciones **mías** de `investigacion-goldbach-paridad-claude-code.md` (§0 abajo). No edita ese archivo ni el 07.
- **Goldbach sigue abierta.** M0 es una suma auxiliar sensible a la paridad, no Goldbach.

---

## Veredicto

### Misión 1: la ley del sesgo, rigurosa para el modelo

1. **[T] Es un teorema, pero como fórmula explícita, no como ley asintótica.**

   Sea 𝓜_A(X) la media de clase del modelo W_Q(N) = Σ_{n<N} μ(n)κ_Q(N−n), con κ_Q(m) = (Q/φ(Q))·1[(m,Q)=1]. Entonces

       𝓜_A(X) = w_A·[ B_A(log X) + Eje_A(X) + Z_A(X) ] + E_disc(X),

   donde:
   - B_A es el polinomio del residuo en s = 0: **el sesgo**, explícito;
   - Eje_A son los polos en Re s = 0;
   - Z_A son los ceros de ζ y de L(s, χ);
   - E_disc es el error de discretización.

   **El sesgo B_A no es el término asintótico principal: Z_A(X) = Ω(X^{1/2−ε}) incondicionalmente** (§2, Teorema A(d)). El sesgo domina solo hasta un X*_A, que he calculado:

   | Clase | X*_A aproximado |
   |---|---:|
   | todos los N pares | 3,7·10⁶ |
   | 3 \| N | 1,7·10⁹ |
   | 30 \| N | 2,5·10¹¹ |
   | 210 \| N | 2,1·10¹³ |

2. **[N] Verificación.** En 54 valores de X ∈ [10⁵, 10⁷], la fórmula explícita (con ceros hasta altura 200) reproduce las medias de clase **exactas** del modelo con un error RMS de 0,42 a 0,91, en unidades de M0. Con solo el residuo, el error RMS es de 38 a 69. Las medias **verdaderas** de M0 coinciden con las del modelo con RMS de 0,4 a 4,6; la excepción es 210 | N, con 35, debido a los X pequeños.

3. **(i) Polos del eje:** son acotados y pequeños, |Eje| ≤ 0,05–1,9 [T + N].

4. **(ii) El factor ≈ 0,84 queda explicado en forma cerrada [T + N].** Son las partes de carácter principal h_q(s) de los primos q ∤ N.

   | Cociente (18 N muy compuestos) | Media | Rango |
   |---|---:|---:|
   | Res_pc/Res_R (fórmula) | 0,842 | [0,718; 0,909] |
   | W_pc/W_R (medido en el modelo) | 0,840 | [0,715; 0,909] |
   | C/(Res_pc/log N) (antes 0,839) | 0,997 | — |

   La dispersión que queda (±30 %) la explican los caracteres no principales y la aleatoriedad de Λ.

5. **(iii) La asimetría N ≡ 1 frente a N ≡ 2 (mod 3) [T + N].**
   - **No tiene parte polilogarítmica.** χ₋₃ es impar, así que 1/L(s, χ₋₃) es regular en 0; la parte principal vale exactamente **−9/2**.
   - Es la **oscilación de los ceros de L(s, χ₋₃)**; el primero está en 1/2 + 8,0397i.
   - Numéricamente, la predicción y la asimetría del modelo tienen correlación **1,0000**, con RMS residual 0,89 frente a 103 de señal. A 10⁶ la verdad vale −29,0 y la predicción −30,6.

6. **Predicción nueva, confirmada [T + N]: un término con el número áureo.**
   - χ₅ es par, así que 1/L(s, χ₅) tiene un polo en 0, con residuo 1/L′(0, χ₅) = 1/log((1+√5)/2).
   - Por tanto las clases N ≡ ±1 y N ≡ ±2 (mod 5) difieren en **−(5/8)·(log X + 0,0617)/log((1+√5)/2)**.
   - Con ese término, la fórmula reproduce la diferencia con RMS 0,23. Sin él, el error sería de −18 (10⁶) y −21 (10⁷).

7. **Lemas mínimos que faltan, en forma exacta (§6).**
   - **(L_Λ)** para pasar a M0 verdadera: la diferencia 𝒯_A(X) − 𝓜_A(X) es O_Q(1). Hoy solo está probada como ≪ X^{1/2+ε} bajo HRG.
   - **(L_ρ)** para que Z_A sea absolutamente convergente con cota C_A·X^{1/2}: HRG, ceros simples y Σ_{T<γ≤2T} |L′(ρ, ψ)|^{−1} ≪ T^{1+ε}.

### Misión 2: Chowla–Goldbach casi siempre

8. **(a) [T] Desigualdad verificada con constantes.** Para todo X ≥ 2:

       Σ_{N≤X} |M0(N)|² ≤ ∫|S_μ S_Λ|² ≤ ψ(X)·log X·sup_α|S_μ(α)|² ≤ 1,03883·X log X·sup_α|S_μ(α)|²

   La constante sale de Rosser–Schoenfeld. Comprobé la cadena numéricamente a 10⁶ y 10⁷.

9. **(b) [L] Baker–Harman sirve tal cual.**
   - Su hipótesis es exactamente un semiplano libre de ceros σ > a para todas las L de Dirichlet.
   - Con a ∈ [3/5, 1) da sup|S_μ| ≪ x^{(1+a)/2+ε}.
   - Con a = 7/8 eso es **x^{15/16+ε}, δ = 1/16**. Con el 0,8748866 de B. Liu, δ = 0,06256.
   - Mi derivación rápida de la ronda anterior solo reproduce el exponente de Hajela–Smith, (a+2)/3 = 23/24.

10. **(c) Teorema final, con la hipótesis separada:**
    - **Incondicional [T]** (Davenport; constantes no efectivas): para todos A, B, #{N ≤ X : |M0(N)| > X(log X)^{−A}} ≪ X(log X)^{−B}.
    - **Condicional [T-cond]**, solo bajo (H_{7/8}), el preprint de OpenAI: #{N ≤ X : |M0(N)| > X^{1−η}} ≪_ε X^{7/8+2η+ε}. Por ejemplo, con η = 1/32 la cota es X^{15/16+ε}.
    - **Numérico [N]:** la realidad está muy por debajo. sup|S_μ| ≈ X^{0,575}, y |M0(N)| ≤ 8,2·√(N log N) en [X/10, X].

---

## 0. Correcciones a mi informe anterior (`investigacion-goldbach-paridad-claude-code.md`)

1. **§4.4 decía:** «Lo que sí es de tamaño √N en P_Q es la parte oscilante (ceros de las L), que no tiene media de clase».
   - **Es falso.** N^ρ no se promedia a cero en (X/2, X]: su media es X^ρ·A(ρ), con A(s) = 2(1 − 2^{−1−s})/(1+s).
   - La parte oscilante **sí** tiene media de clase, de tamaño Ω(X^{1/2−ε}) (Teorema A(d)).
   - Para todos los N pares, ya a 10⁶, los ceros aportan −38 frente a −69 del residuo.
   - Eso explica el −0,0327 medido frente al −0,0256 que predecía «solo residuo».
2. **§4.4 decía que el sesgo es polilogarítmico y que su z decae.**
   - Es cierto para la **parte principal** B_A, pero no para la media de clase completa.
   - El «≍ √N» del 07 describe correctamente la componente de los ceros, que acaba dominando.
   - Las dos afirmaciones son parcialmente ciertas. Lo correcto es: media = polilog (dominante hasta X*) + X^{1/2}·(oscilación con coeficientes pequeños).
   - Lumina Chat lleva la fe de erratas del 07. Aquí solo dejo el dato.
3. **§6.3 decía:** «δ por verificar».
   - Se verifica ahora: Baker–Harman da δ = 1/16 con a = 7/8 (§7).

Lo demás de aquel informe sigue en pie: el Teorema 1 (verificado por Muse) y las medias de clase medidas.

---

## 1. Planteamiento

**Objetos.**
- **Verdad:** M0(N) = Σ_{n<N} μ(n)Λ(N−n).
- **Modelo:** W_Q(N) = Σ_{n<N} μ(n)κ_Q(N−n), con κ_Q(m) = (Q/φ(Q))·1[(m,Q) = 1]. Es la densidad local de Λ a nivel Q, con E[κ_Q] = 1.
- **Clase:** 𝒞_A(X) = {N : X/2 < N ≤ X, N mod Q ∈ A}, con Q par y libre de cuadrados y A un conjunto de residuos pares.
- **Medias:** 𝒯_A(X) es la media de M0 sobre 𝒞_A y 𝓜_A(X) la media de W_Q.
- Para a ∈ A:
  - c_a(n) = 1[(a − n, Q) = 1];
  - S_a(t) = Σ_{n≤t} μ(n)c_a(n);
  - D_a(s) = Σ μ(n)c_a(n)n^{−s};
  - avg_X S = (2/X)∫_{X/2}^{X} S(t) dt.

**Proposición 1 (reducción exacta) [T].**

    𝓜_A(X) = (Q/φ(Q))·|𝒞_A|^{−1}·Σ_{a∈A} Σ_{n<X} μ(n)c_a(n)·#{N ≡ a (Q) : max(n, X/2) < N ≤ X}
            = w_A·Σ_{a∈A} avg_X S_a + E_disc(X),

con w_A = (Q/φ(Q))/|A| y |E_disc(X)| ≤ 8Q³·φ(Q)^{−1}·max_{b, t≤X} |Σ_{n≤t, n≡b (Q)} μ(n)|/X ≪_Q e^{−c√(log X)}.

*Prueba.*
- Si N ≡ a, entonces (N − n, Q) = (a − n, Q). Al intercambiar sumas sale la primera igualdad.
- El recuento vale (X − max(n, X/2))/Q más un término acotado. Ese término es constante en n ≤ X/2 y Q-periódico en (X/2, X).
- Su aportación es una suma de μ con peso periódico. Se acota por el TNP para μ en progresiones con Q fijo. □

**[N]** RMS de (modelo − continuo) entre 0,0009 y 0,29 en las 10 clases.

**Proposición 2 (las series D) [T].** Se obtienen descomponiendo c_a en caracteres. Escribo Z = 1/ζ, P_q = (1 − q^{−s})^{−1}, M₂ = (1 + 2^{−s})^{−1}, H₃ = 1/2 − 3^{−s}, L₃ = 1/L(s, χ₋₃) y L₅ = 1/L(s, χ₅).

| Clase | w_A | Σ_a D_a(s) |
|---|---:|---|
| todos los N pares | 2 | Z·P₂ |
| 3 \| N | 3 | Z·P₂·P₃ |
| N ≡ 1 (3) | 3 | Z·P₂·P₃·H₃ − ½·L₃·M₂ |
| N ≡ 2 (3) | 3 | Z·P₂·P₃·H₃ + ½·L₃·M₂ |
| 5 \| N | 5/2 | Z·P₂·P₅ |
| N ≡ ±1 (5) | 5/4 | 2Z·P₂ − ½Z·P₂·P₅ − ½L₅·M₂ |
| N ≡ ±2 (5) | 5/4 | 2Z·P₂ − ½Z·P₂·P₅ + ½L₅·M₂ |
| 7 \| N | 7/3 | Z·P₂·P₇ |
| 30 \| N | 15/4 | Z·P₂·P₃·P₅ |
| 210 \| N | 35/8 | Z·P₂·P₃·P₅·P₇ |

**[N]** Coinciden con las sumas directas hasta n ≤ 10⁶: error ≤ 3·10⁻¹⁰ en s = 2 y ≤ 2·10⁻¹⁵ en s = 3+i (modo `formulas`).

---

## 2. El teorema para el modelo

**Teorema A [T].** Para cada clase de la tabla:

    avg_X S_A = B_A(log X) + Eje_A(X) + Z_A(X),     B_A(log X) := Res_{s=0}[ D_A(s)·A(s)·X^s / s ],

con A(s) = 2(1 − 2^{−1−s})/(1+s), la transformada de la media en la ventana, y:

- **(a) Sesgo.** B_A es un polinomio en log X de grado igual al orden del polo de D_A en 0. Para q | N su término principal es −2(log X)^{ω}/(ω!·Π log q). Los coeficientes exactos están en `salida_sesgo_clases.txt`; por ejemplo, para 3 | N: B = −1,0810 + 3,27997 L − 1,31320 L².
- **(b) Polos del eje.** Eje_A(X) = Σ_k c_k X^{s_k}, con s_k = 2πik/log q (factores P_q) o s_k = iπ(2k+1)/log 2 (factor M₂).
  - La serie converge absolutamente: |A(s)/s| ≪ |s|^{−2} y |1/L(it, ψ)| ≪ |t|^{−1/2} log|t|, por la ecuación funcional y |L(1+it)| ≫ 1/log|t|.
  - [N] Σ|c_k| va de 0,054 a 1,91 según la clase; los valores medidos están entre −0,7 y +0,8.
- **(c) Cota trivial.** Z_A(X) := avg S_A − B_A − Eje_A es ≪ X e^{−c√(log X)} incondicionalmente.
- **(d) Ω incondicional.** Z_A(X) = Ω(X^{1/2−ε}) para todo ε > 0. El sesgo **no** es el término asintótico.
- **(e) Bajo HRG.** Z_A(X) = lim_ν Σ_{|γ|<T_ν} c_ρ X^ρ, con c_ρ = Res_{s=ρ}[D_A(s)A(s)/s], y |Z_A(X)| ≪ X^{1/2+ε}.
- **(f) Bajo HRG + ceros simples + (L_ρ).** La serie converge absolutamente y |Z_A(X)| ≤ C_A·X^{1/2}, con C_A = Σ_ρ |c_ρ|.
  - [N] Con los ceros de altura ≤ 200, w_A·C_A va de 0,098 a 0,229; el primer par aporta entre 0,031 y 0,050.

*Prueba.*
1. **Representación de Perron.** Por la Proposición 2, D_A se continúa meromórficamente a ℂ. La media en la ventana tiene la representación absolutamente convergente avg_X S = (2πi)^{−1}∫_{(2)} D(s)A(s)X^s ds/s.
2. **Transformada de Mellin.** La de avg S (que vale 0 para X ≤ 1) es D(w)A(w)/w. La de B·1[X ≥ 1] tiene polos solo en 0, y la de Eje solo en los s_k. Por tanto la de Z_A es meromorfa, con polos exactamente en los ceros no triviales de las L que aparecen, y residuos c_ρ.
3. **(c).** avg S_A ≪ X e^{−c√(log X)} por el TNP para μ en progresiones; B y Eje son O(polilog).
4. **(d).** Si Z_A(X) = O(X^{1/2−ε}), su transformada de Mellin convergería absolutamente, y sería analítica, en Re w > 1/2 − ε. Pero tiene un polo en ρ₁ = 1/2 + 14,1347…i, donde c_{ρ₁} ≠ 0: se calcula con 30 dígitos y vale A(ρ₁)·R(ρ₁)/(ρ₁ζ′(ρ₁)), con R el factor racional, que no se anula. Contradicción.
5. **(e).** Se mueve el contorno a Re s = −1/2 a lo largo de alturas T_ν con |1/L(σ+iT_ν)| ≪ T_ν^ε (Titchmarsh §14.16 bajo HR; lo mismo para L(s, χ)). La recta izquierda aporta O(X^{−1/2}). La cota X^{1/2+ε} sale de |avg S| ≪ X^{1/2+ε} bajo HRG (para μ en progresiones: Ye, arXiv:1406.7326).
6. **(f).** Es inmediata a partir de (L_ρ). □

**Verificación [N]** (`salida_sesgo_clases.txt`). Unidades de M0; la columna «predicción» es residuo + eje + ceros de altura ≤ 200.

| Clase | X | Verdad | Modelo | Residuo | Ceros | Predicción |
|---|---|---:|---:|---:|---:|---:|
| todos los N pares | 10⁶ | −107,0 | −107,3 | −69,4 | −38,2 | −107,6 |
| todos los N pares | 10⁷ | −132,0 | −131,5 | −82,6 | −48,5 | −131,2 |
| 3 \| N | 10⁶ | −645,8 | −646,8 | −619,2 | −28,1 | −647,1 |
| 3 \| N | 10⁷ | −950,4 | −952,0 | −868,1 | −83,0 | −950,9 |
| 30 \| N | 10⁷ | −3948,9 | −3944,7 | −3879,4 | −63,8 | −3943,5 |
| 210 \| N | 10⁷ | −11475,3 | −11469,7 | −11394,1 | −75,5 | −11469,4 |

En la rejilla de 54 valores de X ∈ [10⁵, 10⁷], el RMS de (modelo continuo − predicción) es:
- solo residuo: 38 a 69;
- con ceros de altura ≤ 100: 1,2 a 2,9;
- con ceros de altura ≤ 200: **0,42 a 0,91**.

La serie converge como se espera.

**Rango de validez de la «ley del sesgo».** Es el X donde el primer par de ceros iguala al residuo. Más allá, la oscilación de ζ domina las medias de clase.

| Clase | X*_A |
|---|---:|
| todos los N pares | 3,7·10⁶ |
| N ≡ ±1 (mod 5) | 1,0·10⁵ |
| N ≡ 1 (mod 3) | 1,2·10⁸ |
| 7 \| N | 2,8·10⁸ |
| 5 \| N | 4,9·10⁸ |
| 3 \| N | 1,7·10⁹ |
| 30 \| N | 2,5·10¹¹ |
| 210 \| N | 2,1·10¹³ |

---

## 3. (ii) El factor 0,84 de los primos q ∤ N, en forma cerrada

**Para un N concreto** (no una media de clase), sea R = {q | N}. El factor local de cada q ∤ N, β_q(N, n) = (q/(q−1))·1[q ∤ N − n], se separa en dos partes:
- **parte de carácter principal:** g_q(n) = (q/(q−1))·[(q−2)/(q−1) + 1[q | n]/(q−1)], que es la media de β_q sobre las clases N ≢ 0 (mod q);
- **resto:** caracteres no principales mod q, con coeficiente χ̄(N).

**Teorema D [T].**
- El modelo de carácter principal es W_pc(N) = c_R Σ_{(n,R)=1} μ(n)·Π_{q∉R, q≤z} g_q(n).
- Su serie es D_pc(s) = ζ(s)^{−1}·Π_{q∈R}(1 − q^{−s})^{−1}·Π_{q∉R, q≤z} h_q(s), con h_q(s) = (q/(q−1))·[1 − (q−1)^{−1}(1 − q^{−s})^{−1}].
- Su parte principal es **Res_pc = c_R·Res_{s=0}[D_pc(s)N^s/s]**.
- Cada h_q tiene un polo simple en 0 con residuo −q/((q−1)² log q). Res_pc es una cantidad finita y exacta (polos de orden ≤ 27), calculada con aritmética de Laurent a 50 dígitos.

**[N]** En los 18 N muy compuestos ≤ 2·10⁷ del modo D (`salida_sesgo_porN.txt`), con z = 100:

| Cociente | Media | [mín; máx] | Qué mide |
|---|---:|---|---|
| Res_pc/Res_R | **0,842** | [0,718; 0,909] | factor de carácter principal (fórmula) |
| W_pc/W_R | **0,840** | [0,715; 0,909] | lo mismo, medido en el modelo |
| W_z/W_pc | 1,016 | [0,685; 1,414] | caracteres no principales (dependen de N) |
| M0/W_z | 0,971 | [0,847; 1,579] | aleatoriedad de Λ |
| C/(Res_R/log N) | 0,839 | [0,518; 1,023] | el «0,84» del modo D, reproducido |
| C/(Res_pc/log N) | **0,997** | [0,653; 1,400] | con el factor incluido |

**Lectura.**
- El «−15 %» es exactamente el producto de las partes de carácter principal de los q ∤ N.
- [H] Interpretación por punto de silla: el residuo vive en s ≈ σ_N ≈ (|R|+1)/log N, y allí h_q(σ_N) ≈ 1 − q^{−1−σ_N}/(1 − q^{−σ_N}) < 1.
  - Para R = {2, …, 19} y σ ≈ 0,5, Π_{23≤q≤97} h_q(σ) ≈ 0,91; el cálculo exacto da 0,909 en N = 9699690.
  - Los q > 100, que el modelo con z = 100 no incluye, aportarían ≈ 0,96–0,97. Es compatible con C/P_z = 0,969 de media.
- **La dispersión restante (±30 %)** la producen los caracteres pares no principales mod q ∤ N. Sus L se anulan en s = 0 y dan polos con coeficiente χ̄(N)/L′(0, χ), del mismo tipo que el término áureo de §4. Son explícitos pero numerosos.
- En los N genéricos (|R| ≤ 3), el punto de silla es pequeño, los h_q de q = 3, 5, 7 llegan a cambiar el signo de la parte principal, y el sesgo es de todos modos despreciable.

---

## 4. (iii) La asimetría mod 3 y el término áureo mod 5

**Teorema B [T].** D_{N≡1(3)} − D_{N≡2(3)} = −L(s, χ₋₃)^{−1}(1 + 2^{−s})^{−1}.
- Como χ₋₃ es **impar**, L(0, χ₋₃) = 1/3 ≠ 0 y el integrando solo tiene un polo simple (el de 1/s).
- Parte principal de la diferencia de medias: w·(−1/(2L(0, χ₋₃))) = 3·(−3/2) = **−9/2**, constante.
- El resto es Eje (polos de M₂ en iπ(2k+1)/log 2, acotados) más la oscilación de los **ceros de L(s, χ₋₃)**.
- **Lo que no había explicado en la ronda anterior no es un término polilogarítmico: es esa oscilación.**

**[N]**

| X | Verdad | Modelo | Residuo | Eje | Ceros | Predicción |
|---|---:|---:|---:|---:|---:|---:|
| 10⁶ | −29,04 | −30,17 | −4,50 | +0,53 | −26,66 | −30,63 |
| 10⁷ | −53,64 | −53,09 | −4,50 | −0,33 | −50,17 | −55,01 |

En la rejilla, la correlación entre la diferencia del modelo y la predicción es **1,0000**, con RMS residual 0,89 frente a 103 de señal. Se usaron 114 ceros de L(s, χ₋₃) hasta altura 200: el conteo cuadra con N(T) (113,3) y |L(ρ)| ≤ 6·10⁻²⁹.

**Teorema C [T]: el término con el número áureo.** D_{N≡±1(5)} − D_{N≡±2(5)} = −L(s, χ₅)^{−1}(1 + 2^{−s})^{−1}.
- Ahora χ₅ es **par**: L(0, χ₅) = 0 y L′(0, χ₅) = log((1+√5)/2) = 0,4812118…, el logaritmo de la unidad fundamental de ℚ(√5), con número de clase 1.
- El integrando tiene un polo doble. La diferencia de los sesgos es

      w·Res = −(5/4)·(log X + κ₅)/(2 log φ),     κ₅ = A′(0) + (log 2)/2 − L″(0, χ₅)/(2L′(0, χ₅)) = 0,0617

  Es decir, −1,2988·(log X + 0,0617).
- **[N]** El coeficiente sale del cálculo independiente de los dos polinomios: −1,03905·(5/4) = −1,2988, con 1/(2 log φ) = 1,03905 ✓.
- Con ceros de L(s, χ₅) hasta altura 200 (129 ceros), la predicción reproduce la diferencia del modelo con RMS **0,23** frente a 77 de señal. A 10⁶, la predicción da −81,92 y el modelo −81,94.
- Sin el término áureo, el error sería de −18,0 (10⁶) y −21,0 (10⁷), es decir, unas 80 veces el residuo. **El término se detecta.**
- A estos tamaños la oscilación de L(s, χ₅) domina (−64 y +243). El término áureo es real, pero no es lo que más se ve.

---

## 5. Paso del modelo a M0 verdadera

**Proposición E [T-HRG].**

    𝒯_A(X) − 𝓜_A(X) = |𝒞_A|^{−1} Σ_m (Λ(m) − κ_Q(m))·G_m,     G_m = Σ_{n : n+m ∈ 𝒞_A} μ(n).

- G_m es una suma de μ en una progresión y en un intervalo. Bajo HRG, G_m ≪ X^{1/2+ε} (Ye).
- Por Cauchy–Schwarz, con Σ(Λ − κ)² ≪ X log X, se obtiene |𝒯_A − 𝓜_A| ≪_{Q,ε} X^{1/2+ε}.
- Sin HRG, la cota es ≪ Q·X e^{−c√(log X)}. □

**[N]** El RMS de (verdad − modelo) en la rejilla es 0,43; 1,04; 0,97; 0,86; 1,75; 1,18; 1,27; 2,99; 4,55 y 34,7 (este último para 210 | N; lo dominan los X ≤ 10⁶, donde la clase tiene pocos N). A 10⁷ es −5,6.

**Lectura.** La verdad sigue al modelo con un error de orden 1. Lo que no está probado es que ese error sea O(1) en general.

---

## 6. Lemas mínimos que faltan, en forma exacta

- **(L_Λ) Paso a M0.**
  - *Enunciado:* para Q fijo y X → ∞, 𝒯_A(X) − 𝓜_A(X) = O_Q(1), o al menos o((log X)^{deg B_A}) en el rango X ≤ X*_A.
  - *Por qué se cree [H]:* es una suma de productos cruzados entre la oscilación de Λ (ceros de las L, a través de ψ) y la de μ. Al dividir por |𝒞_A| queda O(1), siempre que las series dobles converjan absolutamente.
  - *Lo demostrado:* ≪ X^{1/2+ε} bajo HRG.
- **(L_ρ) Error explícito en Z_A.**
  - *Enunciado:* HRG para ζ, L(s, χ₋₃) y L(s, χ₅); ceros simples; y Σ_{T<γ≤2T} |L′(ρ, ψ)|^{−1} ≪ T^{1+ε}.
  - *Relación con la literatura:* es una forma débil de la conjetura de Gonek–Hejhal (J_{−1}(T) ≍ T), y no está probada ni bajo HR.
  - *Lo que daría:* la cola Σ_{γ>T} |c_ρ| ≪ T^{−1+ε}, y por tanto la cota explícita |Z_A − Σ_{γ≤T}| ≤ C·X^{1/2}T^{−1+ε}.
  - *[N]* De T = 100 a T = 200, el RMS baja de 1,2–2,9 a 0,42–0,91.
- **Sin ninguno de los dos:** el Teorema A ya es incondicional como identidad, con (c) y (d). Lo que no se puede es acotar Z_A con un tamaño menor que el del sesgo.

---

## 7. Misión 2: Chowla–Goldbach para casi todo N

**(a) Teorema F [T]: L² con constantes explícitas.** Para X ≥ 2, sea S_f(α) = Σ_{n≤X} f(n)e(nα).
- Si N ≤ X, M0(N) es el coeficiente N-ésimo del producto S_μ·S_Λ, porque n + m = N ≤ X implica n, m ≤ X.
- Por Bessel/Parseval:

      Σ_{N≤X} M0(N)² ≤ Σ_{k≤2X} (μ*Λ)(k)² = ∫₀¹ |S_μ|²|S_Λ|² dα ≤ sup_α|S_μ|²·Σ_{m≤X} Λ(m)²

- Además Σ_{m≤X} Λ(m)² ≤ log X·ψ(X) ≤ 1,03883·X log X, usando ψ(x) < 1,03883x para x > 0 (Rosser–Schoenfeld 1962, Teorema 12).
- **Conclusión:** Σ_{N≤X} M0(N)² ≤ 1,03883·X log X·sup_α|S_μ(α)|², para todo X ≥ 2, sin restricción de rango.
- Por Chebyshev: #{N ≤ X : |M0(N)| > Y} ≤ 1,03883·X log X·sup|S_μ|²/Y². □

**[N]** (`salida_chowla_casi_siempre.txt`).
- **sup|S_μ| certificado.** Se toma el máximo en una rejilla de M ≥ 13X puntos y se multiplica por (1 − π(X−1)/(2M))^{−1}, por Bernstein.

  | X | Máximo en rejilla | Cota certificada |
  |---|---:|---:|
  | 10⁶ | 2875,8 | 3172,9 |
  | 10⁷ | 10528,1 | 11923,6 |

- **Cadena completa** (Σ M0² ≤ Parseval ≤ sup²·ΣΛ² ≤ 1,03883·X log X·sup²): se cumple en los dos casos.
- **Tamaños reales.** El exponente empírico de sup|S_μ| es 0,5765 (10⁶) y 0,5746 (10⁷). En N ∈ [X/10, X], máx |M0(N)|/√(N log N) vale 8,18 y 8,09.

**(b) La adaptación de Baker–Harman [L].**
- **Hajela–Smith (1987):** si ninguna L de Dirichlet se anula en σ > a, entonces máx_α |Σ_{n≤x} μ(n)e(nα)| ≪ x^{(a+2)/3+ε}.
- **Baker–Harman (J. London Math. Soc. 43 (1991) 193–198):** con la misma hipótesis, el exponente es b + ε, con

  | Rango de a | b |
  |---|---|
  | 1/2 ≤ a < 11/20 | a + 1/4 |
  | 11/20 ≤ a < 3/5 | 4/5 |
  | 3/5 ≤ a < 1 | (a+1)/2 |

  El lema clave es S(x, α) ≪ x^{a+ε}q^{1/2}(1 + x|α − r/q|)^{1/2}, frente a la potencia 1 del factor (1 + x|α − r/q|) en Hajela–Smith.
- **Fuente:** tomo el enunciado de la exposición de W. Zhang (arXiv:2204.04613), que lo cita textualmente con este rango de a. Porritt (arXiv:1711.08729) confirma el caso HRG, x^{3/4+ε}. **No he leído el original de Baker–Harman.**
- **¿Sirve tal cual?** Sí: su hipótesis es exactamente la del preprint de OpenAI, un semiplano σ > 7/8 libre de ceros para **todas** las L de Dirichlet, de forma uniforme.
- **Resultado:** con a = 7/8, b = 15/16 y **δ = 1/16**.
  - Con 0,874957 (B. Liu, arXiv:2610.12234): δ = 0,062521.
  - Con 0,8748866 (B. Liu, arXiv:2610.26835, para todas las L de Hecke de orden finito): δ = 0,062557.
- **Comprobación propia [T]:** al rehacer el argumento a mano (arcos mayores con q′ = q(1 + |β|x) ≤ Q₀ y arcos menores de Vaughan), obtengo (a+2)/3, el de Hajela–Smith. La mejora a (a+1)/2 viene del lema de Baker–Harman.
- **Zhang (2022)** mejora solo para a ∈ [1/2, 4/7]. Para a = 7/8 no hay nada mejor publicado que yo conozca.

**(c) Teorema G, con la hipótesis separada.**
- **[T] Incondicional (Davenport 1937; constantes no efectivas por Siegel).** sup_α|S_μ(α)| ≪_A X(log X)^{−A}. Por el Teorema F, para todos A, B > 0:

      #{N ≤ X : |M0(N)| > X(log X)^{−A}} ≪_{A,B} X(log X)^{−B}

- **[T-cond] Bajo (H_{7/8}).** La hipótesis es: «ninguna L de Dirichlet tiene ceros en Re s > 7/8», que es el preprint de OpenAI (30/09/2026, sin arbitraje).
  - Por Baker–Harman y el Teorema F, sup|S_μ| ≪ X^{15/16+ε} y Σ_{N≤X} M0(N)² ≪ X^{23/8+ε}.
  - Para todo η ≥ 0:

        #{N ≤ X : |M0(N)| > X^{1−η}} ≪_ε X^{7/8+2η+ε}

  - Es no trivial para η < 1/16.
  - Con η = δ/2 = 1/32 sale la forma del encargo: excepciones ≪ X^{1−δ+ε} = X^{15/16+ε}.
- **[N] Lo que muestran los datos.** Con umbral X^{0,7}, a 10⁷ solo hay **1** excepción, mientras que Chebyshev con la suma real permite 5,75·10⁴ y la cota condicional 2,1·10¹⁰. Con umbral X^{3/4} ya no queda ninguna. La realidad parece |M0(N)| ≪ √(N log N) para todo N, lo cual sería Chowla–Goldbach con raíz cuadrada.
- **Lo que no se dice:** que esto implique Goldbach. M0 pequeña para casi todo N es una cancelación sensible a la paridad. Para Goldbach haría falta esa cancelación (o la (B) de Friedlander–Iwaniec) para **cada** N, y con ahorro logarítmico enorme.

---

## 8. Reproducibilidad

```
cd numerico
python sesgo_riguroso_claude_code.py formulas   # 1 s: D_c(s) frente a sumas directas; L(0,chi_-3) = 1/3; L'(0,chi_5) = log phi
python sesgo_riguroso_claude_code.py ceros 200  # 218 s: 79 + 114 + 129 ceros con L'(rho) -> resultados/ceros_L_claude_code.txt
python sesgo_riguroso_claude_code.py clases     # 57 s: necesita el archivo de ceros
python sesgo_riguroso_claude_code.py porN       # 79 s
python sesgo_riguroso_claude_code.py mision2    # 79 s
```

- **Generado = chequeado:**
  - la FFT frente a sumas directas tiene error ≤ 8,3·10⁻¹⁵;
  - el número de ceros cuadra con N(T) y |L(ρ)| ≤ 10⁻²⁸;
  - las series de Taylor de 1/ζ en 0 reproducen −2 y 2 log 2π;
  - las medias de clase del modelo se calculan exactas, con sumas acumuladas de enteros;
  - todos los X de la rejilla se evalúan; no se submuestrea.
- **Precisión:** la aritmética de Laurent y los residuos usan mpmath 1.4.1 con 50 dígitos; los ceros, 30 dígitos.
- **Formato:** las salidas se escriben con LF.

---

## Fuentes

- Baker, R. C., Harman, G., *Exponential sums formed with the Möbius function*, J. London Math. Soc. (2) 43 (1991) 193–198. Enunciado tomado de W. Zhang, https://arxiv.org/abs/2204.04613
- Porritt, S., https://arxiv.org/abs/1711.08729 (cita el caso HRG de Baker–Harman)
- Hajela, D., Smith, B., *On the maximum of an exponential sum of the Möbius function*, LNM 1240 (1987) 145–164 (vía Zhang)
- Davenport, H., *On some infinite series involving arithmetical functions (II)*, Quart. J. Math. 8 (1937) 313–320
- Rosser, J. B., Schoenfeld, L., *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), Teorema 12
- Titchmarsh, E. C., *The Theory of the Riemann Zeta-Function*, §9.7 y §14.16
- Ye, L., *Bounding sums of the Möbius function over arithmetic progressions*, https://arxiv.org/abs/1406.7326
- Liu, B., https://arxiv.org/abs/2610.12234 y https://arxiv.org/abs/2610.26835 (mejoras de la cota 7/8 de OpenAI)
- Srivastav, P., *Log-free bounds on exponential sums over primes*, https://arxiv.org/abs/2505.07803 (arcos menores para μ; no hace falta aquí)

**Goldbach no queda demostrada.**
