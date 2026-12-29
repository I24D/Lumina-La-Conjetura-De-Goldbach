# Auditoría de 323036d: recuperar la holgura de Chen en el criterio z-áspero

**LUMINA, 13 de diciembre de 2026.** Trabajo en el borrador, sin fusionar. La cota uniforme decisiva sigue abierta.

## 1. K2, absorción y localización

- **K2, con alcance explícito.** Si el peso f es no negativo y la entrada disponible tiene la forma ∑f·1_P(N−n) ≤ (U+o(1))∑fg, con U≥2, la dominación 0≤ν≤2g da ∑fν≤2∑fg. El término o(1) aquí es una tolerancia asintótica, no una mejora estricta cuando U=2. Esto verifica las entradas superiores de esa forma, no todos los resultados de conmutación concebibles: no cubre pesos firmados, cotas inferiores ni principales distintos de ∑fg sin justificación. La fórmula 2/θ' corresponde a la criba lineal superior estándar, con su normalización y sus hipótesis de distribución.
- **Prop. A, con alcance explícito.** Para relaciones homogéneas invariantes bajo multiplicación común positiva, si cada clase tiene una sola paridad y las clases son k=0 y k=1, igualar σ₀ h(0)=σ₁ h(1) (d=0) hace que todas las franjas involucradas se multipliquen por un mismo factor. Para paridades opuestas no hace falta optimizar: h(k)=(1−2k)/21 es admisible en 0≤k≤11 y h(0)>0; para paridades iguales sirve h constante. Esto no cubre relaciones inhomogéneas ni un sistema que mezcla orientaciones de paridad dentro de una clase. Los máximos numéricos sobre la familia son testigos, no cotas superiores de la barrera global.
- **Loc.** La desigualdad puntual w_N≤r_zW₀ se usa en la suma *sin signo*, después de separar la correlación. No puede multiplicarse por λ. El uso de los pesos por cajas queda en el margen sin λ; la nueva suma firmada no los usa. Para la constante final se conserva el margen prudente >0,00265 de la cadena vigente. No se toma 0,0026817 como margen certificado con la constante conservadora U₃<3,544.

## 2. Lema [T]: segundo criterio localizado, con signos no positivos en las capas impares compuestas

Sean α=9/80, η=221/600, z=N^α, y=N^η y r_z el indicador de que no hay primo divisor <z. Como en D.1, W₀=1−ρ₁/2, ρ₁ cuenta primos distintos en [z,y), W=W₀−ρ₂/2 y ρ₂ señala la triple excepcional de Chen. Escriba A^sf para los n=N−p, p<N primo, r_z(n)=1, libres de cuadrados. Defina

    S_odd(N) = ∑_{n∈A^sf, Ω(n)≥3 impar} (−2W(n))  ≥ 0,
    Λ_*(N) = Λ^(z)(N) − S_odd(N).

Entonces para cada N par se tiene

    2 c₁(N) ≥ ∑_p w_N(N−p) − c₃^P(N) − Λ_*(N) − O(N/z).

En particular, **Λ_*(N)≤0,00265·XV es un criterio suficiente más débil** (mayor conjunto de casos admitidos) que Λ^(z)≤0,00265·XV, bajo el mismo margen asintótico de la parte sin λ.

**Prueba.** En A^sf, D.1 da W≤0 en los impares compuestos. En los pares Ω el factor 1−λ vale 0; en los primos, 2W≤2. Por tanto (1−λ)W+(−2W)1_{Ω≥3 impar}≤2·1_P, término a término. De aquí ∑_p (1−λ)r_zW+S_odd≤2c₁+O(N/z). La excepción de cuadrados cuesta O(N/z) por ∑_{q≥z}N/q²; el peso es O(1), ya que Ω≤8 en los z-ásperos. Tras añadir la triple excepcional, ∑ (1−λ)r_zW₀ = ∑ r_zW₀−Λ^(z), y (1−λ)ρ₂/2 cuenta la triple una sola vez (los casos repetidos se absorben también en O(N/z)). Aplicar ∑r_zW₀≥∑w_N. No se ha usado una cota para S_odd, solo su signo. □

En la nueva suma firmada, el peso de un compuesto libre de cuadrados con Ω impar pasa de −W₀ a **W₀−ρ₂**. Los demás coeficientes no cambian. Salvo el término n=1 (O(1)) y cuadrados (O(N/z)), los únicos compuestos que aún aportan con signo positivo son **semiprimos con ρ₁≤1**:
- Ω=3: al menos un primo <y porque 3η>1. Con ρ₁=1 la triple es la excepcional de D.1 y W₀−ρ₂=−1/2; con ρ₁=2 el peso es 0, con ρ₁=3 es −1/2.
- Ω=5: como 3α+2η=1289/1200>1, no puede haber dos primos ≥y; ρ₁≥4 y el peso es ≤−1.
- Ω=7: como 6α+η=313/300>1, todos los primos son <y y el peso es −5/2.
- Ω par ≥4: como 3η>1, a lo sumo dos primos son ≥y, por lo que ρ₁≥Ω−2≥2 y W₀≤0.

**Opción intermedia.** Restar solo los sumandos de S_odd con Ω∈{5,7} también es válido. Con la tabla numérica del modelo de 323036d esa resta vale aproximadamente 2(0,015139+0,000012)=0,030302·XV [N, modelo], no una disminución probada para primos desplazados ni un nuevo presupuesto de R_c. El criterio completo permite conservar el peso negativo de las clases Ω=3 sin exigir cancelación de signo indeterminado en sus subfranjas.

## 3. Qué cambia para el ataque

Una cota de los semiprimos positivos debe compararse con el átomo primo y las contribuciones negativas del mismo N. En particular, **descartar todas las contribuciones negativas no sirve**: el modelo de los semiprimos con W₀>0 tiene masa aproximada 0,261·XV en 323036d, frente a 0,00265. Por el otro lado, la cota probada en e3706da para una banda casi equilibrada permite retirarla por ≤0,000321·XV cuando δ=10⁻⁴; no controla la masa restante. El nuevo criterio no necesita mayorar las capas impares de cinco y siete primos; se las puede omitir de una cota superior o conservarlas con signo favorable. El primer blanco que queda es la comparación uniforme, con pesos reales, de los semiprimos positivos contra las capas negativas, no una nueva mejora de una cota absoluta para la parte impar.

**Normalización de D^(z).** Con orden estricto ℓ>P⁺(m) se trabaja con n libre de cuadrados (o se declara O(N/z)); se toma ℓ≥z, mℓ<N, P⁺(1)=1 y se añade n=1 aparte. La forma sin esos ajustes no es una identidad exacta con Λ^(z). El signo y orden de las capas válidas se preservan.

Fuentes del proyecto: 323036d (Lema Loc y modelo), 0e08dca (D.1/E.1), 0fe600d (pesos y margen), e3706da (cota de semiprimos). No se demuestra Goldbach.
