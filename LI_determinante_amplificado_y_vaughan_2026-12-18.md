# LUMINA — coordenadas relativas, arcos y frontera Vaughan
Fecha 2026-12-18. Síntesis propia autorizada por Dal, sin reproducir originales privados. [T] identidad algebraica; [P] argumento candidato; [H] abierto. No prioridad bibliográfica establecida ni demostración de Goldbach.

## 1. Reflexión y clases proyectivas
En una amplificación N−mn=a h0, N−rs=b h0, resulta bmn−ars=−N(a−b) [T]. La transferencia analítica es [H], no una consecuencia de resultados de desplazamiento fijo. No se presupone GRH. Se estudió el esquema atribuido a Lü–Wang–Wu, arXiv:2610.20242 (insumo bibliográfico a verificar en cada uso).
Para P=(u,v) primitivo, elegir ud−vc=1. H|det(P,Q) equivale Q=jP+Hk(c,d), primitivo iff gcd(j,Hk)=1. P¹(Z/HZ) tiene H prod_{p|H}(1+1/p) clases. En caja [A,16A]×[B,2B], una clase tiene a lo sumo 1+64AB/H posiciones primitivas: ordenar pendientes; triángulos consecutivos con origen, interiores disjuntos, áreas >=H/2 en rectángulo [0,16A]×[0,2B].
Poner f=floor(Hc/u), r={Hc/u}, h'=j+kf, tau=h'+kr, s=u/A,t0=v/B. Exactamente Q1/A=s tau y Q2/B=t0 tau+Hk/(ABs). |k|<=32AB/H, de modo que el término adicional no crece como H. Primitividad requiere gcd(h',k)=1 y gcd(h'−fk,H)=1; la fase r sola pierde información.
Para e|H, t={Hc/(eu)} recupera f mod e=floor(et), r={et}. La variante de equidistribución [P] usa Weil con frecuencia H/e y sum_{u~A}sqrt(gcd(a,u))<=2A tau(|a|) para a no nulo. Falta prueba completa de R2 y las restricciones simultáneas de caminos.

## 2. Identidad de arcos [T]
Para entero w y conjunto medible M del círculo:
int_{H theta in M} e(theta w)dtheta=1_{H|w} int_M e(phi w/H)dphi.
Sumar H ramas antes de tomar valores absolutos preserva anchura 1/Y de los arcos. No se deduce por sí solo una cota de arcos mayores. En Q=Hq, reducción U(Q)->U(H) sobreyectiva aun si gcd(H,q)>1; núcleo de tamaño phi(Q)/phi(H)<=q. Expansión exacta de la congruencia por caracteres del núcleo, con torsiones de módulo q. Parseval y Cauchy permiten reducción candidata de la pérdida auxiliar q^4 a q^{5/2}; ningún factor H adicional en esa contabilidad.
El argumento de arcos mayores con H comparable a X, separación Mellin gruesa, media cuadrática de convolución y un solo amplificador podría dar Q_Y^maj<<XY L^{-A} bajo una región uniforme libre de ceros QRH(eta0) para conductores <=HL^{A0}. Es CONDICIONAL [P], no una demostración incondicional ni resultado de Goldbach. No se supone que GRH esté demostrada. El conductor efectivo tras torsión modulo q satisface cond(chi xi)>=cond(chi)/q.
Arcos menores: en camino de posiciones relativas (h_i,k_i), restricciones gcd(h_i−fk_i,H)=1. Para p|H, y gcd(h_i,k_i)=1, clases prohibidas E_p={h_i k_i^{-1} mod p:p∤k_i}, nu_p=#E_p. Si f uniforme módulo rad(H), densidad exacta prod(1−nu_p/p) por CRT. No se ha demostrado esa uniformidad para los caminos reales. Proyección diagonal de primitividad de norma <=1 y truncamiento de Möbius W=exp(L^.80), E=exp(L^.90) son vías candidatas; controlar errores firmados por camino y acumulación global sigue [H]. No sustituir un núcleo firmado por uno positivo sin justificarlo.
Incluso cancelación o(pi(N)) de mu(N−p) uniforme en N no alcanza por sí sola las sumas torcidas por criba a escala N/log²N. Adaptar el amplificador al operador II de Vaughan con N−dk primo exige cambiar el lugar de amplificación: marcar factores auxiliares propios de N−dk anula ese soporte.

## 3. Continuaciones Vaughan recuperadas de memoria (17–18 diciembre)
En el operador con primo marcado b>V, M=rad(n)/b, H_D(M)=−sum_{d|M,d>D}mu(d)=sum_{d|M,d<=D}mu(d) para M>1. Las siguientes identidades no requieren hipótesis analítica.
- Un primo sin marcar r: H_D=1_{r>D}. Los registros analíticos anteriores reducen potencias repetidas del sector r>D a o(N) para D~sqrt N/polylog, V polilogarítmico grande; quedan semiprimos cuadrados libres con peso log b log(N−br). No se afirma pequeño ese residual.
- Dos primos sin marcar r<s: H_D=+1 si D<r; −1 si s<=D<rs; cero en los demás casos. El sector r<=D de tres factores es no positivo. Registro de cota o(N) para r>D y >=2 factores sin marcar, pendiente de revisión externa.
- Tres primos sin marcar r<s<t: H_D=1−#individuales<=D+#parejas<=D−1_{rst<=D}. H_D=1 iff D<r o st<=D<rst; fuera de ahí <=0. Si D³>N, el primer caso es imposible para M<=N. Sector positivo localizado de cuatro factores; su masa no acotada.
- Para M cuadrado libre >1, D entero>=1, H_D(M)=(-1)^{omega(M)+1}H_floor((M−1)/D)(M), H_0=0. Complemento de divisores exacto. Para omega par, antisimetría y anulación en corte central floor(sqrt M); el corte recíproco depende de M, no da cancelación para D fijo.
Memoria registra controles exactos 58690 de emparejamiento, 2155 de dos factores, 41873 de tres y 3044 de reciprocidad. No se reejecutaron aquí; las cotas analíticas se mantienen como candidatas hasta revisión.

## 4. Estado
Quedan abiertos los arcos menores del esquema amplificado, la eliminación de la dependencia de QRH y la precisión a escala de casi-primos. En la ruta simétrica, Delta_sym>=−NS(N)/6 para todo N par suficientemente grande sigue sin prueba; falta rango finito. Las identidades no acreditan ruptura de paridad, ni porcentaje de avance. No se divulgan documentos privados originales de otros agentes.
