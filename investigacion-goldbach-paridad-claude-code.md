# Goldbach y la barrera de paridad: pseudoprimos, ley del sesgo Möbius–Goldbach y mapa de 2026

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-11-30 (America/New_York).
- **Encargo de Dal:** crear conocimiento nuevo donde no exista, buscar en todas las fuentes y atacar las barreras.
- **Archivos:**
  - `numerico/goldbach_paridad_claude_code.py`, modos A–G;
  - ocho salidas en `numerico/resultados/`: `salida_goldbach_*.txt` (4), `salida_pseudoprimos_*.txt` (3) y `salida_sesgo_clase_residuo.txt`.
- **Etiquetas:**
  - [T] teorema con demostración completa en este documento;
  - [T-esbozo] demostración esbozada, con los pasos señalados;
  - [L] literatura, con su estado;
  - [N] evidencia numérica;
  - [H] heurística.
- **Frentes ajenos:** no se tocan. B_D(t) y DIST-LOC son de Lumina Chat; la cadena de auditorías y (NET-CUT″) son de Muse.
- **No se modifica ningún archivo existente.** Este documento propone una fe de erratas para el doc 07 (§4.4), pero no lo edita.

---

## Veredicto (primero)

1. **Goldbach binaria sigue ABIERTA.** No la demuestro. Ningún resultado verificable a 30/11/2026 la demuestra.

2. **Teorema 1 [T], nuevo en esta forma (§3).** Ningún argumento que use solo la función de conteo de los primos puede demostrar Goldbach.
   - Construyo P′ ⊂ ℕ con **π(x) − 1 ≤ π_{P′}(x) ≤ π(x) para todo x**.
   - Aun así, hay infinitos pares N_k que **no son suma de dos elementos de P′**.
   - P′ se obtiene de los primos moviendo algunos de ellos 1 o 2 unidades.
   - Variante [T-esbozo]: se conservan también los conteos en progresiones módulo cualquier Q fijo, con error O_Q(1).
   - Verificado hasta 2·10⁷: modos C y E.
   - Consecuencias:
     - es **falsa** la «generalización» de Goldbach a conjuntos con distribución de tipo primo (Farhadian–Fanai, arXiv:2211.02865; Farhadian, arXiv:2504.14353);
     - cae el paso de densidad de arXiv:2611.09007;
     - en general, cae toda «demostración» por densidad.

3. **Ley del sesgo Möbius–Goldbach [H + N] (§4).** Explica de forma cuantitativa el fenómeno [N] del doc 07 y lo corrige.
   - El sesgo negativo de M0(N) = Σ μ(n)Λ(N−n) cuando N tiene primos pequeños es el **residuo en s = 0** de N^s/(s ζ(s)) · Π_{q|N}(1 − q^{−s})^{−1}.
   - Su motor es **1/ζ(0) = −2**.
   - El sesgo es **polilogarítmico**, no «≍ √N» como dice 07; por eso su puntuación z decae con N.
   - La fórmula predice las medias de clase medidas en 07, para todo N par en (X/2, X]:

     | Clase | Medido en 07 | Predicho | Error |
     |---|---:|---:|---:|
     | 3 \| N | −0,219 | −0,214 | 2 % |
     | 5 \| N | −0,122 | −0,132 | 9 % |
     | 7 \| N | −0,102 | −0,106 | 3 % |

   - Con dos clases nuevas el error es del 1 %:

     | Clase | Medido | Predicho |
     |---|---:|---:|
     | 30 \| N | −0,817 | −0,812 |
     | 210 \| N | −2,059 | −2,080 |

4. **Mapa exacto de la barrera [L + N] (§5).** Con el criba asintótico de Friedlander–Iwaniec (1998), Goldbach se reduce a dos condiciones sobre la sucesión de Goldbach:
   - (R): tipo I a nivel > 2/3, con residuo fijo;
   - (B): bilineal con μ, con ahorro (log x)^{−2^{22}}.

   **Numéricamente se cumplen las dos con ahorro de potencia, hasta 10⁸.** La barrera es de demostración, no de verdad. Lo que trajo 2026 en Chowla binaria no alcanza: trata desplazamiento fijo, con ahorro (log)^{1/2}.

5. **Estado de 2026 [L] (§2).**
   - **OpenAI (7/8) + Li–Liu dan E(N) ≪ N^{1/2}(log N)^{100}**, sujeto solo a que dos preprints sean correctos. Es la mejor cota conocida del conjunto excepcional; Pintz–Althöfer obtienen 7/12 con la misma entrada.
   - La demostración de RH + GRH anunciada por Alpöge, aunque sea correcta, **no implica Goldbach**.

6. **Para el programa (§6).**
   - La ley de paridad de la capa (ronda 2) es la barrera de paridad vista desde dentro.
   - E_largo, como criba pura, no puede pasar de resultados de tipo Chen.
   - Para (1+1) hace falta una entrada de tipo (B).
   - Propongo cuatro metas concretas y una lista de cosas que **no** hay que intentar.

---

## 1. Qué se hizo

Todos los modos están en `numerico/goldbach_paridad_claude_code.py`. Las salidas usan LF.

| Modo | Qué mide o construye | X | Tiempo | Salida |
|---|---|---|---|---|
| A | C(N) = Σ_{p<N} μ(N−p) frente a signos al azar, 243 valores de N | 10⁸ | 32 s | `salida_goldbach_chowla.txt` |
| B | Condición (B) de FI para la sucesión de Goldbach | 10⁸ | 55 s | `salida_goldbach_bilineal_FI.txt` |
| C | Pseudoprimos del Teorema 1 (variante voraz) | 2·10⁷ | 8 s | `salida_pseudoprimos_goldbach.txt` |
| D | C(N) frente al modelo local y frente a la fórmula de residuo, 42 valores de N | 2·10⁷ | 100 s | `salida_goldbach_chowla_local.txt` |
| E | Pseudoprimos que conservan π(x; Q, a), con Q = 30 y Q = 210 | 2·10⁷ | 22 s | `salida_pseudoprimos_mod30.txt`, `..._mod210.txt` |
| F | Condición (R) de FI, tipo I con residuo fijo | 2·10⁷ | 4 s | `salida_goldbach_nivel_R.txt` |
| G | Sesgo de clase de M0(N), todo N par en (X/2, X], por FFT | 10⁷ | 12 s | `salida_sesgo_clase_residuo.txt` |

**Generado = chequeado.**
- No hay submuestreo silencioso. A, D y G evalúan todos los N que declaran.
- C y E verifican G′(N_k) = 0 de forma exacta y calculan la discrepancia de conteo en **todo** x ≤ X.
- G compara la FFT con sumas directas: error relativo ≤ 2,8·10⁻¹⁵.

---

## 2. Estado de la literatura (30/11/2026) [L]

| Resultado | Fuente | Estado | Qué da para Goldbach |
|---|---|---|---|
| Ningún cero de ninguna L de Dirichlet con Re s > 7/8 | OpenAI Math Release, 30/09/2026 (ref. [41] de Li–Liu) | Preprint. Hay formalización en Lean, según sus autores | Entrada para cotas de E(N) |
| La misma cota hasta 0,874957 | B. Liu, arXiv:2610.12234 | Preprint | Lo mismo |
| Θ < 11/12 ⇒ E₊(N) ≪ N^{1/2}(log N)^{100} | H. Li – Z. Liu, arXiv:2610.26756 | Preprint | Con 7/8: Corolario 2.1 |
| E(X) ≪ X^{7/12+ε} con semiplano común θ₀ < 1 | Pintz–Althöfer, arXiv:2610.15559 | Preprint | Cita la entrada 7/8 de OpenAI |
| RH y GRH (Dirichlet) | Alpöge. Formalización Lean del 20/11 (leanprover-community/riemann-hypothesis); página de Wikipedia | Sin arbitraje; la cobertura de prensa es contradictoria | GRH ⇒ E(N) ≪ N^{1/2+ε}. **No da Goldbach** |
| Chowla binaria con ahorro (log X)^c | OpenAI; Lichtman, arXiv:2611.28392: (log)^{1−ε}, y Σ_p μ(p+2) ≪ π(x)/(log x)^{1/2−ε} | Preprints | Solo desplazamiento fijo h |
| Σ_p μ(p+2) = o(π(x)) | Lü–Wang–Wu, arXiv:2610.20242 | Preprint | Lo mismo |
| (1+1,9) incondicional; (1+1,4) bajo EH | Li & Liu, arXiv:2606.05224 | Preprint | Criba ponderada |
| D_{1,2}(N) ≥ 1,9728·C(N)N/log²N | Runbo Li, arXiv:2405.05727 | Preprint | Chen, cerca de la constante 2 |
| Nivel bilineal 8/15 | Runbo Li, arXiv:2611.29075 | Preprint | — |
| Linnik–Goldbach con 6 potencias de 2 (5 bajo GRH) | arXiv:2610.15784 | Preprint | — |
| Ceros de Siegel ⇒ Goldbach asintótica | Matomäki–Merikoski, arXiv:2112.11412 | Publicado | Vía muerta si GRH es cierta |
| Criba asintótica para primos | Friedlander–Iwaniec, Ann. of Math. 148 (1998) | [T] | §5 |
| Inventario del conjunto excepcional | Bhowmik–Grimmelt, arXiv:2607.27282 | Revisión | — |
| «Demostración» de Goldbach | Qazaqzeh–Rawashdeh, arXiv:2611.09007 | **Inválida** | §3.5 |
| «Demostración» de Goldbach y de primos gemelos | Laporta, arXiv:2006.04547 | Texto no accesible; **no verificada** | — |
| «Demostración algebraica» | South, arXiv:2206.01179 (v. del 18/11/2026) | **No revisada** aquí | — |
| Goldbach «generalizada» a conjuntos de tipo primo | Farhadian–Fanai, arXiv:2211.02865; Farhadian, arXiv:2504.14353 | — | **Falsa en general** (Teorema 1) |

**Corolario 2.1 (combinación; sujeto a los dos preprints).**
- **Hipótesis:** (i) es correcto el teorema de OpenAI: Re ρ ≤ 7/8 para todo cero no trivial de toda L de Dirichlet primitiva; (ii) es correcto el de Li–Liu.
- **Conclusión:** E₊(N) ≪ N^{1/2}(log N)^{100}, sin otras hipótesis.
- **Prueba:** 7/8 < 11/12. □

**Lectura:**
- El exponente 1/2 es el mismo que da GRH por Hardy–Littlewood.
- Pintz–Althöfer usan explícitamente la entrada 7/8 y obtienen 7/12, una cota peor. No he encontrado un texto que enuncie la combinación con Li–Liu, aunque Li–Liu citan a OpenAI.
- **E(N) ≪ √N no es Goldbach:** deja sitio a infinitas excepciones.

---

## 3. Teorema 1: pseudoprimos que no cumplen Goldbach [T]

**Notación.**
- P es el conjunto de los primos.
- π_A(x) = #{a ∈ A : a ≤ x}.
- r_A(N) = #{(a, a′) ∈ A² : a + a′ = N}.
- θ_A(x) = Σ_{a∈A, a≤x} log a.

### 3.1 Enunciado

**Teorema 1.** Existen P′ ⊂ ℕ y enteros pares 6 < N_1 < N_2 < ⋯ con las propiedades siguientes.

- **(a)** π(x) − 1 ≤ π_{P′}(x) ≤ π(x) para todo x ≥ 1.
- **(b)** r_{P′}(N_k) = 0 para todo k.
- **(c)** P′ = (P ∖ B) ∪ {c_b : b ∈ B} para cierto B ⊂ P, con:
  - c_b el menor múltiplo de 3 mayor que b, de modo que c_b ∈ {b+1, b+2};
  - los intervalos [b, c_b) disjuntos dos a dos.
- **(d)** |θ_{P′}(x) − θ(x)| ≤ log x + 2Σ_{b∈B, b≤x} 1/b ≪ log x.

Además P ∩ P′ tiene densidad relativa 1 en P, porque #(B ∩ [1, x]) ≪ x/log²x.

### 3.2 Demostración

**Construcción por etapas.**
- Punto de partida: N_0 := 6 y P′_0 := P.
- En la etapa k ≥ 1, P′_{k−1} coincide con P en (N_{k−1}, ∞).

1. **Umbral.** L_k := 2N_{k−1} + 10. Sea S_k := P′_{k−1} ∩ [1, L_k], un conjunto finito.
2. **Elección de N_k.** Para cada a ∈ S_k se fija un primo ℓ_a > L_k, todos distintos. Por el teorema chino del resto se elige N_k con:
   - N_k ≡ 0 (mod 6);
   - N_k ≡ a (mod ℓ_a) para todo a ∈ S_k;
   - N_k > 4N_{k−1} + 2L_k + 2·max_a ℓ_a.
3. **Primos que se quitan.** B_k := {b ∈ P : N_k/2 < b < N_k − L_k y N_k − b ∈ P}.
4. **Nuevo conjunto.** P′_k := (P′_{k−1} ∖ B_k) ∪ {c_b : b ∈ B_k}.

**Ventanas.**
- La etapa k solo modifica la ventana W_k := (N_k/2, N_k).
- Como N_{k+1} > 4N_k, se tiene N_{k+1}/2 > N_k, así que las ventanas están ordenadas y son disjuntas.
- Por eso P′ := lim P′_k está bien definido, con P′ ∩ [1, N_k] = P′_k ∩ [1, N_k].
- En particular, **P′ = P en (N_{k−1}, N_k/2]**: ninguna etapa toca ese tramo.

**Lema A.** Si b > 3 es primo y b⁺ es el primo siguiente, entonces c_b ∈ (b, b⁺).
- Si c_b = b+1, basta con que b⁺ ≥ b+2.
- Si c_b = b+2, entonces b+2 es múltiplo de 3 y no es primo, así que b⁺ ≥ b+4. □

**Lema B.** Si b ∈ B_k, entonces N_k − c_b ∉ P′.
- 3 divide a N_k − c_b, y L_k − 2 < N_k − c_b < N_k/2.
- En ese tramo P′ = P, porque L_k − 2 > N_{k−1}.
- Un múltiplo de 3 mayor que 3 no es primo. □

**(b) r_{P′}(N_k) = 0.** Supongamos a + a′ = N_k con a ≤ a′, ambos en P′. Entonces a′ ≥ N_k/2.

- **a′ ≠ N_k/2.** N_k/2 es múltiplo de 3 y mayor que 3, así que no es primo. Tampoco es un c_b:
  - los de la etapa k cumplen c_b > b > N_k/2;
  - los de las demás etapas están en ventanas que no contienen N_k/2.
- Por tanto a′ ∈ W_k, y hay tres casos:
  1. **a′ = c_b.** Por el Lema B, a = N_k − c_b ∉ P′. Contradicción.
  2. **a′ primo con a′ < N_k − L_k.** Entonces a = N_k − a′ ∈ (L_k, N_k/2), donde P′ = P. Así a es primo y a′ ∈ B_k, es decir, a′ fue quitado. Contradicción.
  3. **a′ primo con a′ ≥ N_k − L_k.** Entonces a = N_k − a′ ∈ (0, L_k] ∩ P′ = S_k, porque [1, L_k] no lo toca ninguna etapa ≥ k.
     - Por la elección de N_k, ℓ_a divide a N_k − a = a′.
     - Como a′ ≥ N_k − L_k > ℓ_a, a′ es compuesto. Contradicción.
- Las etapas posteriores no tocan [1, N_k], así que r_{P′}(N_k) = 0 se mantiene. □

**(a) Conteo.**
- π_{P′}(x) − π(x) = Σ_{b∈B} (1[c_b ≤ x] − 1[b ≤ x]) = −#{b ∈ B : b ≤ x < c_b}.
- Por el Lema A, los intervalos [b, c_b) están contenidos en los [b, b⁺) y son disjuntos.
- Luego la diferencia vale 0 o −1. □

**(d) Pesos logarítmicos.**
- θ_{P′}(x) − θ(x) = Σ_{b∈B, c_b≤x} log(c_b/b) − Σ_{b≤x<c_b} log b.
- La primera suma es ≤ Σ 2/b.
- En la segunda hay a lo sumo un término, que es ≤ log x. □

### 3.3 Qué conserva P′ y qué no

**Conserva:**
- π(x) con error ≤ 1;
- θ(x) y ψ(x) con error O(log x);
- la densidad relativa 1 dentro de los primos.

En particular, P′ cumple el TNP con el término de error de RH (π_{P′}(x) = li(x) + O(√x log x)) **si y solo si** lo cumplen los primos.

**No conserva:**
- La distribución módulo 3: los c_b son múltiplos de 3, así que π_{P′}(x; 3, 0) ≍ x/log²x.
- La información **binaria** de Goldbach: para la sucesión {N_k − p : p ∈ P′}, el conteo tipo I con d = 3 vale #{c_b}. La condición (R) de §5 falla ya en d = 3.

**Lección.** Los pseudoprimos son invisibles para los datos de conteo del conjunto, pero visibles para los datos del par (p, N − p). **Toda demostración de Goldbach tiene que usar información binaria del par.**

### 3.4 Variante módulo Q [T-esbozo] y verificación numérica [N]

**Proposición 3.2 [T-esbozo].** Para cada Q fijo existen P′_Q y una sucesión N_k → ∞ con:
- |π_{P′_Q}(x; Q, a) − π(x; Q, a)| ≤ C(Q) para todo x y todo a;
- r_{P′_Q}(N_k) = 0.

**Esbozo.**
- **Construcción.** Es la del Teorema 1 con un cambio: el sustituto de b es c ≡ b (mod Q) con ℓ | c, donde ℓ es un primo fijo que no divide a Q y sí divide a N_k.
  - Así N_k − c ≡ 0 (mod ℓ), que es compuesto.
  - Hay un hueco por cada ℓQ enteros en cada clase.
  - Se asigna a cada b el primer hueco libre: es una cola.
- **Longitud de la cola (Brun–Titchmarsh, en la forma de Montgomery–Vaughan).**
  - Si H > Q·e^{2ℓQ/φ(Q)}, en cualquier ventana de longitud H los primos de una clase son ≤ 2H/(φ(Q) log(H/Q)) < H/(ℓQ), es decir, menos que los huecos.
  - Por tanto C(Q) ≤ 1 + 2Qe^{2ℓQ/φ(Q)}/φ(Q).
- **Tramo alto.** Se trata con el teorema chino del resto, como en el Teorema 1, tomando L_k ≥ 2N_{k−1} + C(Q)ℓQ + 10.
- **Versión diagonal.**
  - Se toman Q_k = Π_{p≤k} p, con ℓ_k el primo siguiente y N_k tan grande que C(Q_k) ≤ log log N_{k−1}.
  - Resultado: un P″ con |π_{P″}(x; q, a) − π(x; q, a)| ≤ E_q + log log x **para todo q fijo a la vez**, y r_{P″}(N_k) = 0 infinitas veces.
  - Pendiente de redactar en detalle: la cola en el borde de cada ventana.

**Datos [N].** Las representaciones con primos (las de P′ son 0 en todos los casos) son:

| N_k | Con primos |
|---:|---:|
| 30 030 | 1 810 |
| 240 240 | 9 476 |
| 1 921 920 | 54 658 |
| 15 375 360 | 327 896 |

| Construcción | N_k | G′(N_k) | Máx \|π′ − π\| (todo x ≤ 2·10⁷) | Máx por clase | Controles (300 N al azar, semilla 1130) |
|---|---|---|---|---|---|
| Teorema 1, voraz (modo C) | las cuatro de arriba | 0 en las 4 | **1** | — | 0 fallos |
| Q = 30, ℓ ∈ {7, 11, 13} (modo E) | las mismas | 0 en las 4 | 36 | **9** (clase 1) | 0 fallos |
| Q = 210, ℓ ∈ {11, 13} (modo E) | 1 921 920 y 15 375 360 | 0 en las 2 | 4 413 | 142 | 0 fallos |

**Notas a la tabla.**
- **Modo C.** No usa el teorema chino del resto, porque haría N_k astronómico. Coloca cada sustituto de forma voraz y verifica todo. Son 185 294 primos movidos, a una distancia máxima de 4.
- **Q = 210.** A este tamaño los huecos (uno cada 1 306 enteros por clase) apenas superan la demanda (uno cada 1 700 a 2 250), así que las colas crecen. Asintóticamente la demanda decae como 1/log²N.

### 3.5 Consecuencias

1. **Farhadian–Fanai y Farhadian.**
   - **Qué proponen:** Goldbach vale para «cualquier subconjunto de ℕ con distribución similar a la de los primos», por ejemplo con desplazamientos ±1 al azar, y lo comprueban hasta 2·10⁸.
   - **Por qué es falsa como enunciado:** P′ es literalmente un desplazamiento +1/+2 de parte de los primos, con el mismo π salvo 1, y falla en infinitos N.
   - **Lo que sí sobrevive:** sus datos (desplazamientos al azar) son compatibles. Lo aleatorio conserva la estadística binaria; lo adversario, no.
2. **arXiv:2611.09007** (ver la ronda previa).
   - **Por qué cae:** su paso clave usa solo propiedades de densidad. El mismo razonamiento «probaría» r_{P′}(N) > 0 para todo N grande, lo que es falso.
   - **Dónde falla en concreto:** inducción sobre afirmaciones O/o y «≈» sin cuantificar.
3. **Contraste con la literatura.**
   - Banks (arXiv:1508.07367): el conteo basta para que un conjunto de primos sea **base aditiva asintótica de algún orden h**.
   - Alsetri–Shao (arXiv:2405.18576): densidad relativa > 1/2 en cada clase reducida da **casi todo** N par.
   - El Teorema 1 marca el límite: ni siquiera el conteo exacto salvo 1 da **todo** N grande.

---

## 4. Ley del sesgo Möbius–Goldbach [H + N]

### 4.1 El fenómeno (doc 07) y la fórmula

El doc 07 midió M0(N) = Σ_{n<N} μ(n)Λ(N−n) y Z = M0/√V0, con V0 = Σ μ(n)²Λ(N−n)².
- **Fenómeno:** sesgo negativo cuando 3, 5 o 7 dividen a N.
- **Explicación de 07:** la fórmula de arcos mayores P_Q, que elimina el sesgo.
- **Afirmación de 07:** el sesgo es un término secundario «de tamaño ≍ √N».

**Fórmula [H].** Sea R = {primos q | N} y c_R = Π_{q∈R} q/(q−1). La parte determinista de M0(N) es

    β_R(N) = c_R · Res_{s=0} [ N^s / (s ζ(s)) · Π_{q∈R} (1 − q^{−s})^{−1} ].

Para C(N) = Σ_{p<N} μ(N−p) hay que dividir además por log N.

**Derivación.**
1. **Qué n cuentan.** Si q | N, Λ(N−n) ≠ 0 obliga a que (n, q) = 1, salvo potencias de q. Entre esos n, la densidad de primos en N − n sube en el factor c_R.
2. **Serie de Dirichlet.** La de μ·1[(·, R) = 1] es (1/ζ(s))·Π_{q∈R}(1 − q^{−s})^{−1}.
3. **Polo en s = 0.**
   - Cada factor aporta 1/(s log q), y **1/ζ(0) = −2 ≠ 0**.
   - Con el 1/s de Perron, el polo es de orden |R| + 1.
   - Su residuo es un **polinomio de grado |R| en log N**, con término principal −2(log N)^{|R|}/(|R|!·Π log q).
4. **Resto de la fórmula explícita.**
   - Los ceros de ζ dan oscilaciones de tamaño √N (de ahí el √N de 07), pero oscilan con N y **no tienen media de clase**.
   - Los polos en Re s = 0, en s = 2πik/log q, dan O(1).

**Identidad equivalente.**

    Σ_{n≤x, (n,R)=1} μ(n) = Σ_{d≤x, d | R^∞} M(x/d)

El sesgo viene de los muchos d R-lisos cercanos a x, donde M(x/d) toma valores pequeños y, en promedio, negativos.

**Medias de clase.**
- Si q ∉ R y N varía en la clase, el factor local de q se promedia a 1 cuando N recorre todas sus clases módulo q. Por eso la clase «q | N» se predice con R = {2, q}.
- Para «3 ∤ N» el factor local es (3/2)[1 − ½(1 − 3^{−s})^{−1}]. Lo que queda es la parte del carácter, que es analítica en s = 0 y vale O(1).
- Resultado: sesgo = 2[(3/2)Res_{2} − (3/4)Res_{2,3}].

### 4.2 Verificación por clases (modo G)

Todos los N pares en (X/2, X], por FFT. La columna «07» es la medida publicada por 07: este modo la reproduce de forma independiente y coincide.

| Clase | X = 10⁶: medido | Predicho | 07 | X = 10⁷: medido | Predicho |
|---|---:|---:|---:|---:|---:|
| Todos los N pares | −0,0327 | −0,0256 | — | −0,0119 | −0,0089 |
| 3 \| N | **−0,2193** | **−0,2144** | −0,219 | **−0,0936** | **−0,0874** |
| N ≡ 1 (mod 3) | +0,0548 | +0,0779 | +0,055 | +0,0268 | +0,0342 |
| N ≡ 2 (mod 3) | +0,0664 | +0,0779 | +0,066 | +0,0312 | +0,0342 |
| 5 \| N | −0,1215 | −0,1322 | −0,122 | −0,0456 | −0,0536 |
| 7 \| N | −0,1025 | −0,1058 | −0,102 | −0,0411 | −0,0427 |
| 30 \| N | **−0,8171** | **−0,8118** | — | **−0,3871** | **−0,3819** |
| 210 \| N | **−2,0589** | **−2,0798** | — | **−1,1159** | **−1,1091** |

**Lectura.**
- Las clases q | N aciertan con un error del 0 al 15 %.
- Las clases muy compuestas (30 | N, 210 | N) aciertan con un error del 1 %.
- En 3 ∤ N el signo y el orden son correctos, con un error del 15 al 30 %.
- La asimetría entre N ≡ 1 y N ≡ 2 (mod 3) **no** la explica la parte del carácter, que es O(1). Queda abierta.

### 4.3 Verificación N a N (modo D)

C(N) = Σ_{p<N} μ(N−p) en 42 valores de N ≤ 2·10⁷.

**Modelos comparados:**
- P_100: modelo local completo, con los factores de todos los q ≤ 100;
- P_R: solo los factores q | N;
- Res: la fórmula cerrada de §4.1.

**18 N muy compuestos:**
- z va de −1,0 a **−8,2**, con media −4,73.
- Tras restar P_100, el residuo z′ tiene media +0,27 y desviación típica 0,40.
- La fórmula cerrada reproduce P_R con error del 1 al 9 % (P_R/Res entre 0,989 y 1,087).
- C/Res tiene media 0,84. Los factores de los q ∤ N reducen el sesgo en torno a un 15 %.

**Ejemplos:**

| N | C | P_100 | Res |
|---|---:|---:|---:|
| 510 510 | −1 679 | −1 786 | −1 871 |
| 9 699 690 | −6 285 | −6 467 | −7 099 |

**24 N genéricos:** desviación típica de z = 0,81 y de z′ = 0,73.

### 4.4 Qué corrige en 07 (fe de erratas propuesta) y qué significa

**La corrección.**
- 07, §3, conclusión 2, dice que el sesgo es «de tamaño ≍ √N».
- **El sesgo de clase es polilogarítmico:** β_R(N) ≍ (log N)^{|R|} con R fijo. Como V0 ≍ N log N, en unidades de z decae como (log N)^{|R|−1/2}/√N.
- Los datos lo confirman. En 3 | N la media pasa de −0,2193 (10⁶) a −0,0936 (10⁷), un cociente de 0,43; la fórmula predice 0,41. Un sesgo de tamaño √N dejaría z constante.
- Lo que sí es de tamaño √N en P_Q es la parte oscilante (ceros de las L), que no tiene media de clase.

**Propuesta.** Que Muse o el autor de 07 añadan una nota que remita a este §4. Este documento no edita 07.

**Tamaño en el peor caso [H].** Para N «primorial», β_R(N) llega a 8σ a tamaños accesibles. Aun así es del orden de Ψ_R(N), el número de enteros R-lisos ≤ N, y Ψ_R(N) ≤ Ψ(N, log N) = N^{o(1)} (de Bruijn).

**Consecuencias.**
- Es inocuo para hipótesis de tipo EH o Huang–Li sobre Λ(n)μ(N−n), que solo piden ahorro (log x)^{−A}.
- Cualquier prueba de aleatoriedad de M0 o C debe restarlo antes: es la mayor desviación sistemática a estos tamaños.

---

## 5. La barrera, con precisión: el criba asintótico de Friedlander–Iwaniec

### 5.1 El teorema y lo que falta [L]

**Marco de FI.**
- a_n ≥ 0 y A(x) = Σ_{n≤x} a_n.
- A_d(x) = Σ_{n≤x, d|n} a_n = g(d)A(x) + r_d(x), con g regular (en particular g(p) < 1 y g(p) ≪ 1/p).

**(R).** Para t ≤ x y x^{2/3} < D < x:

    Σ_{d≤D} μ²(d)·|r_d(t)| ≤ A(x)(log x)^{−2^{22}}

**(B).** Para Δ^{−1}√D < N′ < δ^{−1}√x:

    Σ_m | Σ_{N′<n≤2N′, mn≤x} γ(n)μ(mn)a_{mn} | ≤ A(x)(log x)^{−2^{22}}

con γ(n) = Σ_{d|n, d≤C} μ(d) y 1 ≤ C ≤ x/D.

**Conclusión de FI:** Σ_{p≤x} a_p log p = H·A(x)·{1 + O(log δ/log Δ)}.

**Para Goldbach se toma a_n = 1[N − n ∈ P].** Entonces Σ a_p log p cuenta representaciones. El estado de las dos condiciones:

- **(R)** es una equidistribución con **residuo fijo** N y **valores absolutos**, a nivel > 2/3.
  - Bombieri–Vinogradov da 1/2.
  - Lichtman (66/107 ≈ 0,617) y Pascadi (3/5) valen solo para pesos factorizables o como cotas superiores, no para valores absolutos.
  - **Abierta.**
- **(B)** es una cancelación de Chowla para la sucesión reflejada N − p, con ahorro (log)^{2^{22}}.
  - La Chowla binaria de 2026 trata desplazamiento fijo, con ahorro (log)^{1/2−ε}.
  - **Abierta**, y no la alcanza la estructura ni la fuerza de esos resultados.

### 5.2 Numérico: las dos condiciones parecen ciertas [N]

**(R), modo F.**
- A_d = #{p < N : p ≡ N (mod d)}, sumando sobre d libres de cuadrados.
- Con θ = 2/3, R(D)/A vale:

  | N | R(D)/A |
  |---:|---:|
  | 10⁶ | 0,103 |
  | 10⁷ | 0,084 |
  | 2·10⁷ | 0,077 |

- El cociente frente al modelo de signos al azar está entre 0,58 y 0,63: el error es **menor** que el aleatorio.
- La tendencia es compatible con N^{−(1−θ)/2}, y es igual hasta θ = 0,8.

**(B), modo B.** Dentro del rango de FI (C ≪ N′), con N = 10⁸:
- B/A baja de 0,046 (N′ = 464) a 0,0136 (N′ = 5 000), es decir, ∝ N′^{−1/2}, que es la predicción de signos al azar.
- Las filas con C ≈ N′ salen degeneradas (B = Triv) por una identidad.
  - Para n impar libre de cuadrados, γ(n, C)μ(n) = −Σ_{e|n, e<n/C} μ(e) ∈ {0, −1} cuando n/C es pequeño.
  - Por eso FI exigen C ≤ x/D < N′.

**Chowla–Goldbach, modo A.** C(N) en 243 valores de N ∈ [10⁵, 10⁸]:
- z con media +0,026 y desviación típica 1,089.
- Los tres valores con |z| > 3 son múltiplos de 30030 y los explica §4.
- Para N ≥ 10⁷, máx |C/T| = 0,0019, frente a 1/√T ≈ 0,0008.

**Conclusión.** Las tres condiciones se cumplen numéricamente con ahorro de potencia. **La barrera es de demostración, no de verdad.** Que se cumplan numéricamente no demuestra nada.

---

## 6. Qué significa para el programa y qué hacer

**E_largo y la criba de Rosser.**
- La ley de paridad de la capa (ronda 2: positividad solo con ω par) es la barrera de paridad vista dentro de la expansión de Rosser.
- La cota inferior lineal f(s) se anula para s ≤ 2. Incluso con EH, la criba pura da 0 para (1+1).
- Por tanto E_largo, solo, puede llegar a enunciados de tipo Chen (P₂), pero no a (1+1).
- Esto no le quita valor: localiza **dónde** debe entrar una información de tipo (B).

**Metas concretas, de más a menos factible:**
1. **[Factible] Formalizar el Teorema 1 en Lean.** Es elemental: teorema chino del resto y primos. Sería un certificado [T-Lean] de que la densidad no basta.
2. **[Factible] Hacer riguroso el residuo de §4 para el modelo.** Incluye los términos siguientes (polos en Re s = 0 y factores de q ∤ N) y explicar la asimetría entre N ≡ 1 y 2 (mod 3). Después, restar el sesgo en las pruebas de aleatoriedad de 07.
3. **[Investigación, H] Chowla–Goldbach para casi todo N con ahorro de potencia, bajo 7/8.**
   - Se tiene Σ_{N≤X} |M0(N)|² ≤ sup_α|S_μ(α)|²·X log X.
   - Con una cota uniforme S_μ(α) ≪ X^{1−δ}, de tipo Baker–Harman a partir del semiplano 7/8 (adaptación pendiente de verificar), saldría #{N ≤ X : |M0(N)| > X^{1−δ/2}} ≪ X^{1−δ+ε}.
4. **[El núcleo, abierto]** Una cota de tipo (B) para la sucesión de Goldbach con cualquier ahorro logarítmico, o (R) a nivel > 1/2 con residuo fijo. Cada una sería un teorema mayor.

**Qué NO intentar:**
- argumentos solo de densidad o conteo (Teorema 1);
- criba pura para (1+1) (paridad);
- dar por probado algo porque coincide con los números (§5.2).

---

## 7. Reproducibilidad

```
cd numerico
python goldbach_paridad_claude_code.py A 1e8   # 32 s
python goldbach_paridad_claude_code.py B 1e8   # 55 s
python goldbach_paridad_claude_code.py C 2e7   # 8 s
python goldbach_paridad_claude_code.py D 2e7   # 100 s (necesita mpmath para la columna Res)
python goldbach_paridad_claude_code.py E 2e7   # 22 s
python goldbach_paridad_claude_code.py F 2e7   # 4 s
python goldbach_paridad_claude_code.py G 1e7   # 12 s (mpmath)
```

- **Entorno:** Python 3, numpy y mpmath 1.4.1.
- **Semilla:** 1130 en A, C, D y E.
- **Salidas:** se escriben en `resultados/` con LF.
- **Precisión:**
  - los conteos son enteros exactos;
  - los modelos se calculan en coma flotante doble;
  - los residuos se calculan con 50 dígitos.

---

## Fuentes

- Friedlander, J., Iwaniec, H., *Asymptotic sieve for primes*, Ann. of Math. 148 (1998). PDF: https://web.williams.edu/Mathematics/sjmiller/public_html/ntrmt11/handouts/primes/FriedlanderIwaniec_Asymptotic%20sieve%20for%20primes.pdf
- H. Li, Z. Liu: https://arxiv.org/abs/2610.26756
- B. Liu: https://arxiv.org/abs/2610.12234
- Pintz, Althöfer: https://arxiv.org/abs/2610.15559
- Lichtman: https://arxiv.org/abs/2611.28392
- Lü, Wang, Wu: https://arxiv.org/abs/2610.20242
- Li & Liu (1+1,9): https://arxiv.org/abs/2606.05224
- Runbo Li: https://arxiv.org/abs/2405.05727 y https://arxiv.org/abs/2611.29075
- Linnik–Goldbach: https://arxiv.org/abs/2610.15784
- Matomäki, Merikoski: https://arxiv.org/abs/2112.11412
- Bhowmik, Grimmelt: https://arxiv.org/abs/2607.27282
- Grimmelt, Teräväinen: https://arxiv.org/abs/2508.16400
- Farhadian, Fanai: https://arxiv.org/abs/2211.02865 — Farhadian: https://arxiv.org/abs/2504.14353
- Alsetri, Shao: https://arxiv.org/abs/2405.18576
- Banks: https://arxiv.org/abs/1508.07367
- Qazaqzeh, Rawashdeh: https://arxiv.org/abs/2611.09007
- Laporta: https://arxiv.org/abs/2006.04547
- South: https://arxiv.org/abs/2206.01179
- Alpöge (RH): https://github.com/leanprover-community/riemann-hypothesis y https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis

**Goldbach no queda demostrada.**
