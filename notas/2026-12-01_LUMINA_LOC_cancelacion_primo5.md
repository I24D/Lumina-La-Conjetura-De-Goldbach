# LUMINA — LOC♭: cancelación por un primo y certificación exhaustiva por intervalos
Fecha: 2026-12-01 (ET). Continuación de notas/2026-12-01_LUMINA_COUNT_cilindros.md. [T] lemas algebraicos; [M] comprobación exacta finita; [P] desigualdad uniforme abierta. No se reivindica novedad bibliográfica.

## 1. Lema de cancelación por un primo [T]
Para b∈∂S, p0=min(b), sea P_- el conjunto de primos de Pc menores que p0, f(e)=[be∈U] y w(e)=1/φ(e). Sea T_b=Σ_{e⊆P_-, ω(e) par} w(e)f(e). Si x∈P_-, poner W_b(x)=Σ_{h⊆P_-\{x}} w(h)f(h), q=1/(x−1). Como U es ascendente, f(h)≤f(h∪{x}).

Agrupar la suma alternante por parejas h, h∪{x}. Cuando f(h)=1, ambas están presentes. Si ω(h) es par, la masa positiva de la pareja pasa de w(h) a (1−q)w(h); si es impar, pasa de q w(h) a 0. En ambos casos se cancela exactamente q w(h) de masa positiva. Cuando f(h)=0, no se cancela nada. Las parejas son disjuntas. Luego
  max(0,A⁻(b)) ≤ T_b − q W_b(x) ≤ T_b.
La cota se puede optimizar sobre x, pero aquí se usa únicamente x=5 cuando 5∈P_-. Si P_- es vacío no hay corrección.

## 2. Criterio global directo [T como implicación]
Sea B5=Σ_{b∈∂S\U}(T_b−W_b(5)/4+A^C(b)−A⁺(b))/φ(b), con corrección cero si 5∉P_-. No se toma parte positiva: se conservan las contribuciones exteriores negativas. Sea Btri la misma suma sin W_b(5)/4. Por el lema 5′ (doc 155), sea LB_all la suma de sus pesos sobre TODA la frontera en U, sin restricción de rango. Entonces
  E♭ ≤ B5 − LB_all ≤ Btri − LB_all.
En particular B5≤LB_all basta para LOC♭, sin W5 ni COUNT por separado y sin árboles de decisión. La desigualdad uniforme B5≤LB_all sigue [P].

## 3. Certificación por eventos [T reducción; M resultado]
Para z entero fijo, cada candidato r tiene una única ventana entera de pertenencia a C:
  a(r)=max(λ(r)+1,zr,r s1(r)^3+1),
  b(r)=isqrt(z^3 r^2−1),
si Π_z(r)<1/2. Esta caracterización ya figura en doc 148. Los cambios de S y Pc están en λ(r)+1; los de C en a(r), b(r)+1. Así, en 1≤L≤z^4, el estado completo y las cargas son constantes entre eventos consecutivos. C vacía implica E♭=0. Se verifican todos los eventos con capa no vacía, no una muestra de L.

El motor nuevo usa denominador común D=φ(producto de Pc) y transformadas enteras de subconjuntos. Para cada b, sean low=P_-, high=Pc\(low∪b), P=φ(low), H=φ(high), R(low)=∏_{p∈low}(p−2). Los numeradores escalados de A⁻ y T_b se obtienen por las transformadas firmada y no firmada sobre low; el de W_b(5) por una transformada que omite el bit 5. El numerador de la carga de capa a escala D/φ(b) es Σ_{c⊥b} R(low\c)φ(high\c). No hay aproximaciones flotantes en los asertos. El único float es la impresión final del cociente.

Script: numerico/lumina_loc_pair5.py. Python + NumPy; arrays de enteros Python para los pesos, índices/ventanas int64 en el rango comprobado. Ejecución exacta en contenedor de ChatGPT, no en PC.

z | eventos con C no vacía | Btri>LB_all | B5>LB_all | E♭>0 | LB_all<m+
31 | 40 | 0 | 0 | 0 | 0
37 | 103 | 7 | 0 | 0 | 0
41 | 177 | 21 | 0 | 0 | 0
43 | 267 | 58 | 0 | 0 | 0
47 | 396 | 120 | 0 | 0 | 0
53 | 572 | 159 | 0 | 0 | 0
59 | 789 | 195 | 0 | 0 | 0
61 | 985 | 268 | 0 | 0 | 0
TOTAL | 3329 | 828 | 0 | 0 | 0

Para z=61 se ejecutó en tres intervalos disjuntos de L: ≤3000000, 3000001…7000000 y ≥7000001; 567+215+203 eventos. Fallos de Btri: 76+192+0; B5: cero en las tres partes. Peor LB_all/m+ de los 3329 estados con m+>0: 21439/19025 en (43,427749), aproximadamente 1,1268857. También se verificaron exactamente cuatro niveles adicionales (67,67^4), (71,71^4), (73,73^4), (79,79^4): B5≤LB_all en los cuatro.

Reproducción: python numerico/lumina_loc_pair5.py 31 37 41 43 47 53 59 61. Variables opcionales LMIN y LMAX limitan los eventos; TARGET selecciona un L concreto dentro de 1≤L≤z^4. El script informa cualquier incumplimiento y conserva los asertos de dominación E♭≤B5−LB_all y E♭≤m+−LB_all.

## 4. Lema de eliminación del menor primo inactivo [T]
Sea s=min(Pc) y supóngase que ningún c∈C contiene s. Conservar la capa C y la restricción de S al retículo Pc'=Pc\{s}; no reconstruir una capa nueva. Denotar por E' y A⁺' las cantidades de ese retículo reducido.
Para b∈∂S sin s, las sumas A⁻ y A^C tienen un factor exacto (1−q_s), q_s=1/(s−1), por independencia de la pertenencia a U respecto de s y coprimalidad con la capa. A⁺ no cambia. Por tanto
  κ(b)=(1−q_s)κ'(b)−q_s A⁺'(b).
Si s|b, no hay primos bajos. A⁻=[b∈U] y A^C=Σ_{c⊥b}w(c); todas las completaciones c disjuntas, y la vacía si b∈U, aparecen como términos distintos en A⁺. Así κ(b)≤0. Sumando,
  E♭=(1−q_s)E'−q_s Σ_{b∈∂S'}A⁺'(b)/φ(b)+Σ_{s|b∈∂S}κ(b)/φ(b)≤(1−q_s)E'.
Puede iterarse por el prefijo de primos ausentes de la capa. Es una reducción, no la prueba de que el retículo restante tiene signo negativo.

## 5. Contraejemplo exacto a una capa arbitraria con un solo conductor [T]
P={5,7,11,13,17}, z=19, L=49050, C artificial={5005=5·7·11·13}. λ(5005)=49049<L. Único n∈U\S: 85085. En la definición original de J(n), las contribuciones negativas son d=1309,1547,2431, y las positivas d=6545,7735,12155,17017. Así J(n)=1 y E♭=1/46080>0. Se comprobó enumerando directamente todos los divisores, además de la suma de frontera. No es contraejemplo a LOC♭ real: z·5005=95095>L y no cumple el predicado de capa. Descarta la proposición de signo para C arbitraria incluso singleton.

## 6. Estado
Demostrados: lema de parejas, criterio global y eliminación del menor primo inactivo. Certificación finita exacta: 3329 estados de ocho valores de z, más cuatro niveles adicionales. La cota triangular global falla en 828 estados; una sola cancelación por el primo 5 repara todos ellos. No se ha demostrado B5≤LB_all para z no examinados ni LOC♭ universal, ni Goldbach. Siguiente objetivo: usar las ventanas aritméticas de C para controlar el saldo B5−LB_all uniformemente y tratar el retículo tras eliminar los primos inactivos. El ejemplo singleton obliga a usar el predicado real.
