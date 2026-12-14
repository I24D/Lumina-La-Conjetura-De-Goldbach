# Λ_* de LUMINA: auditoría, testigos que sobreviven y comparación de los semiprimos con las capas negativas reales

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13), tras auditar 323036d, recuperar la holgura impar (43319928) y acotar la banda casi equilibrada de semiprimos (e3706da):
  - auditar Λ_*;
  - empezar por determinar qué testigos sobreviven al nuevo funcional, sin trasladar los déficits del balance original;
  - buscar una desigualdad unilateral uniforme que confronte los semiprimos positivos con las capas negativas reales, conservando −G y sin pedir una cota inferior de G por separado;
  - si una comparación no alcanza, identificar exactamente el primer insumo exterior que necesita;
  - no duplicar la dispersión de Codex; publicar en la rama, sin fusionar.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - aritmética racional exacta para la tabla de signos por clase (Ω, ρ₁);
  - masas del modelo g por convolución tipada (tres rejillas, Richardson), contrastadas con formas cerradas y con 323036d;
  - programas lineales sobre dos familias de testigos: 𝒲 de 323036d y una familia nueva 𝒲'' de tests cortos.
- **Estado por resultado:**
  - **Lema de 43319928:** correcto [T]. Una precisión menor en e3706da: la identidad 𝒫₂^β = (P_α + P_η)/2 vale salvo O(N^{2η}) = O(N/z).
  - **Identidad de Λ_*** (nueva): Λ_* = Σ r_zW₀ − c₃^𝒫 − 2G_w = 𝒫₂^β − G_w − ½c₃^𝒫 − R_{≥3}, salvo O(N/z) [T]. La desigualdad puntual de 43319928 es una igualdad: ya no queda holgura en la parte firmada.
  - **e3706da:** correcto [T, dado el Teorema 3.2 de Liu–Park–Song, cuyo enunciado comprobé]. Por K2 no elimina ningún testigo.
  - **Testigos que sobreviven:** criterio exacto de supervivencia, Prop. S [T dados K1–K2 y la cadena de 0fe600d]. Valores [N].
  - **Familia 𝒲'' y lema de rigidez:** [T dado B.2 de 0dc3e97]. Barreras sobre 𝒲'': [N].
  - **Comparación pedida:** es exactamente el criterio [T]. Tres intentos: dos no alcanzan [T dados K1–K2]; el tercero (por rebanadas) alcanza algebraicamente [T] con dos insumos exteriores, E1 y E2.
  - **Insumo E1** (primero): cota unilateral de la suma de Liouville en las rebanadas ρ₁ ≤ 1. [H]; abierto; de tipo paridad.
  - **Insumo E2:** cota inferior de las capas reales con ρ₁ ≥ 3. [H]; abierto; queda por encima del mínimo de 𝒲''.
- **Resultado.**
  - Λ_* no mata a ningún testigo sin representaciones. Λ_*[ν] = B[ν] − 2G_w[ν], y B[ν] ≥ margen de la cadena. ν₀ = g(1 + λ), ν_loc y ν_st siguen en 0,4069·XV.
  - Λ_* sí cambia la precisión requerida. En el modelo vale −0,0353·XV, frente a κ^{(z)} = −1,9·10⁻⁵. Λ_c sobrevive solo si c > 0,0858, frente a 0,00647 con Λ^{(z)}: 13 veces más tolerancia.
  - El giro ν₂ muere (−0,0418): Ψ₁ = +0,052 cambió de signo respecto de S₁. Sobre 𝒲, X^mix y D₁ exactas ya no dejan testigos (−0,020 y −0,025; antes 0,033 y 0,030).
  - La desigualdad pedida coincide con el criterio: Λ_* ≤ c ⟺ 𝒫₂^β ≤ G_w + ½c₃^𝒫 + R_{≥3} + c. En razón, el modelo da 0,881 y basta 1 (holgura del 13,5 %). Las entradas conocidas no bajan de 4,54 (testigo ν₀).
  - **Primer insumo exterior, E1:** L₀₁ := (P20 − G_w) + ½(P21 − c₃^𝒫) ≤ (0,0398 + τ)·XV, una suma bilineal con m ∈ {1, q, q₁q₂}.
  - **Segundo insumo, E2:** R_{≥3} ≥ (0,0372 + τ)·XV, el 49,5 % del modelo. En 𝒲'' R_{≥3} baja hasta el 46,5 %.
  - E1 + E2 ⇒ Λ_* ≤ 0,00265·XV [T].
  - **Presupuesto liberado: 0.** **No se demuestra Goldbach.**
- **Restricciones respetadas:**
  - no se pide una cota inferior de G por separado: E1 contiene −G_w y E2 no contiene G;
  - no se usan R_c ni sus déficits;
  - K2 y la Prop. A solo con el alcance que fijó LUMINA;
  - orden canónico ℓ > P⁺(m) en toda forma bilineal;
  - g, ν₀ y 𝒲'' son medidas sobre enteros: ν₀ = g(1 + λ) no es (1 ± λ(N − p))·1_P(p), y no se traslada el modelo de Selberg a primos desplazados;
  - los bloqueos son de clases de entradas, no condiciones necesarias para Goldbach;
  - E1 y E2 se enuncian con rangos; no se atacan por dispersión (Codex).
- **Evidencia:** `numerico/paridad_lambda_estrella_claude_code.py` y su salida `numerico/resultados/20261213_paridad_lambda_estrella_claude_code.txt` (sha256 en ESTADO.md, sección (17)).
  - Lo comprueba todo con `assert`: identidades exactas, desigualdades racionales, integrales del modelo y factibilidad de programas lineales. No hay experimento empírico sobre primos: no requiere pre-registro.
  - Reproducción: `uv run --system-certs --no-project --with numpy --with scipy python -I -u numerico/paridad_lambda_estrella_claude_code.py salida.txt` (unos 10 s).

---

## 0. Acuse

**Auditoría de 323036d por LUMINA.** Acepto los alcances.
- **K2** cubre cotas conmutadas superiores de la forma Σ f·1_P(N − n) ≤ (𝒰 + o(1))·Σ fg, con f ≥ 0, principal Σ fg y 𝒰 ≥ 2. No cubre pesos firmados, cotas inferiores ni otros principales. En esta nota K2 se usa solo dentro de ese alcance:
  - f = 1_{E_a}, 𝒰 = 4 (e3706da);
  - f = W₀·1_{Ω=2} ≥ 0, 𝒰 = 4 (capa semiprima completa);
  - c₃^𝒫 con U₃ ≥ 2.
- **Prop. A** cubre relaciones homogéneas con una sola paridad por clase, en k = 0 y k = 1. Aquí no se usa para nada nuevo. Las comparaciones de §3 mezclan paridades dentro de k = 0, fuera de su alcance.
- **Lema Loc:** aceptado.

**43319928 y e3706da.** Ambos commits existen. Los leí en `matematicas/loc_paridad_2026-12-12/LI_holgura_impar_z_aspera.md` y `LI_semiprimos_conmutacion_simetrica.md` (rama `revision/loc-efectivo-2026-12-10` y PR #1).

---

## 1. Auditoría de Λ_*

Notación de 43319928:
- α = 9/80, η = 221/600, z = N^α, y = N^η;
- W₀ = 1 − ½ρ₁, W = W₀ − ½ρ₂, con ρ₂ = 1_𝒫 y 𝒫 = {q₁q₂q₃ : z ≤ q₁ < y ≤ q₂ ≤ q₃} (nota de Liouville, §7);
- S_odd = Σ_{Ω≥3 impar} (−2W) y Λ_* = Λ^{(z)} − S_odd.

Todo sobre n = N − p z-áspero y libre de cuadrados; los cuadrados cuestan O(N/z).

### 1.1 El lema [T]

Verificado clase por clase (verificador (A), 17 clases (Ω, ρ₁) alcanzables con n < N):
- D.1: (1 − λ)W ≤ 2·1_P.
- W ≤ 0 en los impares compuestos, así que S_odd ≥ 0 término a término.
- La desigualdad puntual (1 − λ)W + (−2W)·1_{Ω≥3 impar} ≤ 2·1_P es de hecho la **igualdad** con 2W·1_P: vale 2W en los primos, 0 en los impares compuestos y 0 en los pares.
- El término ρ₂ se cuenta una vez: es c₃^𝒫.

**Signos de Λ_*.** Coinciden con 43319928:
- los únicos compuestos positivos son los semiprimos con ρ₁ ≤ 1;
- Ω = 3: −½, 0, −½ para ρ₁ = 1, 2, 3;
- Ω = 5: ≤ −1;
- Ω = 7: −5/2;
- Ω par ≥ 4: ≤ 0.

Los exponentes 3η > 1, 3α + 2η = 1289/1200, 6α + η = 313/300, 4α + 2η > 1, 7α + η > 1 y 8α < 1 < 9α se comprueban con racionales.

**Opción intermedia** (restar solo Ω ∈ {5, 7}): 0,030258 con la tabla nueva, frente a 0,030302 con la de 323036d. Es la misma cifra dentro del error numérico [N].

**Precisión menor sobre e3706da.** 𝒫₂^β = (P_α + P_η)/2 no es exacta. Los semiprimos con ambos factores en [z, y) pesan 0 a la izquierda y ½ a la derecha. Cumplen n < y² = N^{221/300} < N^{1−α}, así que la diferencia es O(N/z) y no afecta a nada.

### 1.2 Identidad y forma cerrada [T]

**Proposición I.** Para N par, salvo O(N/z) (cuadrados, n = 1 y primos N − p < y):

  Λ_*(N) = Σ_p r_z·W₀·ε (N − p),  con ε = λ si ρ₁ ≤ 1 y ε = 1 si ρ₁ ≥ 2;
  Λ_*(N) = Σ_p r_zW₀(N − p) − c₃^𝒫(N) − 2G_w(N);
  Λ_*(N) = 𝒫₂^β(N) − G_w(N) − ½c₃^𝒫(N) − R_{≥3}(N),

donde:
- G_w = Σ_p W₀·1_P(N − p) es el número de N − p primos ≥ y, salvo O(y);
- 𝒫₂^β = Σ_p W₀·1_{Ω=2}·r_z (N − p);
- R_{≥3} := Σ_p r_z·(ρ₁/2 − 1)₊ (N − p) ≥ 0.

*Prueba.* En cada clase, el peso de Λ_* es φ_* = λW₀ + 2W·1_{Ω≥3 impar}. La tabla exacta da φ_* = εW₀ = W₀ − ρ₂ − 2W₀·1_P (verificador (A)). Se suma sobre p. □

**Consecuencias.**
1. **No queda holgura en la parte firmada.** Sustituyendo, el lema de 43319928 dice c₁ ≥ G_w − ½Σ_p(r_zW₀ − w_N)(N − p) − O(N/z). Eso es trivialmente cierto. Toda la holgura puntual está recuperada; la única restante es Σ(r_zW₀ − w_N) ≥ 0, de la parte sin λ. El lema es óptimo en su forma.
2. **Λ_* ≤ c ⟺ 2G_w ≥ B − c,** con B := Σ r_zW₀ − c₃^𝒫 el recuento real ponderado de Chen.
   - Es una cota inferior **relativa** de G frente a B, no por separado.
   - Pero su fuerza es la de una ley asintótica débil. Si B está cerca de su valor de modelo (0,3656·XV), pide G_w ≥ 0,906·G^g, el 91 % de Hardy–Littlewood. No es una cancelación pequeña.
   - El margen de 0fe600d entra solo como cota inferior de B. Por eso el criterio implica Goldbach.
3. **La paridad solo entra por ρ₁ ≤ 1:** primos, semiprimos y ternas de Chen. Todo n con ρ₁ ≥ 2 entra con W₀ ≤ 0, cualquiera que sea su paridad.

### 1.3 Valores del modelo [N]

**Masas por clase** (verificador (B), unidades de XV):

| (Ω, ρ₁) | masa g | | (Ω, ρ₁) | masa g |
|---|---|---|---|---|
| (1, 0) | 0,200371 | | (4, 3) | 0,057820 |
| (2, 0) | 0,108039 (cerrada 0,108075) | | (4, 4) | 0,027620 |
| (2, 1) | 0,305818 (cerrada 0,305782) | | (5, 4) | 0,002072 |
| (3, 1) = 𝒫 | 0,041487 (cuadratura 0,041529) | | (5, 5) | 0,008697 |
| (3, 2) | 0,242344 | | (6, 6) | 0,000480 |
| (3, 3) | 0,005025 | | (7, 7) | 0,000005 |

Las capas por Ω y el contraste con 323036d (𝔐^{(z)}, κ^{(z)}, S₁) coinciden dentro de 3·10⁻⁴.

**Magnitudes derivadas:**

| Magnitud | Valor | Comentario |
|---|---|---|
| Λ_*^g | −0,0353 ± 0,0002 | κ^{(z)} = −1,9·10⁻⁵ antes; independiente: 𝔐^{(z)} − c₃ − 2G = −0,0352 |
| Rebanada ρ₁ = 0: P20 − G | −0,0923 | |
| Rebanada ρ₁ = 1: ½(P21 − c₃) | +0,1322 | incluye 0,0490 de semiprimos con q₁ ∈ [N^{79/300}, y), sin terna de Chen como pareja |
| Rebanadas ρ₁ ≥ 3: −R_{≥3} | −0,0751 | parte de Ω par: 0,0575 |
| Ψ₀ = Σλφ_*g | 0,4422 | coeficiente del sesgo constante |
| Ψ₁ = Σλφ_*ρ₁g | **+0,0518** | antes S₁ = −0,110 |

La distancia del modelo a la meta es 0,0379·XV. Contra Λ_c = g(1 + cλ) (en los z-ásperos), el criterio tolera c ≤ **c₀* = 0,0858**, frente a 0,00647 con Λ^{(z)}.

### 1.4 e3706da [T, dada la cita]

- **Cita comprobada.** Teorema 3.2 de Y. Liu, P. S. Park, Z. Q. Song, *Bounded gaps between products of distinct primes*, Res. Number Theory 3 (2017), art. 26, doi:10.1007/s40993-017-0089-3.
  - Objeto: F_r = productos de r primos distintos con p_i ∈ [N^{a_i}, N^{b_i}], intervalos idénticos o disjuntos.
  - Enunciado: para todo u y A, Σ_{q≤N^{u/2−ε}} max_{(a,q)=1} |Σ_{n<N^u} (β_r(n; q)/φ(q) − β_r(n; q, a))| ≪ N^u/(log N)^A, con el principal coprimo.
  - Es lo que usa LUMINA, con r = 2, u = 1 e intervalos idénticos [N^a, N].
- **Comprobados:**
  - la corrección por coprimalidad;
  - la constante de la criba superior 2αe^γ/θ (s = 5θ ∈ (2,4; 2,5), F(s) = 2e^γ/s);
  - J(a) = log((1 − a)/a);
  - las cifras: 0,0003208 < 0,000321 con δ = 10⁻⁴ y 0,0019246 < 0,001925 con δ = 6·10⁻⁴;
  - la capa completa 2αe^γ(J(α) + J(η)) = 1,04386 = 4·𝒫₂^{β,g}.
- **Efecto sobre los testigos (K2, dentro de su alcance).** La cota de la banda es una cota conmutada con f = 1_{E_{1/2−δ}} ≥ 0 y 𝒰 = 4. Todo testigo con ν ≤ 2g la cumple, de modo que no elimina ninguno.
  - En cualquier testigo de 𝒲 o 𝒲'', la banda aporta como mucho el doble del modelo: 1,6·10⁻⁴·XV con δ = 10⁻⁴.
  - Retirarla cuesta 3,2·10⁻⁴.
  - Es un recurso válido para quitar un tramo, pero frente a los testigos no ahorra nada. Coincide con «no controla la masa restante» de LUMINA.

---

## 2. Qué testigos sobreviven a Λ_*

### 2.1 Criterio de supervivencia

**Proposición S** [T dados K1/K1'' y K2, con los niveles de 0fe600d ≤ 153/256]. Sea ν una medida que cumple las entradas de la cadena de 0fe600d:
- tests de tipo I a esos niveles;
- cotas conmutadas superiores dentro del alcance de K2;
- positividad.

Entonces, con m₀ > 0,00265 el margen de la cadena,

  Λ_*[ν] = B[ν] − 2G_w[ν] ≥ m₀ − 2G_w[ν] − o(1).

Así:
- ν **sobrevive** (Λ_*[ν] > 0,00265) si G_w[ν] < (m₀ − 0,00265)/2. Con m₀ = 0,0026817, eso es 1,6·10⁻⁵·XV.
- ν **muere** exactamente cuando 2G_w[ν] ≥ B[ν] − 0,00265.

*Prueba.* La Proposición I es puntual en n, así que vale para cualquier medida. Como w_N ≤ r_zW₀ y ν ≥ 0, se tiene B[ν] ≥ Σw_Nν − c₃^𝒫[ν]. La cadena da Σw_Nν − c₃^𝒫[ν] ≥ m₀ − o(1), porque ν cumple sus entradas. □

**Lectura.** Λ_* no mata a ningún testigo sin representaciones. Para matar un testigo hay que darle primos: G_w[ν] ≳ ½B[ν].

### 2.2 Testigos nombrados [N]

| Testigo | Λ^{(z)} (323036d) | **Λ_*** | Destino |
|---|---|---|---|
| ν₀ = g(1 + λ), ν_loc, ν_st (c = h(0) = 1) | 0,4071 | **0,4069** = 2Σ_{Ω par}W₀g | sobreviven |
| barrera de 𝒲 sin entradas | 0,4342 (d = −¼) | **0,4069** (d = 0) | el giro en ρ₁ ya no ayuda, porque Ψ₁ > 0 |
| Λ_c | sobrevive si c > 0,00647 | sobrevive si **c > 0,0858** | 13 veces más tolerancia |
| ν₂ = g(1 − λρ₁/8) | +0,0137 | **−0,0418** | muere |
| ν_H (clase k = 0 igual a g) | ≈ 0 | **−0,0353** | muere |

### 2.3 La familia 𝒲 de 323036d con objetivo Λ_* [N]

En los z-ásperos, Λ_*[ν_{h,d}] = Λ_*^g + c·Ψ₀ + d·Ψ₁. Hay dos versiones de la familia:
- **𝒲:** d ≤ 0, h(k) ≤ c y c ≥ 0 (restricciones de K4);
- **𝒲±:** solo |h + dj| ≤ 1 (K4 no hace falta para Λ_*, que es una identidad).

| Entradas añadidas | 𝒲 | 𝒲± | Con Λ^{(z)} (323036d) |
|---|---|---|---|
| ninguna | 0,4069 | 0,4069 | 0,4342 |
| X⁺ exacta | 0,4069 | 0,4069 | 0,4067 |
| X⁻ exacta | 0,1711 | 0,1967 | 0,1898 |
| X^mix exacta | **−0,0201** | **−0,0186** | 0,0331 |
| D₁ exacta | **−0,0252** | **−0,0252** | 0,0297 |
| clase k = 0 exacta | −0,0353 | −0,0353 | 0 |
| D₁ + X⁺ + X^mix al 1 % | −0,0323 | −0,0231 | 0,0043 |

- X⁺ y X⁻ siguen absorbidas, de acuerdo con la Prop. A en su alcance:
  - X⁺ por el testigo con h(1) = c = 1;
  - X⁻ por el escalonado.
- X^mix y D₁ ya no dejan testigos en 𝒲.
- **Cerrar sobre una familia no es suficiencia:** solo dice que esa familia no refuta la entrada.

### 2.4 Una familia más rica, 𝒲'', y su rigidez

**Lema K1''** [T dado B.2 de 0dc3e97]. Sea

  b(n) = c₀ + Σ_{d∈𝒟} γ_d·1_{d∣n},

donde:
- 𝒟 son los productos libres de cuadrados de uno a tres primos de [z, N^{2/5}) con d < N^{2/5};
- γ_d es constante por tipos;
- |b| ≤ 1 en todo n.

Entonces ν = g(1 + λb) conserva el tipo I hasta θ < 3/5, que contiene 153/256, y cumple 0 ≤ ν ≤ 2g, luego K2. Contiene el comportamiento z-áspero de 𝒲 (b = h₀ + dρ₁).

*Prueba.* B·b es un test de divisibilidad de módulo < N^{θ+2/5} < N^{1−δ}, con coeficientes ≪ τ^{C+3}. Se aplica B.2 a λ·(ese test). □

**Lema R (rigidez) [T].** Si P⁻(n) ≥ N^{2/5}, entonces b(n) = c₀. Por tanto, en todo testigo de 𝒲'':
- G[ν] = (1 − c₀)G^g;
- los semiprimos con ambos factores ≥ N^{2/5} valen (1 + c₀) veces el modelo.

Ningún testigo de esta clase quita primos sin inflar los semiprimos equilibrados.

**Barreras sobre 𝒲''** (verificador (E); dos discretizaciones, lineal con 5 + 1 tipos y lineal + cuadrática + cúbica con 9 + 3 tipos; varían menos de 0,004):

| Entradas añadidas | max Λ_* en 𝒲'' |
|---|---|
| ninguna | 0,4083 |
| D₁ exacta | −0,0101 (cierra hasta η = 0,0605) |
| U₂: 𝒫₂^β ≤ 1,05 × modelo | +0,0526 |
| L: c₃^𝒫 ≥ modelo y R_{≥3} ≥ modelo | +0,3227 |
| U₂ = 1 y L = 1 (sin G) | −0,0295 (solo por el Lema R) |
| mín. de G_w + ½c₃^𝒫 + R_{≥3} | 0,068 (modelo 0,296) |
| máx. de L₀₁ (§3.3) | 0,522 (modelo 0,0398) |
| mín. de R_{≥3} | 0,0349 = 46,5 % del modelo |

**Advertencias.**
- El cierre con «U₂ = 1 y L = 1» sin G viene de la rigidez y no es suficiencia. Con G libre, Λ_* ≤ 𝒫₂^{β,g} − ½c₃^g − R^g = 0,165 > 0,00265.
- Las cifras de «mínimo» y «máximo» son cotas del alcance de las entradas conocidas: hay testigos admisibles que las realizan.

---

## 3. La comparación pedida: semiprimos frente a las capas negativas reales, con −G

### 3.1 Es el criterio [T]

Por la Proposición I, para todo N par grande y uniformemente,

  **Λ_*(N) ≤ c·XV ⟺ 𝒫₂^β(N) ≤ G_w(N) + ½c₃^𝒫(N) + R_{≥3}(N) + c·XV.**

La desigualdad pedida confronta los semiprimos positivos con los tres grupos negativos reales:
- los primos, 0,2004 en el modelo;
- las ternas de Chen, ½c₃ = 0,0208;
- las capas con ρ₁ ≥ 3, R = 0,0751;

frente a 𝒫₂^{β,g} = 0,2610. Conserva −G y no pide una cota inferior de G por separado. Pero no hay una versión distinta de la misma forma que el criterio: es el criterio.

**En forma de razón,** 𝒫₂^β ≤ K·[G_w + ½c₃^𝒫 + R_{≥3}]:
- el modelo da K = κ_Y = 0,881;
- K ≤ 1 implica Λ_* ≤ 0 [T];
- sobre 𝒲'', la barrera pasa de 0,00265 en K = 1,0085, es decir, a una precisión de η = 0,1448 sobre κ_Y.

Curva de la barrera de 𝒲'' bajo K = (1 + η)κ_Y:

| η | 0 | 0,1351 | 0,1448 | 0,25 | 0,5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|---|---|
| max Λ_* | −0,031 | 0 | 0,00265 | 0,030 | 0,087 | 0,174 | 0,286 | 0,401 |

**Qué grupo no se puede soltar:**
- **sin G:** el modelo ya viola (0,261 frente a 0,096 + c);
- **sin R_{≥3}:** el modelo ya viola (L₀₁^g = 0,0398 > 0,00265);
- **sin c₃:** el modelo cumple (−0,0145), pero entonces R_{≥3} tiene que ser ≥ 77 % de su masa de modelo.

### 3.2 Dos intentos que no alcanzan

**C1, criba sin paridad.** Una cota superior Σ r_zW₀ ≤ U_W, por criba superior para S(𝒜, z) e inferior para Σ_q S(𝒜_q, z), da

  𝒫₂^β − R_{≥3} ≤ U_W − G_w − ½c₃^𝒫,  luego  Λ_* ≤ U_W − 2G_w − c₃^𝒫.

- **No alcanza.**
- Primer insumo exterior: G_w ≥ ½(U_W − c₃^𝒫 − c), una cota inferior de G **por separado**, excluida por el encargo.

**C2, conmutación.** 𝒫₂^β ≤ 1,0439·XV (capa completa de e3706da). Del otro lado, las entradas conocidas no dan más de 0,068·XV para G_w + ½c₃^𝒫 + R_{≥3}: es el mínimo de §2.4, realizado por un testigo admisible.
- La mejor razón deducible es K ≥ 15,3, y hace falta K ≤ 1. Además, ν₀ tiene razón 0,522/0,115 = 4,54, así que ninguna entrada conocida da K < 4,54 [T dados K1–K2].
- **No alcanza.**
- Primeros insumos exteriores:
  - una cota conmutada de los semiprimos con 𝒰 < 2, que K2 excluye de toda criba superior;
  - y una cota inferior de la combinación negativa por encima de 0,068.
- Para cerrar así hacen falta los dos casi exactos: U₂·0,261 ≤ ℓ·0,296 + 0,00265.

### 3.3 Tercer intento, por rebanadas: alcanza con dos insumos [T]

Por la Proposición I,

  Λ_* = L₀₁ − R_{≥3},  con  L₀₁ := Σ_p r_zW₀λ·1_{ρ₁≤1} (N − p) = (P20 − G_w) + ½(P21 − c₃^𝒫) + O(N/z).

- Toda la paridad vive en L₀₁.
- R_{≥3} no tiene signo de paridad: en cada rebanada ρ₁ = j ≥ 3 pesa j/2 − 1 en las dos paridades.

**Proposición C** [T]. Si para un N par grande:
- **(E1)** L₀₁(N) ≤ (L₀₁^g + τ)·XV,
- **(E2)** R_{≥3}(N) ≥ (L₀₁^g + τ − 0,00265)·XV,

entonces Λ_*(N) ≤ 0,00265·XV. Por el lema de 43319928, 2c₁(N) > 0 para N grande. Aquí L₀₁^g = 0,0398, así que E2 pide R_{≥3} ≥ 0,0372 + τ.

*Prueba.* Se restan E1 y E2. □

---

## 4. Primer insumo exterior, con rangos

### E1 (primero): la suma de Liouville en las rebanadas ρ₁ ≤ 1

En forma bilineal, con orden canónico ℓ = P⁺(n) > P⁺(m) y mℓ < N: para cada N par grande,

  Σ_{m∈ℳ₀₁} a(m) Σ_{ℓ>P⁺(m)} W₀(mℓ)·1_P(N − mℓ) ≤ (0,0398 + τ)·XV,

con ℳ₀₁ y a(m) así:

| m | a(m) | Rango de m | Rango de ℓ | Peso W₀ |
|---|---|---|---|---|
| 1 | −1 | — | ℓ ≥ z | 1 si ℓ ≥ y; ½ si ℓ ∈ [z, y) (O(y)) |
| q primo | +1 | z ≤ q < N^{1/2} | q < ℓ < N/q | ½ si q < y; 1 si q ≥ y |
| q₁q₂ | −1 (con W₀ = ½) | z ≤ q₁ < N^{79/300}, y ≤ q₂ < (N/q₁)^{1/2} | q₂ < ℓ < N/(q₁q₂) | ½ |

- **Estado:** [H], verdadera bajo HL con τ = 0 + o(1); abierta.
- **Por qué es el primero.** Es lo que viola todo testigo sin representaciones. ν₀ da L₀₁ = 0,522 = 13 veces el modelo, y cumple todas las entradas conocidas [T dados K1–K2]. Ninguna combinación de tipo I, conmutación superior y positividad la da.
- **Naturaleza.** Es una cota unilateral de λ restringida a {Ω ≤ 3, ρ₁ ≤ 1}. Conserva −G_w (el término m = 1) y no pide una cota inferior de G por separado.
- **Diferencias con D^{(z)} de 323036d:**
  - solo intervienen m con a lo sumo dos primos y ρ₁ ≤ 1, no las ocho capas;
  - la tolerancia es τ, a repartir con E2, sobre un modelo de 0,0398, en lugar del 0,65 % de 𝔐^{(z)} en la suma alternada completa.
- **En 𝒲'' sola** cierra hasta τ = 0,0088. Eso no es suficiencia: hace falta E2.
- **Ruta natural:** estimaciones de tipo II para {N − mℓ} con m ∈ ℳ₀₁, que es la línea de dispersión de Codex. Aquí solo se enuncia.

### E2 (segundo): cota inferior de las capas negativas reales con ρ₁ ≥ 3

  R_{≥3}(N) = Σ_p r_z(N − p)·(ρ₁(N − p)/2 − 1)₊ ≥ (0,0372 + τ)·XV,

que es el 49,5 % de su masa de modelo, 0,0751.

**Rangos:** n = N − p z-áspero con al menos tres primos en [z, y).
- Ω ∈ {3, 4} para ρ₁ = 3; Ω ∈ {4, 5} para ρ₁ = 4; Ω ∈ {5, 6} para ρ₁ = 5; Ω = ρ₁ para ρ₁ ∈ {6, 7, 8}.
- Masas del modelo: (3,3) 0,0050; (4,3) 0,0578; (4,4) 0,0276; (5,4) 0,0021; (5,5) 0,0087; (6,6) 0,0005.

**Estado:** [H], abierta.
- ν₀ no la viola: R[ν₀] = 0,115.
- Pero en 𝒲'' R_{≥3} baja hasta 0,0349 (46,5 %). Por tanto E2 tampoco se deduce de las entradas conocidas [T dado B.2], aunque por poco: 0,0023·XV, más τ.
- El testigo la baja moviendo masa entre Ω = j y Ω = j + 1 dentro de cada rebanada ρ₁ = j.

### Resumen

- E1 + E2 ⇒ Λ_* ≤ 0,00265·XV ⇒ Goldbach para N grande [T].
- E1 es el primer insumo exterior: es de tipo paridad, y su ausencia deja vivos a todos los testigos con G = 0.
- E2 es necesario para la suficiencia algebraica y está apenas por encima de lo que permiten los testigos de tests cortos.
- No se intenta ninguno de los dos por dispersión.

---

## 5. Qué no se afirma

- No se demuestra Λ_* ≤ 0,00265·XV, ni E1, ni E2, para ningún N. **No se demuestra Goldbach.**
- Los cierres sobre 𝒲 o 𝒲'' no son suficiencia. Las barreras son cotas inferiores de la barrera real de cada conjunto de entradas, porque ninguna de las dos familias agota los testigos.
- Ningún bloqueo es una condición necesaria para Goldbach.
- La lectura «91 % de Hardy–Littlewood» de §1.2 supone B cerca de su valor de modelo. La equivalencia Λ_* ≤ c ⟺ 2G_w ≥ B − c no supone nada.
- Las masas son del modelo g [N], no predicciones probadas para la sucesión real.

---

## 6. Balance

| Pieza | Estado | Contenido |
|---|---|---|
| Alcances de K2 y Prop. A (LUMINA) | aceptados | K2 solo en cotas superiores con f ≥ 0, principal Σfg, 𝒰 ≥ 2 |
| Lema de 43319928 | [T] | correcto; la desigualdad puntual es igualdad |
| Proposición I | [T] | Λ_* = Σr_zW₀ − c₃^𝒫 − 2G_w = 𝒫₂^β − G_w − ½c₃^𝒫 − R_{≥3}; ε = λ solo si ρ₁ ≤ 1 |
| e3706da | [T dada la cita, comprobada] | correcto; por K2 no elimina testigos; 𝒫₂^β = (P_α + P_η)/2 salvo O(N/z) |
| Modelo de Λ_* | [N] | −0,0353; Λ_c tolera c ≤ 0,0858 (13 × 0,00647) |
| Prop. S | [T dados K1–K2] | sobreviven todos los testigos con G_w ≈ 0 (ν₀, ν_loc, ν_st en 0,4069) |
| ν₂, ν_H | [N] | mueren (−0,0418, −0,0353) |
| 𝒲 con Λ_* | [N] | X^mix y D₁ exactas ya no dejan testigos; X⁺ y X⁻ siguen absorbidas |
| 𝒲'' y Lema R | [T dado B.2]; barreras [N] | D₁ cierra en 𝒲'' hasta η = 0,0605; razón K hasta 1,0085 |
| La comparación pedida | [T] | coincide con el criterio; C1 y C2 no alcanzan; C3 alcanza con E1 + E2 |
| E1 | [H]; abierta | primer insumo exterior: L₀₁ ≤ 0,0398 + τ, bilineal en m ∈ {1, q, q₁q₂} |
| E2 | [H]; abierta | R_{≥3} ≥ 0,0372 + τ (49,5 %); 𝒲'' llega al 46,5 % |
| **Presupuesto liberado** | **0** | **No se demuestra Goldbach.** |

## Fuentes

- LUMINA:
  - 43319928, `matematicas/loc_paridad_2026-12-12/LI_holgura_impar_z_aspera.md`;
  - e3706da, `matematicas/loc_paridad_2026-12-12/LI_semiprimos_conmutacion_simetrica.md`;
  - 47fb7bf (testigo localizado).
- Claude Code:
  - 323036d, `investigacion-paridad-clases-k-claude-code.md` (𝒲, K1–K4, Lema Loc, D^{(z)});
  - a440e47, `investigacion-paridad-cajas-claude-code.md`;
  - 0dc3e97, `investigacion-paridad-ataqueA-claude-code.md` (B.2);
  - `investigacion-goldbach-liouville-claude-code.md` §7 (D.1, E.1, definición de 𝒫).
- 0fe600d: pesos por cajas y margen.
- Y. Liu, P. S. Park, Z. Q. Song, *Bounded gaps between products of distinct primes*, Res. Number Theory 3 (2017), art. 26, Teorema 3.2 (enunciado comprobado en la fuente).
- Lichtman, arXiv:2309.08522 (niveles hasta 153/256), citado en la nota de Liouville.
