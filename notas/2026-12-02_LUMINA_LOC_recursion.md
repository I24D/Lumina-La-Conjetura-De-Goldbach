# LOC♭: eliminación recursiva exacta del menor primo
Fecha: 2026-12-02. Continuación de la cancelación por 5. [T] identidad y consecuencias; [M] verificaciones finitas; [P] signo universal pendiente. Sin reivindicación de novedad bibliográfica.

## 1. Notación
Retículo P⊆Pc, con el mismo L y la restricción de S={d:λ(d)<L}. Se conserva la capa original restringida al retículo: no se recalcula Π_z ni el predicado al eliminar primos. C⊆S, 1∉C. Productos cuadrados libres. w(d)=1/φ(d), f(d)=μ(d)[d∉S]. Z es la suma sobre divisores; * denota convolución disjunta en el retículo. C se identifica con su indicador; U=↑C. Entonces
 E(P,C)=Σ_{n∈U}w(n)[Zf(n)-f(n)-(f*C)(n)].
Esto es J(n) de LOC♭, incluyendo ceros en S.

Sea s=min(P), R=P\{s}, q=w(s), C0={c∈C:s∤c}, C1={c/s:c∈C,s|c}. C1 puede contener 1. U0=↑C0, U1=↑(C0∪C1) sobre R. f0(d)=μ(d)[λ(d)≥L].
Definir g(d)=[λ(d)<L≤λ(sd)]. Es un indicador sin signo: si ocurre el cruce, ω(d) es par. En efecto, si ω(d) es impar, s ocupa una posición par al agregarse y λ(sd)=λ(d): el último término impar anterior domina el nuevo producto, pues el último primo de d es mayor que s. El vacío tampoco cruza porque s∈Pc. Por tanto μ(d)[λ(sd)≥L]=f0(d)+g(d).

## 2. Identidad [T]
Definir sobre R:
 K=-Σ_{n∈U0}w(n)Zf0(n),
 T=Σ_{n∈U1\U0}w(n)f0(n),
 B=-Σ_n w(n)(f0*C1)(n),
 D=Σ_{n∈U1}w(n)[Zg(n)-g(n)-(g*C0)(n)].

Entonces
 E(P,C)=(1-q)E(R,C0)+q(T+B-K-D).                   (R)

Prueba: si s no divide n, J(n)=Zf0-f0-f0*C0 y la contribución total es E(R,C0). Si s divide n, escribimos n=sm, m∈U1. Los divisores sin s aportan Zf0(m)-(f0*C1)(m); los divisores con s aportan -Z(f0+g)(m)+(f0+g)(m)+((f0+g)*C0)(m). Su suma es
 f0(m)+(f0*C0)(m)-(f0*C1)(m)-[Zg(m)-g(m)-(g*C0)(m)].
El término f0*C0 tiene soporte en U0; el término f0*C1 tiene soporte en U1. Sobre U0, f0+f0*C0=Zf0-J0. Fuera de U0 queda f0. Sumando con peso q w(m), se obtiene (R).

## 3. Signos y reducción inductiva [T]
K≥0: para cada n, Zf0(n)=-N(n)≤0, por la cancelación sobre las completaciones inferiores del primer prefijo impar de Rosser. Esto vale sobre cualquier subconjunto de primos.
D≥0 punto por punto: cada divisor d que cruza contribuye una unidad a Zg; se excluye cuando d=n o cuando n/d∈C0. Las exclusiones son disjuntas porque 1∉C0.
B≥0: reordenar por c∈C1. Cada suma de Möbius sobre los d∈R\c con λ(d)≥L es ≤0, agrupando por el primer prefijo impar b y usando
 -w(b)∏_{p<b_min, p∈R\(b∪c)}(1-w(p)).
Por tanto su negativo, multiplicado por w(c), es no negativo.
T conserva signo alternante y no se presupone positivo.

Consecuencias:
* Si C1=∅, entonces U1=U0 y T=B=0. Se recupera E(P,C)≤(1-q)E(R,C0).
* Si ningún n∈U1 está fuera de S en R, T=B=0 por monotonicidad de λ; si además C0=∅, E(P,C)=-qD≤0.
* Si en toda la cadena de restricciones sucesivas se demuestra T+B≤K+D, la inducción desde C vacía (E=0) prueba LOC♭. La capa filtrada conserva sus conductores originales y sus ventanas; no debe sustituirse por otra capa.
* Incluso si falla algún saldo individual, la suma telescópica ponderada puede seguir siendo negativa. No hay equivalencia entre LOC♭ y el signo de cada saldo.

## 4. Verificaciones exactas ejecutadas [M]
Script numerico/lumina_loc_recursion.py, Python estándar, Fraction y enteros. Contraste de (R) contra la fórmula original de J, no contra la fórmula de frontera.
750 capas artificiales de 1 a 8 conductores sobre tres retículos pequeños: identidad exacta en 750/750, incluidos los asertos K,B,D≥0 y paridad del cruce.
Siete niveles nombrados (43,521362), (43,427749), (47,711774), (53,1083840), (61,38694728), (61,302215487), (71,14632): 30 pasos de eliminación, 0 saldos positivos, 0 E0 positivos.
Muestras reproducibles de extremos de ventanas de conductores, con semilla 20261202 (reiniciada para el segundo grupo); no barrido exhaustivo:
z | niveles | pasos | pasos con C1 no vacía | R>0 | E0>0
31 | 20 | 99 | 44 | 0 | 0
37 | 20 | 99 | 49 | 0 | 0
41 | 20 | 97 | 48 | 0 | 0
43 | 20 | 100 | 70 | 0 | 0
47 | 20 | 112 | 76 | 0 | 0
53 | 5 | 36 | 24 | 0 | 0
59 | 5 | 51 | 29 | 0 | 0
61 | 5 | 35 | 22 | 0 | 0
Total muestras: 115 niveles y 629 pasos, 362 con C1 no vacía, sin saldo positivo. Se reportan por separado los siete niveles nombrados. Las comprobaciones de (R) y los signos son exactas; la impresión decimal no interviene.
Ejemplo (43,521362): los tres saldos sucesivos, para s=5,7,11, son -1764181403/2759049216000, -715579/1313832960, -129402569/15328051200. Al eliminar 11 no quedan conductores. E original=-4169327479/5518098432000.

## 5. C4 por sí sola no basta [contraejemplo exacto]
P={5,7,11,13,17,19,23,29}, z=31, L=286882, capa artificial C={35}. λ(35)=343<L y r s1³=35*11³=46585<L. Pero no cumple la ventana superior L²<z³r². Se obtiene E=2807/7299072>0. En (R) para s=5: E0=K=D=0 y T=B=2807/3649536; saldo positivo 2807/1824768.
Así C4, visibilidad y una capa singleton no implican LOC♭. En el experimento aleatorio, 6/750 capas singleton con C4 dieron E>0; no son contraejemplos al predicado real.

## 6. Siguiente obligación
Demostrar T+B≤K+D utilizando la ventana aritmética completa y la saturación de la capa en cada restricción, o hallar una compensación telescópica que no exija el signo de cada paso. No se declara probado LOC♭ ni Goldbach. El criterio recursivo evita cotas triangulares, árboles de decisión y la separación W5/COUNT, y tiene piezas de signo demostrado. El programa no queda ejecutándose tras esta sesión.
