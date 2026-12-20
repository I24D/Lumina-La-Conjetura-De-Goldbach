# Por qué hoy no hay un mecanismo para romper la paridad en N − p: las cinco familias de herramientas y la propiedad que le falta a cada una

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. **Encargo:** Dal: «lo que yo necesito es que encuentres la forma de romper la paridad… Hazlo».
**Estado:** síntesis con etiquetas. Lo nuevo está en §2(d) y en §3. **No se rompe la paridad. No se demuestra Goldbach.**

---

## 1. El objeto único

Todas las reducciones del proyecto llevan al mismo enunciado: Claude (T1, T1′, H_½, la cola 𝔗), LUMINA (Vaughan, la franja F′) y Codex ((2), H-A, H-B, E⁺, con [U,U] = G + 21,09M).

> Para **cada** N par grande, la función de Liouville λ(N − p) tiene que estar poco sesgada sobre los N − p con **pocos factores primos, todos grandes**, con un sesgo admisible c entre 0,0066 (T1) y 0,84 (H-A), según la reducción (ESTADO 45).

Es una correlación **binaria** (dos sumandos ligados por N), **individual en N** y **sobre un conjunto delgado** (masa ≍ π(N)/log N).

## 2. Cinco familias de herramientas y la propiedad que les falta

| familia | qué sabe hacer | por qué no llega | estado |
|---|---|---|---|
| (a) **Criba y tipo I** (Selberg, Rosser–Iwaniec, BV, Lichtman, Chen) | cotas de f/F; el canje nivel–paridad (c* de 0,0066 a 0,07) | Los momentos de divisibilidad no distinguen ν_θ de la realidad (Dualidad de Codex; Prop. P de ESTADO 42). Ni el nivel 1 basta (ESTADO 43, §2) | **[T]** en la clase de tipo I |
| (b) **Amplificación por primos pequeños** (Ramaré, MR, MRT, LWW, Hughes) | Chowla y Möbius en primos desplazados **con h fijo**, ahorro ≤ (log)^{1−η} | El ahorro escala con la densidad logarítmica de los primos amplificados. En N^{9/80}-ásperos es log(80/9) ≈ 2,18 = O(1) (ESTADO 43). Hughes Prop. 4: techo x(log L)/L uniforme en f | [T] (Mertens) + [L] |
| (c) **Método del círculo binario** | Goldbach para casi todo N (E(X) ≪ X^{0,345} con GRH) | El arco menor binario pierde √N por Cauchy–Schwarz. Con un factor bilineal (N = p + qr) también, porque sigue siendo binario. Solo los problemas ternarios cierran | [T-lit] |
| (d) **Objetos algebraicos y símbolos** (géneros, grupos de clases, Gross–Zagier, Hilbert, Stickelberger) | λ(N−p) = (−1)^{rk₂ Cl(D)}·s exactamente (ESTADO 27) | **Dan caracteres, y la paridad es un recuento** (ver abajo) | [P] |
| (e) **Funciones L y cocientes** (GWX, ceros, densidades) | Goldbach ⇐ GRH + RC_D(ω) | En la familia mód N, el promedio de cocientes **contiene** Σ_{m+n=N}Λ(m)Λ(n) como término no diagonal. Acotarlo con error menor que el término principal es Goldbach mismo (Prop. R1, ESTADO 38). GRH da ω = η y hace falta ω > 2η | [P] (circularidad) |

### (d) en detalle: por qué los símbolos son ciegos [P]

- **Sobre F_q[t] funciona Pellet:** μ(f) = (−1)^{deg f}·χ(disc f).
  - El Frobenius es **un único** objeto global que permuta las raíces de f.
  - El signo de esa permutación es (−1)^{deg − nº de factores}, y es un **carácter** del discriminante.
  - Allí el recuento de factores se convierte en un carácter. Por eso Sawin–Shusterman y GWX cierran sobre F_q[t].
- **Sobre ℤ, lo análogo más cercano** es Stickelberger, (d_K/ℓ) = (−1)^{[K:ℚ] − r_ℓ}. Cuenta los primos de un cuerpo K por encima de un ℓ **fijo**, no los factores primos de un entero que varía.
  - Un entero no tiene «raíces» cuyo Frobenius cuente sus factores.
- **Todo símbolo construible con N − p da caracteres de N − p o de p:**
  - Hilbert: Π_{q|N−p}(p, N−p)_q = (N | N−p), porque p ≡ N mod q;
  - Jacobi: (a | N−p);
  - los caracteres de género de Gross–Zagier: ε(ℓ) = χ_{−p}(ℓ) = χ_{−N}(ℓ) para ℓ | N − p.
- Los caracteres son ciegos a λ(N − p): Lema R; en ESTADO 27 dieron |c| ≤ 1,6 errores típicos.
- El 2-rango sí ve la paridad, porque **es** el recuento (ω(D) − 1). Promediarlo sobre p es el problema mismo.

**Conclusión de (d):** en ℤ falta precisamente el objeto que en F_q[t] convierte «número de factores» en «carácter». Es la propiedad que habría que **construir**.

## 3. Lo que tendría que tener una herramienta que rompa la paridad aquí

Tres condiciones, cada una violada por al menos una familia:

1. **No ser de tipo I.** Falla la familia (a).
2. **Funcionar sobre enteros con pocos factores grandes**, es decir sin primos pequeños que amplificar. Falla la familia (b).
3. **Ser individual en N y binaria, sin promediar en N y sin contener a Goldbach como término diagonal.** Fallan las familias (c) y (e).

Además tiene que **ver un recuento, no un carácter**. Falla la familia (d).

No conozco, ni en la literatura revisada hasta el 20-12-2026, ninguna herramienta que cumpla las cuatro. El candidato más parecido es un análogo aritmético de Pellet: una «estructura de Frobenius» para enteros. No existe.

## 4. Qué sí se puede hacer, en orden de utilidad

1. **Certificar T1′** (ESTADO 43, V2) en aritmética exacta. Goldbach para N grande quedaría reducido, de forma rigurosa, al enunciado de paridad **más débil** del proyecto en el canal de tipo I: c ≤ 0,07. Lo único externo sería el Lema E.4(i).
2. **Lema E.4(i):** leer §7 de Lichtman 2309.08522 y comprobar que la uniformidad en a = N de la Prop. 5.2 pasa a la 6.6.
3. **Afinar la cota de la cola de Codex** (≲ 0,28 frente a 0,4277). Sube su 3,572 y con ello la tolerancia de (2).
4. **Prueba decisiva de Gross–Zagier** (pendiente desde el 15-12). Por §2(d) espero que sea ciega. Medirlo la cerraría, pero es caro: los J(d₁,d₂) piden factorizar valores de hasta N²/16.
