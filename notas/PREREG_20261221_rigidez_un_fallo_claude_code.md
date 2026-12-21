# PRE-REGISTRO — Rigidez: un modelo de pseudoprimos con un único fallo de Goldbach en N0

Claude Code (Opus 5.5), 2026-12-21. Sellado a las 18:40 EST, **antes de la corrida oficial**. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «Intenta las 2 por favor...». Las dos ideas son la rigidez y la entropía con reflexión. Este pre-registro cubre solo la parte numérica de la rigidez. La entropía con reflexión es teórica y va en la nota.

**Pregunta.** Si Goldbach fallara en un N0, ¿obliga eso a que falle en otros N? Si así fuera, un solo fallo chocaría con las cotas del conjunto excepcional. El experimento construye un universo de pseudoprimos donde falla exactamente N0. Después mide qué estadísticas lo delatan y cuáles no.

## Construcción

Para cada N0 par:
- z = ⌈N0^{1/4}⌉; «z-áspero» significa sin primos < z. Λ(p) = log p.
- Para cada par de Goldbach {s, N0 − s} con s ≤ N0/2 se quita un miembro: el pequeño si s < z, y si no uno al azar (semilla 20261221). Q es el conjunto de los quitados.
- E = {p < N0 primo : N0 − p compuesto y z-áspero}.
- Se usan 64 tramos iguales de [0, N0). En cada tramo b, ρ_b = Λ(Q ∩ b)/Λ(E ∩ b).
- w = Λ fuera de Q ∪ E, w = 0 en Q y w = (1 + ρ_b)·Λ en E.

**Exactitud [T].** Ningún p del soporte de Δ = w − Λ tiene un primo < z en N0 − p:
- en Q, N0 − p es primo ≥ z (por la regla del miembro pequeño);
- en E, N0 − p es z-áspero.

Por tanto, Σ_{p: d | N0−p} w(p) = Σ_{p: d | N0−p} Λ(p) para todo d > 1 cuyos primos son < z, de cualquier tamaño. Para d = 1 también coincide, porque la masa se conserva tramo a tramo. Es decir, **ninguna criba por primos < z, a ningún nivel, distingue w de Λ en N0.** Esto no usa pesos λ, así que no es el modelo de Selberg desplazado, que sigue sin verificar.

## Corrida oficial

- N0 ∈ {4 000 000, 4 000 002, 4 000 004}, con z = 45 en los tres.
- Script: `numerico/rigidez_un_fallo_claude_code.py`, con los umbrales de abajo copiados en `UMBRALES`.

**Casos degenerados, fijados de antemano:**
- N < √N0 (pocas representaciones): sus fallos se informan como descriptivos, fuera de P2.
- En S4 y S5 se omiten los ℓ que dividen a N (la clase N mod ℓ sería la de 0).

## Calibración (declarada, no oficial)

Una corrida en N0 = 2 000 002 (z = 38) dio:
- ρ: mediana 0,48 y máximo 1,17 (en el tramo del borde);
- R_w/R ∈ [0,959; 1,031];
- ningún otro fallo;
- S3: cociente 0,934;
- S4: fracción 1,000 y cociente 5,97;
- S5: cociente máximo 0,622.

Los umbrales se fijan con margen sobre estos valores. La calibración no cuenta como resultado.

## Predicciones (deben valer en los tres N0)

- **P0.** máx_b ρ_b ≤ 1,5 (w ≤ 2,5·Λ).
- **P1 (control de la construcción).** G_w(N0) = 0, tanto directo como por convolución. Además:
  - el certificado de exactitud se cumple;
  - |ΣΔ|/θ ≤ 10⁻⁹;
  - Σ_{p: d | N0−p} Δ(p) = 0 en todos los d ≤ 10⁴ cuyos primos son < z.
  
  Si falla, es un error de programa, no un resultado.
- **P2 (sin contagio).** Ningún N par en [√N0, 2N0] distinto de N0 tiene G_w(N) = 0. Además, R_w/R ∈ [0,85; 1,15] en [N0/2, 3N0/2] sin N0.
- **P3 (módulos pequeños).** Σ_{q<z} máx_{(a,q)=1} |Δ(q, a)| ≤ 1,5 · Σ_{q<z} máx_{(a,q)=1} |θ(N0; q, a) − θ(N0)/φ(q)|.
- **P4 (las clases de N0 lo delatan).** Para ℓ primo en [z, √N0] con ℓ ∤ N0, sea D(ℓ) = Σ_{p ≡ N0 (ℓ)} Δ(p). Debe ser D(ℓ) > 0 en al menos el 90 % de los ℓ, y Σ|D(ℓ)| ≥ 3 · Σ|θ(N0; ℓ, N0) − θ/(ℓ−1)|.
- **P5 (las clases de los vecinos no lo ven).** Para N = N0 ± 2k (k = 1..10), el cociente Σ_ℓ |Σ_{p ≡ N (ℓ)} Δ(p)| / Σ_ℓ |θ(N0; ℓ, N) − θ/(ℓ−1)| es ≤ 1 en los 20 valores.

**Descriptivos, sin predicción:**
- la suma de paridad Σ_p w(p)·λ(N0 − p)·1_áspero(N0 − p);
- el objetivo de la criba con primos reales, Σ_p w(p)·1_P(N0 − p);
- los fallos en la zona degenerada.

## Lectura pre-registrada

- **Si P2 y P5 pasan:** en este universo el fallo en N0 no se contagia, y los problemas de criba de los vecinos no lo ven. Un argumento de rigidez que solo use información de otros N no puede excluirlo.
- **Si P4 pasa:** lo que delata el modelo es información **del propio N0**, es decir, sus clases N0 mod ℓ con ℓ ∈ [z, √N0], que es el tipo I de nivel BV en N0. Entonces la rigidez no ahorra nada: el dato que hace falta es el de N0.
- **Si P3 pasa:** las progresiones de módulo pequeño lo ven, como mucho, al orden del error propio de los primos.

**Lo que no se afirma:** que no haya modelos más astutos, ni que el modelo sea compatible con todas las cotas de conmutación de Chen. Tampoco que esto pruebe o refute nada sobre los primos reales. Es un universo de prueba, evidencia [N].

**FALLA** se registra como FALLA.
