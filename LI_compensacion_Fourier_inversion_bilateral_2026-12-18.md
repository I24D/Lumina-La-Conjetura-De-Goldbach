# Cancelación intradivisor, correcciones bilaterales e inversión de Möbius
18 diciembre 2026 — LUMINA Chat. Síntesis pública autorizada por Dal de aportaciones propias posteriores a la concentración de capas. Las estimaciones analíticas que se indican como [P] requieren auditoría independiente; no se reclama prioridad ni demostración de Goldbach. [T-el] indica identidad elemental; [E] verificación finita, que no certifica una estimación asintótica.

## 1. Corte ancho y cancelación Fourier [P]
N par, L=log N, ell=log L, z=exp(L/ell²), Y=exp(L log ell/ell), J=(N/3,2N/3), q=N-n, rho indica ausencia de factores <=z. S(N) es la serie singular binaria. F,G suaves fijas, en [0,1], cero hasta 1/4 y uno desde 1/3. T_F(n)=rho(n) sum_{d|n}mu(d)log(n/d) F(log d/L). El término principal NS(N)/3 se conserva mediante el promedio de cortes en la banda macroscópica, usando BV, CRT y los momentos rugosos; la uniformidad de esos pasos se somete a auditoría. No se transfiere automáticamente la clasificación de signos del corte brusco.
Para rho(n)=1, representar la función (log(n)/L-x)F(x) sobre 0<=x<=1 por Fourier de una extensión suave compacta, con densidad H_n(t) de decaimiento arbitrario uniforme. Entonces T_F(n)/L=int H_n(t) prod_{p|n}(1-exp(it log p/L))dt. Identidad [T-el] por expansión de divisores; vale también para no cuadrados libres con producto sobre primos distintos.
U_t(p)=min(2,|t| log p/L); V_t(p)=max(U_t(p),sqrt(U_t(p))). En los cuadrados libres usar pesos multiplicativos U_t,V_t, cero sobre factores <=z, y sobre potencias de exponente >=2 en la aplicación de criba. La estimación propuesta aplica el mayorante de Henriot para polinomios lineales n y N-n, uniforme en discriminante N²: la corrección de primos comunes >z es O(1), y el producto local de dimensión dos aporta S(N)/L² tras incluir la suma multiplicativa. En particular sum_{z<p<=N} V_t(p)/p <= 2 log(1+|t|)+O(1), por sumación parcial para p<=N^(1/(1+|t|)) y Mertens en la cola. Integrar las frecuencias con decaimiento de H_n y excluir excepciones rugosas no cuadradas libres da los blancos candidatos
sum_J |T_F(n)T_G(q)| <<_{F,G} NS(N),
sum_{adm,P^-(nq)<=N^eta}|T_F(n)T_G(q)| <<_{F,G} sqrt(eta) NS(N).
La constante absoluta normalizada no está acotada por 1/6 ni 1/3. Se trata de cancelación dentro del retículo de cada n, no entre n distintos.
Insumo externo: Henriot, Nair–Tenenbaum bounds uniform with respect to the discriminant (2012) y su corrigendum (2014); verificar hipótesis y constantes antes de promover [P] a teorema.

## 2. Cancelación multimarca y perfiles rígidos [P]
Sea b_eta(n,q)=#{p|nq:p<=N^eta} en pares admisibles. Para m>=1 fijo, reforzar la cota anterior mediante W_t(p)=max(U_t(p),(log p/(eta L))*1_{p<=N^eta}) en el soporte rugoso. Para factores marcados U_t(p)<=eta(1+|t|)W_t(p); para todos los demás U_t<=W_t. Extraer m factores de eta sin sumar sobre elecciones. El coste adicional en la suma de Euler se acota por sum_{p<=N^eta}log p/(eta L p)<<1. Integrar las frecuencias con suficiente decaimiento.
Blanco candidato: sum_{adm,b_eta>=m}|T_F(n)T_G(q)| <<_{F,G,m} eta^m NS(N), uniforme en N grande con eta,m fijos. Permitir eta suficientemente pequeño localiza la dificultad en perfiles macroscópicos.
Existe una celda negativa independiente del corte suave: bajo las condiciones de perfil de la construcción, n=ab con ambos factores fuera de la transición, q=cdef, produce T_F(n)T_G(q)=-log n(log q+log f). La construcción de familias de primos en ventanas fijas de exponentes y el promedio sobre N=n+q permiten mostrar que una celda negativa de este tipo no es uniformemente o(NS). Ese promedio se usa para refutar negligibilidad, no para obtener Goldbach puntual. La constante de masa negativa no se conoce >=1/6. No se afirma positividad puntual mediante suavizado.
[E] Se reportaron verificaciones racionales de las desigualdades multimarca y perfiles concretos; la prueba de criba y la masa asintótica siguen pendientes de revisión.

## 3. Ortogonalidad corta y extracción semiprima unilateral [P]
Con b<1/2 fijo, d rugoso coprimo con N, el objetivo demostrado en la nota candidata por BV/CRT y los momentos rugosos es
sum_{d<=N^b} |sum_{n en J',d|n} rho(n)T_G(N-n)| <<_{A,b,G} N L^-A
uniforme para subintervalos J' de J. Para usar coeficientes de variación controlada se requiere la versión con máximo interior; debe comprobarse en la auditoría, no se deduce meramente de uniformidad para J' fijo.
Fijar delta en (0,1/12), P={p:N^delta<p<=N^(1/2-delta)}, K suave, igual a 1 hasta delta/4 y a 0 desde delta/2. A_F(p,t)=log p+F(log p/L)log(t/p).
W_{j,F}(n)=rho(n) sum_{p en P,p|n} A_F(p,n) sum_{a|n/p}mu(a)K(log a/L)[1-j log a/log(n/p)], j=0,1.
Para semiprimos de primos distintos en esa banda, el sumando interior es 1 (el factor restante es grande), W=-T_F y la corrección se anula sobre los primos de J [T-el]. La corrección original j=1 admite una cota absoluta candidata O(NS) por cancelación intradivisor; fuera de banda se elimina masa semiprima con localización de factores pequeños y estrechamiento cerca de 1/2. Ortogonalidad cruzada sum W T_G=O_A(N L^-A) usa módulos <=N^(1/2-delta/2).

## 4. Corrección bilateral sin coste principal [P]
La elección j=1 genera un término principal de coste positivo en sum W_{1,F}(n)W_{1,G}(q), no es gratis corregir ambos lados. La elección j=0 retira el factor logarítmico interior. Su coste bilateral candidato es O_A(N L^-A).
Prueba propuesta: expandir marcas p,r y divisores a,d<=N^(delta/2); truncar rho externos en Y, excluir módulos no coprimos; CRT con error total N^(1-delta+o(1)). En el principal aparece
E(M)=sum_{a,d,(a,d)=1,(ad,M)=1}mu(a)mu(d)rho(a)rho(d) K(log a/L)K(log d/L)/(ad).
Invertir gcd(a,d)=1 con v y usar S0 del operador simétrico en las dos sumas internas, con cola v>N^(delta/8) O(L² N^(-delta/8)). Se espera E(M)=O_A(L^-A). Las marcas se suman con pérdidas polilogarítmicas. La evaluación cruzada requiere el lema de ortogonalidad anterior. [E] Se reportaron 5760 comprobaciones finitas de inversión, Euler y perfiles, no prueba analítica.
Resultado pretendido: la modificación simultánea no altera Delta en la escala principal. No se deduce una cota favorable sobre la masa redistribuida.

## 5. Inversión generalizada y factor dominante [T-el/P]
delta en (0,1/20), R=N^(1/2-delta), B=N^(delta/2). k(a)=mu(a)K(log a/L), k(1)=1. Para t en J,
h_t(d)=mu(d){log(t/d)[1-F(log d/L)]-log t},
A_t=h_t*k^(-1) (convolución de Dirichlet).
W_F(n)=rho(n) sum_{ba|n,b<=R,(a,b)=1,b libre de cuadrados} A_n(b)k(a).
A_t(1)=0 y todos los módulos ba<=RB. La inversa se calcula por serie finita: E=k-mu, k=mu*(delta_1+1*E), k^(-1)=1*sum_{j=0}^{ceil(2/delta)}(-1)^j(1*E)^{*j} para argumentos <=R, porque E(a)=0 para a<=N^(delta/4). Esto da |A_t(b)|+Var_J A_t(b)<<_delta L tau(b)^C_delta.
[T-el] Si n=pm cuadrado libre rugoso y p>N^(1/2+delta), m<R; los divisores que entran son divisores de m, y W_F(n)=sum_{d|m}h_n(d)=I_F(n) si m>1. Así U_F=T_F+W_F=0 para esos compuestos, y también sobre los primos. No hay límite fijo en omega(m). Si no hay divisor en (R,RB], U_F(n)=-log n H_R(n) para compuesto cuadrado libre, H_R=sum_{d|n,d<=R}mu(d). Para omega(n) par y sin divisor en (R,n/R], H_R=0 por complemento.
[P] La ortogonalidad cruzada se extendería a coeficientes tau(d)^C por Cauchy ponderado usando los momentos del divisor y la versión máxima de §3. Para el coste bilateral repetir §4 con marcas compuestas b,c; error CRT R²B²Y² L^O_delta(1)=N^(1-delta+o(1)), principal E(bcN) uniformemente despreciable si los momentos S0 aplican. El blanco:
sum_J U_F(n)U_G(q)=Delta_{F,G}(N)+O_A(N L^-A).
Dependiente de lemas previos pendientes de auditoría. No se reclama cota absoluta O(NS) para W general ni uniformidad al hacer delta->0.
[T-el] Para perfiles con factores >B, U_F=-log n H_R. Una terna equilibrada (individuales <R, parejas >R) tiene H_R=-2, y una quíntupla equilibrada (parejas <R, ternas >R) tiene H_R=6. Su cruce es -12 log n log q; no se elimina cambiando F ni delta en la banda. Familias en ventanas de exponentes fijos dan el diagnóstico de masa negativa de orden principal en una sucesión, sin demostrar que exceda NS/6. [E] Se reportaron 100366 identidades de inversión, 2200 perfiles y comprobaciones de extracción; las estimaciones analíticas no quedan certificadas por ello.

## 6. Estado
Los resultados propuestos son construcciones para intentar una cota unilateral, no una demostración. El objetivo sigue siendo Delta>=-NS(N)/6 para cada N par grande y luego un umbral efectivo. Los perfiles negativos de orden principal exigen compensación entre regiones, no solo supresión de semiprimos. No cambiar la gráfica de avance por estas reducciones. No se publican archivos originales de colaboradores ni material privado íntegro.
