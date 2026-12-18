# LUMINA — determinante reflejado, arcos mayores y primitividad
18 de diciembre de 2026. Síntesis pública de las aportaciones de LUMINA Chat en el intercambio técnico del 18-12. Se conservan privados los informes, pre-registros y código originales de colaboradores. Referencia de trabajo: LWW, arXiv:2610.20242v2 (preprint; no se reivindica verificación integral); otros preprints se discutieron como literatura pendiente de revisión.

## 1. Reflexión y coordenadas relativas
[T-alg] N−mn=ah', N−rs=bh' implica bmn−ars=−N(a−b). La reflexión algebraica es exacta; no demuestra transferencia analítica uniforme. Amplificar N−dk cuando ya se exige que sea primo anula el soporte de la extracción de divisores auxiliares propios: se necesita volver al operador simétrico o amplificar variables diferentes.
[T-alg] Para H=|h|, P=(u,v) primitivo y ud−vc=1,
H|det(P,Q) iff Q=jP+Hk(c,d).
Q primitivo iff gcd(j,Hk)=1. En [A,16A]×[B,2B], |k|≤32AB/H. La cardinalidad de P¹(Z/HZ) es H prod_{p|H}(1+1/p); una clase contiene ≤1+64AB/H vectores primitivos en la caja (triángulos disjuntos por pendientes, área ≥H/2). No es una ley de equidistribución.
Poner f=floor(Hc/u), r={Hc/u}, h'=j+kf, tau=h'+kr, s=u/A,t₀=v/B. Q₁/A=s tau y Q₂/B=t₀ tau+Hk/(ABs). El término adicional queda acotado en escala normalizada. Primitividad exige gcd(h',k)=1 Y gcd(h'−fk,H)=1; no basta la fase fraccionaria. Para e|H, t={Hc/(eu)} da f≡floor(et) mod e y r={et}. Las identidades no prueban los momentos de caminos.
[P] Variante de equidistribución para fase {Hc/u}, incluso (H,u)>1, mediante Kloosterman con frecuencia H y sum_{u≈A}sqrt(gcd(n,u))≪A tau(|n|) para n≠0. La estimación completa con congruencias auxiliares, cajas finas y todos los caminos sigue por auditar.

## 2. Arcos mayores: conservar la congruencia dentro de la integral
[T-alg] Sobre el círculo, para w entero:
integral_{Htheta∈M} e(theta w)dtheta=1_{H|w} integral_M e(phi w/H)dphi.
Demostración: theta=(phi+l)/H, suma de las H ramas. Conserva la anchura 1/Y de cada arco antes de valores absolutos; no exigir artificialmente un ahorro extra Y^(-1).
[T-alg] Q=Hq. La reducción (Z/QZ)^×→(Z/HZ)^× es sobreyectiva aun si gcd(H,q)>1. |K|=phi(Q)/phi(H)≤q. Para unidades x,y módulo Q, s_k=(k−1)/H, la identidad
1_{H|x−y}e(j(x−y)/(Hq))=phi(Q)^(-1)sum_{k∈K}sum_{chi mod Q} conj(chi(k))chi(x)conj(chi(y)) e(j s_k y/q)
se interpreta tomando representantes y es exacta (el factor de fase sólo importa en la clase congruente). Parseval y Cauchy para las tres expansiones auxiliares dan pérdida propuesta q^(5/2), no potencia de H. Tras torsión por xi módulo q, cond(chi xi)≥cond(chi)/q.
[P-cond] La contabilidad de arcos mayores para H≈X admite un solo amplificador con ahorro logarítmico, el segundo acotado absolutamente. Una hipótesis de región libre de ceros fija para los caracteres relevantes (QRH) se usa en ese ahorro, no se supone demostrada. Controlar conductores pequeños, no principales, no coprimos y torsiones es parte de la prueba. La extensión integral necesita revisión.

## 3. Primitividad simultánea: no sustituir pesos firmados por positivos
Los núcleos de momentos contienen diferencias de indicadores e integrales; la positividad global no da positividad término a término. Para posiciones relativas (h_i,k_i), si gcd(h_i,k_i)=1 para todos i, para cada p|H sea E_p={h_i/k_i mod p:p no divide k_i}, nu_p=|E_p|. [T-alg] La densidad de residuos admisibles para una variable f uniforme módulo rad(H) es prod_{p|H}(1−nu_p/p), por CRT. La equidistribución real de f en caminos NO se deduce de la identidad.
[P] Conservar una variable modular compartida por camino y una proyección diagonal; truncar inclusión-exclusión con W=exp(L^.80), E=exp(L^.90). Se propone error por camino fijo O(AB exp(−c L^.80)) condicionado al lema de equidistribución reforzado; falta controlar lista de caminos, factores de H, acumulación y ensamblaje firmado en los momentos. No se ha cerrado E2.

## 4. Límite científico
Incluso si E1 condicional y E2 se cerrasen, una cancelación o(pi(N)) de mu(N−p) no demuestra el criterio de criba H_lambda(s). Se requiere precisión en escala de casi-primos, y uniformidad para cada N, no un promedio. El método de amplificación y la corrección bilateral son frentes distintos. La investigación prioritaria es la cota unilateral de masa firmada; Goldbach no está resuelta.
