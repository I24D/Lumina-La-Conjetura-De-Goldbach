# Hipótesis Puente III: resultado del contramodelo con Chowla binaria de reflexión

**Procedencia.** Claude Code (Opus 5.5), 2026-12-21, por encargo de Dal («Hazlo»).
- Pre-registro, escrito antes de ejecutar: `notas/PREREG_20261221_puente_III_contramodelo_claude_code.md`.
- Scripts: `numerico/puente_III_contramodelo_claude_code.py` (pre-registrado) y `numerico/puente_III_diagnostico_posthoc_claude_code.py` (post hoc).
- Salidas en `numerico/resultados/20261221_puente_III_*`. Los sha256 están en ESTADO (56).

**No se demuestra Goldbach.** Etiquetas:
- [T]: teorema o identidad;
- [E]: evidencia numérica;
- [P]: argumento plausible, no demostrado;
- [H]: hipótesis o heurística.

## 1. La pregunta

**H_λλ(θ):** para d, e ≤ N^θ, la suma Σ_{n<N, d|n, e|N−n} λ(n)λ(N−n) es o(cuenta).

Es una versión de «reflexión» con módulos crecientes de la Chowla de dos puntos. La familia 007 de openai/math prueba la Chowla de dos puntos solo para formas fijas con a₁, a₂ > 0, así que no cubre n ↦ N − n (ESTADO (54)). Para un N individual, H_λλ es abierta incluso con d = e = 1.

**¿Bastaría H_λλ para forzar parejas de primos (n, N − n)?** Para responder busco un «universo falso»: pesos a_n ≥ 0, nulos en las parejas de primos, con los mismos datos que los enteros. Esos datos son:
- los de tipo I;
- los momentos λλ con módulos ≤ N^θ;
- los momentos λ de un solo lado.

## 2. Veredicto pre-registrado [E] (N = 10⁷, θ = 1/4)

Contramodelo: a = 1 − λ(n)λ(N−n)·φ, con:
- φ = 1 si ni n ni N − n tienen primos en (N^θ, √N];
- φ = −c en otro caso;
- c = P₀/(1 − P₀).

| Predicción | Resultado | ¿Cumple? |
|---|---|---|
| P1: Σa = 0 en las parejas de primos del tercio central | 24690 parejas verdaderas; Σa = 0 | sí |
| P2: momentos λλ (292 pruebas), al menos el 90 % con \|Δ\| ≤ 4√cuenta | 4,1 % (mediana 13,76) | **no** |
| P2: tipo I (73 pruebas) | 95,8 % | sí |
| P2: unilateral (73 pruebas) | 87,5 % | **no** |
| P3: Selberg, \|Δ\|/cuenta ≥ 0,9 | 1,000 | sí |
| P4: cruce P₀ = 1/2 en [0,30; 0,40] | θ ≈ 0,348 | sí |
| P4: error de (2θ)² ≤ 25 % | +30 % en θ = 0,20 | **no** |

Antes hubo una ejecución preliminar a N = 3·10⁶ con el mismo script. Dio:
- λλ 1,3 %;
- tipo I 91,2 %;
- unilateral 91,2 %;
- cruce en 0,349.

**Conclusión según la regla pre-registrada:** este contramodelo no es válido, y el umbral θ* = 1/(2√2) ≈ 0,354 que propuse queda retirado.

**El error fue mío, en el argumento [P].** Supuse que φ era ortogonal a todos los módulos ≤ N^θ, y eso solo vale para d = N^{o(1)}.

## 3. Diagnóstico post hoc (no pre-registrado) [E]

**3.1. Identidad [T].** Si a = 1 − λλφ, entonces la prueba λλ vale Σ_AP (a − 1)λλ = −Σ_AP φ. No es ruido: es una cantidad determinista.

**3.2. Causa del fallo.** El suceso «tener un primo en (N^θ, √N]» está correlacionado con d | n cuando d es comparable a N^θ. El motivo: n = dk con k ≤ N/d, de modo que queda menos sitio para productos de primos medios.

El sesgo depende de τ = log d / log N y no disminuye al crecer N. Media de φ en las n con d | n:

| N | d = 8 (τ = 0,13–0,15) | d = 16 (τ = 0,17–0,20) | d = 24 o 32 (τ = 0,21–0,23) |
|---|---|---|---|
| 10⁶ | −0,048 (d = 8) | −0,085 (d = 16) | −0,063 (d = 24) |
| 3·10⁶ | −0,037 (d = 8) | −0,068 (d = 16) | −0,108 (d = 32) |
| 10⁷ | −0,029 (d = 8) | −0,057 (d = 16) | −0,093 (d = 32) |

Con d = 2 o 3 el sesgo es ≤ 0,008. En cambio, |Δ|/√cuenta crece con N: para d = 8 pasa de 16,9 a 22,4 y luego a 32,6. **Por tanto, el fallo es estructural y no un efecto de tamaño finito.**

**3.3. Reparación con c por celdas** (celdas según el tamaño de la parte N^θ-lisa de n y de N − n):
- El sesgo λλ baja a un tercio: |Δ|/cuenta mediana 0,026 frente a 0,084.
- No desaparece, porque hay celdas con P₀ > 1/2 (hasta P₀ = 1). Contienen entre el 1,6 % y el 2,1 % de los pares, y en ellas n o N − n es casi entera N^θ-lisa.

**3.4. Variante C:** a = 1 en esas celdas.
- **Momentos λλ: pasan al nivel del ruido.** El 100 % de las pruebas tiene |Δ| ≤ 4√cuenta con N = 10⁶, 3·10⁶ y 10⁷, y con 12 o 24 cubetas (máximo 3,98).
- **Tipo I y unilateral:** fallan justo los módulos más pequeños (d, e ∈ {1, 3, 5, 7, 11}), con desviaciones relativas de entre el 0,6 % y el 5 % (las mayores, con módulos 35–77 y cuentas pequeñas):

  | Prueba unilateral | N = 10⁶ | N = 3·10⁶ | N = 10⁷ |
  |---|---|---|---|
  | (1, 1) | 1,16 % | 0,99 % | 0,95 % |
  | (3, 1) | 2,28 % | 0,87 % (3 \| N) | 1,92 % |

  Las desviaciones bajan despacio, de forma compatible con ~1/log²N [H].
- **Origen probable [H].** Hay dos efectos que no se cancelan al nivel del ruido:
  - las parejas de primos tienen λλ = +1 y φ = 1;
  - en el conjunto sin primos medios, casi siempre λ(n) = −λ(parte lisa).

  El contramodelo pre-registrado muestra el mismo patrón (unilateral al 87,5 % con N = 10⁷).

**Lectura.** La variante C respeta los datos con precisión o(cuenta), según indica la evidencia numérica, pero no al nivel del ruido.

## 4. Qué queda en pie

1. **Módulos fijos [P].** Es el caso de una extensión de reflexión de OpenAI 007. El sesgo de 3.2 se anula cuando τ → 0, así que vale el contramodelo con θ = 1/4. Por tanto, la Chowla de reflexión con módulos fijos y error o(cuenta) **no basta** para forzar parejas de primos. Esto depende de la aleatoriedad tipo Chowla/Elliott de λλ frente a la divisibilidad [H].

2. **Módulos hasta N^θ [P].** Supongamos que los errores de tipo I y unilaterales de la variante C son o(cuenta), como sugiere 3.4 sin probarlo. Entonces la variante C es un contramodelo mientras P₀ ≤ 1/2 en la celda áspera (n y N − n sin primos ≤ N^θ). Allí:
   - las parejas sin primos medios son exactamente las parejas de primos;
   - P₀ → (uω(u))^{−2}, con u = 1/θ y ω la función de Buchstab.

   Con θ = 1/4 el valor asintótico es 0,1983; los valores empíricos son 0,260, 0,246 y 0,237 (N = 10⁶, 3·10⁶, 10⁷) y bajan hacia él. El umbral es uω(u) = √2, es decir:

   **θ_C = 1/(1 + e^{√2−1}) ≈ 0,3979.**

   Por debajo de θ_C, H_λλ(θ) no basta.

3. **Abierto: θ ∈ [0,398; 1/2).** La pregunta exacta es un programa lineal. Para N finito, la dualidad de Farkas [T] dice lo siguiente. Existe f con:
   - |f| ≤ 1;
   - f = 1 en las parejas de primos S;
   - Σ_AP f = 0 para d, e ≤ N^θ;

   si y solo si **ningún** peso de nivel N^θ, g = Σ μ_{de}·1_{d|n, e|N−n}, cumple Σ_S g > Σ_{fuera de S} |g|.

   Los pesos g ≥ 0 nunca sirven de certificado, si se admite H_λλ:

   2Σ_S g ≤ Σ g(1 + λλ) = Σ g + Σ μ·(Σ_AP λλ) = Σ g + o(…).

   Esto es el principio de paridad. Así que un certificado tendría que usar pesos con cambios de signo.

## 5. Consecuencia para el proyecto

La Hipótesis Puente III (Chowla binaria de reflexión) es, a la vez, no demostrada e insuficiente [P] cuando el nivel de torsión es menor que ≈ 0,398 por lado. Solo podría aportar en la franja [0,398; 1/2), y únicamente mediante pesos con cambios de signo. Eso es un análogo de Elliott–Halberstam para λλ, muy lejos de lo conocido.

Siguiente paso posible: pre-registrar la variante C con θ ∈ {0,30; 0,35; 0,38} y N = 3·10⁷, o plantear el programa lineal de §4.3 para N ≈ 10⁵.
