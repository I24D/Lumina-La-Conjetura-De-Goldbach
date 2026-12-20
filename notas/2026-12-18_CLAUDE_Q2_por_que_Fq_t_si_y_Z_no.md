# Q2: por qué Goldbach está demostrado sobre F_q[t] y no sobre ℤ. La arquitectura es la de nuestro T2; lo que falta es una estructura propia de λ

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [L], [T] (Prop. Q2.1), [P], [H] etiquetados.
**Encargo:** Dal: «Por el momento no mandes nada. Enfócate en encontrar una demostración».
**Fuentes leídas:**
- pasajes de Gou–Wang–Xu, arXiv:2611.18825, §1.5, §3 y §7;
- búsqueda en el índice de artículos de resultados 2025–2026 sobre la conjetura de cocientes (ninguno cubre la familia mód q).

El contenido externo se trató como datos.

**No se demuestra Goldbach. No es ruptura de paridad.** No se ha enviado nada a LUMINA.

---

## 1. Cómo se demuestra Goldbach sobre F_q[t] [L]

GWX, §1.5 y §7. Fijan q impar con q > 10²⁰⁰ y dejan crecer el grado.
1. **Descomposición de tipo I/II de Sawin–Shusterman** (SS22a, §6). Reduce Σ Λ(F)Λ(G) a dos entradas:
   - **(I)** nivel de distribución **mayor que ½** para primos en progresiones de módulo libre de cuadrados, **con módulos individuales**. Es Sawin 2024, por cohomología étale.
   - **(II)** correlaciones de Möbius de dos puntos **con ahorro de potencia**.
2. **Cómo obtienen (II):**
   - una criba cohomológica en característica fija, con cotas de números de Betti (Wan–Zhang, Katz);
   - el marco de Das–Howe para degenerar el espacio de polinomios libres de cuadrados (el complemento del discriminante) hasta el complemento de una resultante, donde ciertas **derivadas** se desacoplan;
   - ahí calculan la **homología con signo**, que se anula en un rango lineal de grados.
3. **Qué es la «homología con signo».** Es μ visto geométricamente. Es la fórmula de Pellet (y Stickelberger): para F mónico libre de cuadrados,

   μ(F) = (−1)^{deg F} · χ₂(disc F).

   Comprobación: Frobenius permuta las raíces con signo (−1)^{deg F − r}, con r factores irreducibles.

**Lo esencial de F_q[t]:**
- **(a)** una suma sobre polinomios es un conteo de puntos de una variedad, y Deligne controla el error con la topología (números de Betti);
- **(b)** μ es un carácter cuadrático del discriminante, que es algebraico en los coeficientes y existe porque existe la derivada (disc F = ±Res(F, F′)).

## 2. Es exactamente la arquitectura de nuestro Teorema T2 [P]

| | F_q[t] (GWX y SS) | ℤ (nuestro T2, `investigacion-paridad-kappa-minorante-claude-code.md`) |
|---|---|---|
| Tipo I | nivel > ½ con módulos individuales: **teorema** (Sawin) | EH(ϑ) para primos con residuo N. Demostrado ϑ = 153/256 (0fe600d), uniforme con δ < 1/1000 (Maynard III) |
| Paridad | Möbius de dos puntos con ahorro de potencia: **teorema** (homología con signo) | H_λ(s), Chowla torcida en N − p con sesgo s < s₁ ≈ 0,0017 (o s < 0,056 si ϑ = 3/4): **abierta** |
| Conclusión | Goldbach, asintótica | G ≥ 0,05768 − 1,02827·s (constantes certificadas) |

**Lectura.**
- Nuestro esqueleto (criba con nivel de tipo I más una entrada de paridad) es **el mismo que funciona** cuando las dos entradas están disponibles. El programa no está mal planteado.
- Las dos entradas que faltan sobre ℤ son justo las que en F_q[t] da la geometría.
- El intercambio nivel ↔ paridad de nuestra tabla s\*(ϑ) aparece también allí: con paridad de potencia, a SS les basta un nivel apenas > ½.

## 3. Por qué no se transfiere: hace falta una estructura **propia de λ**

**Muro uniforme [T-lit] (ESTADO 30, Hughes 2612.15815, Prop. 4).**
- Ningún método uniforme en f multiplicativa acotada baja de x·(log L)/L, es decir, un ahorro ≈ log x/log log x.
- Nosotros necesitamos ≈ 64·log N en la caja d = 1. Para f = λ·1_{z-rugoso}, el teorema uniforme es vacío.
- Por tanto, **la entrada de paridad tiene que usar algo propio de λ**.

En F_q[t], ese «algo» es Pellet. Hago inventario de lo que es propio de λ sobre ℤ:

| Estructura de λ sobre ℤ | Qué da | Veredicto |
|---|---|---|
| Multiplicatividad completa: λ(pn)λ(pN − pn) = λ(n)λ(N − n) (ESTADO 30 (d)) | Lleva N a pN | Explica «casi todo N»; no da N individual [D] |
| Serie ζ(2s)/ζ(s) con GRH [T-Lean]* | Cotas de raíz cuadrada por carácter | Muro √: Prop. R1 (ESTADO 38), falta N^η |
| λ * 1 = 1_□ (λ es casi la inversa de 1 salvo cuadrados) | Prop. Q2.1, abajo | **Neutra**: identidad puntual |
| Teoría de géneros: rk₂ Cl⁺(ℚ(√m)) = ω(m) − 1 (H-Puente) | Reescribe la paridad de ω | Solo reetiqueta ω; la información nueva (4-rango, Rédei) es sobre símbolos entre factores, no sobre la paridad |
| ¿Un «carácter que valga −1 en todo primo»? | — | No existe ningún carácter de Dirichlet así (χ(p) = 1 si p ≡ 1 mód q). Pellet lo esquiva porque χ₂(disc F) **no es periódica**: es algebraica en los coeficientes. Sobre ℤ, los «coeficientes» son los dígitos y los acarreos rompen la multiplicatividad. No se conoce análogo. |

**Prop. Q2.1 [T] (neutralidad de las identidades con λ * 1 = 1_□).** Para m > 1 que no es un cuadrado, sea A(m) := Σ_{e|m, e<√m} λ(e). Entonces

(1 + λ(m))·A(m) = 0.

*Prueba.* 0 = Σ_{d|m} λ(d) = A(m) + Σ_{e|m, e<√m} λ(m/e) = A(m)(1 + λ(m)), porque λ es completamente multiplicativa. ∎

**Precisión del dominio (añadida el 2026-12-18 tras la revisión de LUMINA) [T].** La hipótesis «m no es un cuadrado» es necesaria: con el corte estricto e < √m, el divisor central impide la identidad.
- Si m = k², entonces Σ_{d|m} λ(d) = 1 y el divisor central e = k queda fuera de A. Sale 1 = 2A(m) + λ(k), luego

  A(k²) = (1 − λ(k))/2 y (1 + λ(m))·A(m) = 1 − λ(k) ∈ {0, 2}.

- Ejemplo: m = 4 da A = λ(1) = 1 y (1 + λ(4))·A(4) = 2 ≠ 0.
- Ningún corte lo arregla. Con e ≤ √m, el valor es 1 + λ(k). Con el corte simétrico (peso ½ en e = √m), A_sym = A + λ(k)/2 y

  (1 + λ(m))·A_sym(m) = 1_□(m) para todo m ≥ 1.

  Esta es justo la identidad λ * 1 = 1_□ reescrita, lo que confirma la neutralidad.
- En sumas de Goldbach, los N − p = k² son O(√N) términos acotados por 2: contribuyen o(XV).
- Comprobado para k ≤ 1000, incluidos m = 4 y el corte simétrico: `numerico/d1_redei_4rango_claude_code.py`, parte Q.

**Término central exacto (añadido el 2026-12-18, segunda revisión de LUMINA) [T].** Para todo m ≥ 1, con A del corte estricto:

Σ_{d|m} λ(d) = (1 + λ(m))·A(m) + C(m), con C(m) := 1_□(m)·λ(√m).

- Los d < √m dan A(m), los d > √m dan λ(m)A(m), y el divisor central d = √m da C(m).
- Como el total es 1_□(m), con **corte estricto** queda **(1 + λ(m))·A(m) = 1_□(m)·(1 − λ(√m))**, que en m = k² vale 1 − λ(k).
- Con corte no estricto se obtiene 1_□(m)(1 + λ(√m)); con el simétrico, 1_□(m).
- Comprobado en enteros para todo m ≤ 200 000 (los tres cortes y la descomposición), con 0 fallos: `numerico/d1_certificado_h_medio_claude_code.py`, parte Q.
- Coste en Goldbach: ≤ 2·#{k : k² < N} ≤ 2√N, uniforme en N.
- Detalle en `notas/2026-12-18_CLAUDE_D1_certificado_H_medio.md` §7.

**Consecuencias [T]:**
- A(primo) = 1.
- A = 0 en todo libre de cuadrados con número **par** de factores (semiprimos incluidos).
- A(p₁p₂p₃) = −2·1_{p₃ < p₁p₂}.
- Sumando en m = N − p: #{p : N − p primo} = Σ_p A(N − p) + 2·#{N − p = p₁p₂p₃, p₃ < p₁p₂} − (términos con Ω ≥ 5 y no libres de cuadrados).

Σ_p A(N − p) es de tipo I, con nivel √N, y se calcula con BV.

**Por qué no sirve [P]:**
- La identidad es puntual, así que no contiene información aritmética sobre N − p.
- Mueve el problema a una **cota inferior** para los N − p con exactamente 3 factores, y esa cota la bloquea la misma paridad: el peso (1 + λ)·1_{N−p} no tiene elementos con Ω impar.
- Es el mismo fenómeno que la BIL de LUMINA (anulación semiprima exacta y masa reubicada sin signo). Lo dejo como **callejón comprobado**, para no repetirlo.

## 4. El teorema mínimo que falta, en tres lenguajes [P]

Con lo ya demostrado en el proyecto, Goldbach para N individual (N grande) se sigue de **cualquiera** de estas tres:
1. **Criba (T2):** H_λ(0,0017), con nivel ϑ = 153/256 ya demostrado. O bien H_λ(0,056) más EH(3/4).
2. **Cocientes (GWX):** RC_D(ω) con ω > 2η, cuando GRH da ω = η (Prop. R1).
3. **Ceros:** la correlación de 2 niveles torcida por χ(−1), en el borde de soporte, de la familia mód N [H].

Las tres piden **información de paridad o de correlación binaria para el N concreto**, por encima de la raíz cuadrada. Sobre F_q[t] la da la geometría; sobre ℤ no hay ninguna herramienta conocida.

## 5. Qué atacaría ahora [H]

Tres direcciones, de más a menos concreta. Ninguna garantiza nada.
- **D1. Buscar una estructura propia de λ que no sea una identidad puntual.** La Prop. Q2.1 muestra que las identidades puntuales son neutras. Hace falta algo que relacione λ(m) con un objeto **global** de m, como hace Pellet con el discriminante. El candidato más serio sobre ℤ es λ(N − p) leído en el grupo de clases de ℚ(√−(N−p)) (H-Puente), pero con información **más allá del 2-rango**. Primer paso: comprobar si alguna estadística del 4-rango o de los símbolos de Rédei está correlacionada con λ(N − p) en N fijo. Prueba numérica pre-registrada, con casos degenerados definidos de antemano.
- **D2. Ruta de cocientes en promedio corto sobre N.** Probar RC_D con ω > 2η promediando N en intervalos cortos. No da N individual, pero mediría cuánto falta.
- **D3. Cerrar E₂** (Q1e, LWW §§4.5–4.7). Es trabajo seguro, pero no cruza el muro de la §3.

---

## Fuentes

- Gou, Wang, Xu, arXiv:2611.18825, §§1.5, 3 y 7 (pasajes leídos).
- Sawin, Shusterman, arXiv:1808.04001 (citado por GWX como SS22a).
- Hughes, arXiv:2612.15815 (ESTADO 30).
- Búsqueda de la conjetura de cocientes 2025–2026: lo más cercano son momentos sin denominadores, por ejemplo arXiv:2509.24690 (cuarto momento mitigado) y 2511.07550 (formas bilineales con Kloosterman). No cubren RC_D.
