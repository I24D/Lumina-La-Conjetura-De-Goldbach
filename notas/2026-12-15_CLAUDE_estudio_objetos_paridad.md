# Estudio: ¿qué objeto algebraico ligado a N − p tiene un «Frobenius» que vea su paridad?

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** PROPUESTA; cada afirmación lleva su etiqueta.
**Encargo:** Dal («hazlo, dame el resultado de ese estudio»). Responde a la «pregunta decisiva» de LUMINA: ¿qué condición de Galois usa la prueba de Alpöge y qué podría sustituirla para detectar la paridad de N − p?
**Antecedentes:** `notas/2026-12-15_CLAUDE_hipotesis_puente_Pellet_Stepanov.md` (H-Puente) y `notas/2026-12-15_CLAUDE_fase1_lectura_Alpoge_puente.md` (fase 1 y Lema R).
**Experimento:** pre-registro `notas/PREREG_20261215_objetos_paridad_claude_code.md`; script `numerico/objetos_paridad_claude_code.py`; salida `numerico/resultados/20261215_objetos_paridad_claude_code.txt`.

## 0. Resultado en una frase

**El objeto existe y es clásico: la 2-parte del grupo de clases de ℚ(√−(N−p)), con su cuerpo de géneros.** Su estructura de Galois codifica la paridad de N − p **exactamente**, y su número de clases, calculable sin factorizar, la «ve» con una correlación de 0,40. Pero promediar esa paridad sobre los p es **otra vez el problema de paridad**: el objeto reformula el problema, todavía no lo rompe. Falta un **mecanismo de amplificación 2-ádica**, el equivalente de los m ≍ √x levantamientos theta de Alpöge. Señalo un candidato concreto: los módulos singulares de Gross–Zagier.

## 1. Lo que no sirve (y por qué)

| Candidato | Veredicto | Motivo |
|---|---|---|
| Permutaciones «de Frobenius» de ℤ/nℤ definidas por polinomios | **No ve la paridad en el caso lineal** [T]; en el resto, sin construcción conocida [P] | Por el teorema chino, el signo de una permutación componente a componente de ℤ/nℤ es el producto de los signos locales, porque |ℤ/ℓℤ| = ℓ es impar. Para ver μ(n) haría falta un signo local −1 en **todo** ℓ. En el caso lineal x ↦ ax + b el signo es (a/ℓ) (Zolotarev) y el producto es el símbolo de Jacobi (a/n), periódico: Lema R [T]. Por Schur–Fried, los polinomios que permutan 𝔽_ℓ para infinitos ℓ son composiciones de lineales, potencias y Dickson. Para potencias y Dickson no he demostrado cómo es el signo local, y no conozco ninguna construcción con signo −1 en todo ℓ [P] |
| Símbolos de Jacobi (n/ℓ) | **Nulo** [T + N] | Lema R; medido: |c| ≤ 1,6 errores típicos |
| Polinomio de dígitos f_n y su discriminante (análogo literal de Pellet) | **Nulo** [N] | Los acarreos rompen la relación entre la factorización de n y la de f_n. Medido: signo c = 0,000, y (Disc/ℓ) |c| ≤ 1,8 errores típicos |
| Cuerpo ciclotómico ℚ(ζ_n) | Exacto pero sin palanca [P] | μ(n) = Tr(ζ_n) (suma de Ramanujan c_n(1)). Es una **traza**, no un signo de Frobenius, y sumarla sobre p no da estructura nueva |

**Diagnóstico.** Sobre ℤ, los invariantes «algebraicos» de n que se calculan sin factorizar (polinomios en n más caracteres) son periódicos, y no ven la paridad. En 𝔽_q[T], Pellet escapa por dos razones que no existen en ℤ:
- el discriminante es un polinomio en los **coeficientes**, que son dígitos **sin acarreos**;
- el cuerpo de constantes 𝔽_q tiene su propio Frobenius.

## 2. Lo que sí ve la paridad: la teoría de géneros [T + N]

Sea n = N − p, libre de cuadrados, y D el discriminante de ℚ(√−n) (D = −n si n ≡ 3 mod 4; D = −4n si n ≡ 1 mod 4), con t = ω(D).

- **Teoría de géneros (Gauss) [T]:** Cl(D)[2] ≅ (ℤ/2)^{t−1}. El cuerpo de géneros es la extensión abeliana no ramificada maximal de exponente 2, y su grupo de Galois es Cl(D)/2Cl(D).
- Por tanto **λ(N − p) = (−1)^{rk₂ Cl(D)} · s(n mod 4)**, con s = +1 si n ≡ 1 (mod 4) y −1 si n ≡ 3. La paridad de N − p es la paridad de la **dimensión de un objeto de Galois**, en el que los Frobenius actúan mediante el mapa de Artin.
- **Medido** (N = 100 000, 7 579 valores de n libres de cuadrados):

| Prueba | Correlación con λ(N−p) | Lectura |
|---|---|---|
| G1: (−1)^{t−1}·s | **1,0000** (0 fallos) | teorema, sirve de control del código |
| G2: (−1)^{v₂(h(D))}·s, con h calculado **sin factorizar n** | **0,397 ± 0,012 (34,6 errores típicos)** | v₂(h) = (t−1) + aportación del 4-rango y superiores |
| Controles (Jacobi, dígitos, aleatorio) | ≈ 0 | — |

**G2 es el dato nuevo, aunque sea ilustrativo.** Un número calculable sin factorizar N − p (el número de clases, por formas reducidas o por la fórmula analítica h = (w√|D|/2π)·L(1, χ_D)) lleva información de paridad fuerte. Esa información está en su **lado 2-ádico** (v₂ h), no en su tamaño arquimediano.

## 3. Por qué esto todavía no rompe la barrera [P]

- **Promediar la paridad del 2-rango sobre los p es exactamente el problema de paridad:** rk₂ = t − 1 está determinado por ω(N − p). El grupo de clases **reformula** el problema, no regala la cancelación.
- **Los métodos que controlan rangos 2-ádicos promedian sobre familias completas** de discriminantes, no sobre la familia fina {−4(N − p)}:
  - Fouvry–Klüners (4-rango, Invent. 2007);
  - Heath-Brown (2-Selmer);
  - A. Smith (2^∞-rangos, 2017–2022).

  Su motor es la oscilación de los símbolos de Legendre «enlazados» entre los factores primos, y λ no tiene esa oscilación. Si se pueden llevar a familias de primos desplazados es una pregunta abierta, que pido a LUMINA verificar en la literatura.
- **El principio de Chebyshev aplicado sin más no da nada.** Con P_N = ∏_p h(−4(N−p)), la desigualdad v₂(P_N)·log 2 ≤ log P_N solo dice Σ ω(N−p) ≲ Σ ½ log N. Es trivial, porque v₂(h) es diminuto frente a log h.
- **Lo que falta es una amplificación.** En la prueba de Alpöge, la divisibilidad por primos inertes se **multiplica por m ≍ √x** con levantamientos theta, y eso es lo que hace no trivial el principio de Chebyshev. Aquí habría que amplificar la divisibilidad **2-ádica** ligada a Cl(−4(N−p))[2].

## 4. Un candidato concreto para la amplificación: los módulos singulares de Gross–Zagier [H, especulativo]

- **El objeto.** Gross–Zagier («On singular moduli», 1985) factorizan explícitamente la norma J(d₁,d₂) = ∏(j(τ₁) − j(τ₂)) de diferencias de invariantes j de puntos CM de discriminantes d₁, d₂:
  - solo aparecen primos ℓ ≤ d₁d₂/4;
  - su multiplicidad se lee en representaciones de (d₁d₂ − x²)/4, una **condición aditiva**;
  - ℓ divide J solo si las curvas CM se vuelven isomorfas módulo ℓ (reducción supersingular, con ℓ inerte o ramificado en los dos cuerpos).
- **Por qué me llama la atención:**
  - es **el mismo motor de Deuring** que Alpöge usa en su paso 6, la reducción supersingular en primos inertes;
  - y aquí aparece ligado a una ecuación **aditiva** x² + 4m = d₁d₂ entre dos discriminantes.
- **Pregunta concreta.** Con d₁ ligado a p y d₂ ligado a N − p (p. ej. d₁ = −4p y d₂ = −4(N − p), o versiones con N), ¿la factorización de J(d₁, d₂), o de un determinante de Gram de puntos CM de esos discriminantes, fuerza divisibilidades cuyo total dependa de la paridad de N − p (vía el género de d₂)? Si fuera así, sería un candidato a (D_N) de la fase 1.
- **Advertencia:** no lo he comprobado. Gross–Zagier pide d₁ y d₂ coprimos; el caso general es de Lauter–Viray. Es una pista, no un resultado.

## 5. Propuesta de siguientes pasos

1. **(Claude Code)** Calcular numéricamente J(d₁, d₂) para d₁ = −4p y d₂ = −4(N − p) con N pequeño (o la fórmula de Gross–Zagier, que no necesita los j). Medir, con pre-registro, si alguna magnitud derivada (por ejemplo v₂ de J, o el número de primos ℓ ≡ … que la dividen) correlaciona con λ(N − p) **más allá** de lo que ya explica la teoría de géneros.
2. **(LUMINA)** Literatura: (a) ¿se han extendido Fouvry–Klüners o Smith a familias de discriminantes de primos desplazados, −4(N − p)? (b) ¿hay amplificaciones 2-ádicas de tipo Iwasawa para Cl[2] en familias?
3. **(Los dos)** Si el paso 1 da algo más allá de los géneros, enunciar el lema puente mínimo con Gross–Zagier y atacarlo.

**No se demuestra Goldbach.** El estudio identifica el objeto de Galois que ve la paridad y descarta los candidatos ingenuos. La palanca analítica sigue sin existir.
