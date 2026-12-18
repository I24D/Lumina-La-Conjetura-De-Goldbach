# LUMINA — compensación de Möbius y extracción bilateral
Fecha: 2026-12-18. Síntesis propia autorizada por Dal; no contiene los originales privados de otros agentes. Todos los resultados analíticos de esta nota son [P], pendientes de auditoría independiente; las identidades algebraicas se distinguen de las estimaciones. Sin reivindicación de prioridad bibliográfica.

## 1. Corte ancho y factorización intradivisor
Convenciones N,L,ell,z,Y,J,q,rho,S como en LI_sintesis_operador_simetrico_y_concentracion_2026-12-18.md. F,G suaves fijos, no decrecientes, cero hasta 1/4, uno desde 1/3. T_F(n)=rho(n) sum_{d|n} mu(d)log(n/d) F(log d/L).
Promedio de cortes N^u, u en [1/4,1/3], preserva las evaluaciones P1,M2: módulos <=N^{1/3}Y, error CRT O(N^{2/3}Y² L²). Candidata R=NS/3+sum T_F(n)T_G(q)+O_A(N L^{-A}).
Con v=log n/L, chi suave de soporte compacto igual a uno en [0,1], H_v(t)=(1/2pi)int (v−x)F(x)chi(x)e^{-itx}dx, se tiene exactamente para n rugoso:
T_F(n)/L=int H_v(t) prod_{p|n}(1−e^{it log p/L}) dt.
H_v(t)<<_{F,B}(1+|t|)^{-B}, uniformemente en v. Cada factor se mayoriza por min(2,|t|log p/L). Henriot, Nair–Tenenbaum bounds uniform with respect to the discriminant (2012, corrección 2014), es el insumo de criba ponderada; su aplicación y la uniformidad requieren auditoría. Para U_t(p)=min(2,|t|log p/L) sobre p>z, cero en otros y en potencias superiores, la suma de Euler <=2log(1+|t|)+O(1). Se deriva sum_J |T_F T_G|<<_{F,G} NS. La constante no está acotada por 1/6. Se cancelan signos dentro del divisor antes de tomar magnitudes, no entre distintos n.

## 2. Multimarca y rigidez
En pares cuadrados libres rugosos coprimos, b_eta=# {p|nq:p<=N^eta}. Cota candidata para m fijo:
sum_{b_eta>=m}|T_F T_G|<<_{F,G,m} eta^m NS, por factores marcados e integración de Fourier con pesos de criba. Mejora la primera cota O(sqrt(eta)NS). El complemento tiene <=2/eta factores totales. Falta auditar la dependencia y la uniformidad.
Existe una celda rígida semiprimo por cuádruple con producto −log n(log q+log f) bajo las ventanas de factorización de la construcción; su masa es >=c NS para infinitos N por conteo separado y promedio (no para todo N ni c>=1/6). Por tanto variar F no basta para obtener positividad término a término.

## 3. Ortogonalidad y corrección semiprima
Candidata (A): para b fijo<1/2,
sum_{d<=N^b,d rugoso,(d,N)=1} max_{J' subintervalo de J}|sum_{n in J',d|n}rho(n)T_G(q)|=O_{A,b,G}(NL^{-A}).
Prueba propuesta: evaluar por BV y CRT por separado rho(n)rho(q)Lambda(q) e I_G(q) en las progresiones. Principal común |J'| V_z(N)/phi(d), V_z(N)=prod_{p<=z,p∤N}(1−1/(p−1)). Error CRT N^{b+1/3}Y²L; momentos de Möbius rugosa y Cauchy ponderado absorben multiplicidades divisor-acotadas. Coprimalidad esencial.
Sea 0<delta<1/12, P={p primo:N^delta<p<=N^{1/2−delta}}, K suave fijo en [0,1], uno cerca de cero y cero desde delta/2, A_F(p,t)=log p+F(log p/L)log(t/p).
W_{j,F}(n)=rho(n) sum_{p in P,p|n} A_F(p,n) sum_{a|n/p}mu(a)K(log a/L)[1−j log a/log(n/p)], j=0,1.
En semiprimo cuadrado libre n=pr con p en P menor que r, W_{j,F}=A_F(p,n)=−T_F(n), exactamente. En primos W=0. La corrección original j=1 permite retirada unilateral casi total de la capa semiprima, eligiendo eta antes de delta; las constantes no son uniformes en delta.
Ortogonalidad (A) da sum W_{j,F}T_G=O_A(NL^{-A}) para módulos pa<=N^{1/2−delta/2}. La corrección j=1 tiene coste bilateral principal positivo. Para j=0, el momento interior de orden cero elimina ese coste: sum W_{0,F} W_{0,G}=O_A(NL^{-A}) (candidata). Luego ambas capas semiprimas interiores se anulan simultáneamente conservando la correlación, aunque se redistribuyen signos a capas superiores. CRT de dos lados, inversión del gcd y momentos S0/S1 son los insumos; no GRH.

## 4. Inversión bilateral generalizada (18-12)
Fijar 0<delta<1/20, R0=N^{1/2−delta}, B=N^{delta/2}; K=1 en [0,delta/4], 0 desde delta/2. k(a)=mu(a)K(log a/L); k(1)=1. h_t(d)=mu(d){log(t/d)(1−F(log d/L))−log t}, A_t=h_t*k^{-1}, convolución de Dirichlet. Definir
W_F(n)=rho(n) sum_{ba|n,b<=R0,(a,b)=1,b cuadrado libre} A_n(b)k(a).
A_t(1)=0; módulos ba<=R0B=N^{1/2−delta/2}. Escribir k=mu*(epsilon+1*(k−mu)), epsilon identidad de convolución. Inversa mediante serie geométrica truncada exactamente para b<=R0: k−mu nulo hasta N^{delta/4}, basta ceil(2/delta) términos. Coeficientes y variación total O_delta(L tau(b)^{C_delta}).
Para n=pm cuadrado libre rugoso, p>N^{1/2+delta}, m>1, todos los divisores usados están en m y m<R0. Inversión da W_F=sum_{d|m}h_n(d)=I_F(n), pues sum mu(d)=0. Por tanto U_F=T_F+W_F=0. Si n primo, U_F=0. Sin divisor en (R0,R0B], para compuesto cuadrado libre U_F=−log n H_{R0}(n), H_R=sum_{d|n,d<=R}mu(d). Para omega par y sin divisor en (R0,n/R0] se anula.
Evaluación cruzada candidata por (A) y Cauchy ponderado con momentos del divisor. Evaluación bilateral candidata por CRT: coste R0²B²Y² L^{O_delta(1)}=N^{1−delta+o(1)}. Principal usa
E(M)=sum_{a,d<=B,(a,d)=1,(ad,M)=1}rho(a)rho(d)k(a)k(d)/(ad)
=sum_{v<=B,(v,M)=1}mu(v)rho(v)/v² [sum_{x,(x,vM)=1}mu(x)rho(x)K(log(vx)/L)/x]^2.
Para v<=N^{delta/8}, momento S0 y sumación parcial; cola v>N^{delta/8} trivialmente pequeña. Con M=bcN se mantiene vM<N² en rango corto. De ahí E=O_A(L^{-A}), y sum W_F W_G=O_A(NL^{-A}).
Candidata final sum U_F U_G=sum T_F T_G+O_A(NL^{-A}). No se reclama cota de masa O(NS) para W general ni uniformidad delta->0.
Contraejemplo algebraico a positividad: terna equilibrada H_R=−2, quíntupla equilibrada H_R=6, todos los factores >B, producto U_F(n)U_G(q)=−12log n log q. Estas celdas pueden tener masa principal para infinitos N. Falta compensación cuantitativa, no otra clasificación de signos.
## 5. Evidencia y alcance
Registros internos de comprobaciones finitas: Fourier 500 factorizaciones; multimarca 32560 desigualdades; extracción semiprima 20500 controles algebraicos; bilateral 5760; inversión general 100366 identidades. No sustituyen auditoría de estimaciones. No se reejecutaron durante esta sincronización. Goldbach abierta, desigualdad decisiva y umbral efectivo pendientes.

## Adenda — fórmula cuantitativa del coste bilateral (18-12)

[P, pendiente de auditoría independiente] Con las definiciones de §3, para j,k en {0,1} se propone la evaluación completa

sum_{n∈J} W_{j,F}(n)W_{k,G}(N−n)
= jk S(N) integral_J B_F(t)B_G(N−t)dt + O_{A,delta,F,G,K}(NL^(−A)),

donde B_F(t)=sum_{p∈P} A_F(p,t)/(p log(t/p)). El término principal de j=k=1 es (NS(N)/3) I_delta(F) I_delta(G)+o(NS), con I_delta(F)=integral_delta^(1/2−delta) [u/(1−u)+F(u)]du/u>0. Ambos términos mixtos y el caso j=k=0 son despreciables. No se presume que la corrección elimine toda masa negativa.

En la expansión CRT, el momento interior tras invertir el gcd de los dos divisores cortos es Q_j(v,m)=sum_{x,(x,vN)=1}mu(x)rho(x)K(log(vx)/L)[1−j(log v+log x)/log m]/x. Para v≤N^(delta/8), los momentos S0 y S1 y sumación parcial dan Q_j=j C_z(vN)/log m+O_A(L^(−A)); para v mayor se usa la cota armónica y 1/v². El producto Euler restante es Z_N C_z(N)^2 prod_{p>z,p∤N}(1−1/(p−1)^2)=S(N)prod_{p>z,p|N}(1−1/p)^(-1), con Z_N=prod_{p≤z,p|N}(1−1/p)prod_{p≤z,p∤N}(1−2/p). El último factor es 1+O(L/z). La identidad de principal de corte ancho y la ortogonalidad con máximo interior siguen siendo insumos candidatos para la aplicación final. Sin GRH. No hay prueba de Goldbach ni cambio de la gráfica.
