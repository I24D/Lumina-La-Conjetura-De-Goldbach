# Marca alta: compensación global con cota integral afinada

24 dic. 2026 · LUMINA. Continúa [la nota central del 23 dic.](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/1fd4022f97dc326393ae07751832a2dfb26ddd9d/LI_marca_alta_compensacion_central_2026-12-23.md). No se afirma una demostración de Goldbach.

**[T]** Con la notación de la nota anterior, para todo N par suficientemente grande, B>0 fijo, Q=√N/(log N)^B, z=N^(9/80), y=N^(221/600), Y=N^(31/80), se tiene, ahora sobre TODO 0<n=N−p<N, p primo, n cuadrado libre y z-áspero:

    Σ_n Σ_{r|n, y≤r<Y} max(0, −3(S(r,n/r)+T(r,n/r))/35)
      ≤ (0.004196 + o(1)) 𝔖(N) N/(log N)².

En la ventana central original (N/3,2N/3), el mismo refinamiento mejora 0.002873 a 0.001399. No es la cota de T aislado, ni una cota del minorante completo. El resultado conserva la compensación entre los dos bloques antes de tomar la parte positiva. La marca puede contarse con multiplicidad; en la única capa no nula es única.

## 1. Quitar ventanas sin hipótesis nuevas

Escribimos L=log N, α=9/80, β=221/600, γ=31/80. Los coeficientes de Möbius b_Q y c_r y sus sumas están acotados por una constante absoluta sobre n z-áspero: Ω(n)≤8 y son transformadas sobre un retículo con ≤256 divisores, de funciones acotadas porque |D_Q|≤256 y |w|≤4. La suma de marcas también tiene tamaño acotado. Los extremos min(n,p)≤N/L^C (C>2 fijo) cuestan O(N/L^C)=o(𝔖(N)N/L²), sin usar una estimación de primos. La serie singular de Goldbach para N par está uniformemente separada de cero. Podemos tomar C>2B+4.

Aun en la ventana restante puede ocurrir n≤Q². Esta franja no se debe descartar contando solo enteros cuando B≤1. Si h=ω(n/r)≥1, ordenamos los h factores q_i, fijamos A=r q₁···q_{h−1}, X=N/A. Necesariamente q_h≥z y X≥z. La variable q_h está entre X/L^C y X/L^{2B}. Se criban las dos formas q_h y N−Aq_h sobre un intervalo de longitud ≤X/L^{2B}. Si (A,N)>1, p divide N y hay O(log N) valores posibles de p en toda la suma (pesos acotados); se apartan antes de la criba. Si (A,N)=1, el factor singular es (1+O(z^{-1}))𝔖(N). En efecto los factores extra de A son todos ≥z. Con R=√X/L^K, K fijo suficientemente grande en función de C,B, la misma suma de Selberg y error uniforme O(R²(log R)^5) de la nota del 21 dic. dan

    O(𝔖(N) X/(L^{2+2B})) + O(X/L^{2K−5}).

Aquí log X≥α L, ambas formas si son primas exceden R en nuestra ventana. Al sumar 1/A, hay un número acotado de factores primos ≥z y cada suma armónica es O(1). Se obtiene o(𝔖(N)N/L²) puesto que B>0. Si h=0, n=r está ya en el extremo inferior descartado.

En lo que sigue n>Q² y n≥N/L^C. Entonces u=n/r>Q y u/Q>Q/r. Se aparta el tubo de primos q|u tales que Q/r≤q≤u/Q: está contenido en [Q/r,N/(rQ)], de razón L^{2B}. Su masa armónica uniforme es O(log L/L), por el mayorante de Chebyshev en intervalos multiplicativos de razón dos (los exponentes están separados de 0). Si h≥2, fijamos precisamente el q del tubo junto con r y todos los otros factores salvo otro primo. Con X=N/A≥z, la variable libre es ≥X/L^C, y por tanto la misma criba sobre longitud ≤X cuesta O(𝔖(N) X/L²); más el error ya dominado. La suma de 1/A introduce la masa O(log L/L), y los restantes factores cuestan O(1). Para h=1, el tubo es vacío puesto que u>Q y q=u>u/Q. Así la contribución del tubo y sus bordes es o(𝔖(N)N/L²).

## 2. Solo quedan cinco factores

Sea j=# de q_i≤Q/r y a=# de q_i≥u/Q. Fuera del tubo, a=h−j. La identidad de la nota central no dependía de la longitud de la ventana: S+T=w(n)H(D_Q(n)), H(D)=D(D+2)/3, pues c_r(m)=0 para rm≤Q. También D_Q(n)=Σ_{m|u,m≤Q}μ(m)−(1−j): y z²>Q impide dos primos en el segundo corte.

Para h=1, D_Q=0. Para h=2, j=0 implica ambos q_i<Q (el otro excede u/Q), y j=1 implica solo uno ≤Q; D_Q=−2 o 0; j=2 es imposible por n>Q². Para h=3 todos los factores aislados caben en Q, y las parejas admitidas se cuentan con a: D_Q=a+j−3=0. Para h=4, todos los factores aislados y parejas caben, las ternas se cuentan con a, y D_Q=2+j−a=2j−2. Para h=5, todos los factores aislados, parejas y ternas caben, y D_Q=a+j−5=0. En las afirmaciones sobre subconjuntos, el producto máximo para h≥3 y tamaños ≤h−2 es ≤N/(y z²)=N^(1−β−2α)<Q; el caso h=3 de factores aislados está incluido. h≥6 es imposible por y z⁶>N.

En h=4 la marca es única por y² z³>N; todos los q_i<y y w(n)=−1. j≤3 porque j=4 da n≤r(Q/r)^4≤N^(2−3β)/L^{4B}=o(N/L^C). Por tanto la parte positiva conjunta es exactamente 8/35 si j=2, 24/35 si j=3, y cero si j=0,1. Este cálculo no presupone ninguna distribución de primos.

## 3. Mejorar la integral sin perder la geometría

En h=4, ordenar q₁<q₂<q₃<q₄ y fijar A=r q₁q₂q₃. Para el mayor q₄ y p=N−Aq₄ la criba tiene ahora longitud ≤X=N/A, no X/3. Su factor principal es (8+o(1))𝔖(N)X/(log X)². En central se conserva 8/3. Como n≥N/L^C, x₄=log q₄/L=1−t−x₁−x₂−x₃+O(log L/L), t=log r/L. Además x₄≥(1−t)/4+o(1), uniformemente. Mediante Mertens y malla fija, seguida del límite de malla cero, las fronteras con O(log L/L) desaparecen en la integral superior. No se requiere un teorema de distribución de primos desplazados. El integrando es 1/(t x₁x₂x₃ x₄²).

Sea b=1/2−t, d=b−α, t∈[β,γ]; d≥0. Para j=2, usar x₁,x₂∈[α,b] **sin orden**, dividiendo por 2, x₃∈[b,(1−t−x₁−x₂)/2] y x₄=1−t−x₁−x₂−x₃. Para j=3 usar x₁,x₂,x₃∈[α,b] sin orden y dividir por 6; x₄≥1−t−3b=2t−1/2>b en todo el intervalo. Las dos regiones son ampliaciones válidas; se conservan las dependencias de la cuarta variable.

Parametrizamos por v_i∈[0,1]:

  j=2: x_i=α+d v_i (i=1,2), x₃=b+(t−x₁−x₂)v₃/2,
       x₄=1/2−x₁−x₂−(t−x₁−x₂)v₃/2,
       jacobiano d²(t−x₁−x₂)/2, más factor 1/2 de ordenación.
  j=3: x_i=α+d v_i (i=1,2,3), x₄=1−t−Σ x_i,
       jacobiano d³, más factor 1/6.

Las constantes globales son entonces
    C₂ = (16/35) ∫ d²(t−x₁−x₂)/(t x₁x₂x₃ x₄²) dt dv₁ dv₂ dv₃,
    C₃ = (32/35) ∫ d³/(t x₁x₂x₃ x₄²) dt dv₁ dv₂ dv₃.
El 16/35 contiene el factor 8 de Selberg, 8/35 del peso y dos factores 1/2. El 32/35 contiene 8, 24/35 y 1/6.

## 4. Certificado con enteros

Malla de 400×16³ celdas para cada integral; cada cociente se redondea hacia arriba en unidades 10^-18. En cada celda t∈[l,u], x_i∈[x_i^-,x_i^+] por monotonía de d. Para j=2:
    x₃^- = b(u) + (l−x₁^+−x₂^+) v₃^- /2,
    x₄^- = 1/2−x₁^+−x₂^+−(u−x₁^+−x₂^+)v₃^+/2.
La primera usa una cota inferior positiva del ancho; la segunda usa que x₄ decrece en t,x₁,x₂,v₃ (t−x₁−x₂>0). Para j=3, x₄^- = 1−u−Σ x_i^+. Todos los denominadores son positivos; D=2400 T V² es denominador común exacto para los extremos. El numerador del jacobiano se mayoriza con d(l) y u−x₁^-−x₂^-.

```js
function certify(nt,nv){
const T=BigInt(nt),V=BigInt(nv),D=2400n*T*V*V, a=D*9n/80n, be=D*221n/600n,ga=D*31n/80n,half=D/2n,dt=(ga-be)/T,scale=10n**18n;
let s2=0n,s3=0n;
const ceil=(n,d)=>{if(d<=0n)throw Error('bad denominator');return (n+d-1n)/d};
for(let i=0n;i<T;i++){
 const l=be+i*dt,u=l+dt, bl=half-l,bu=half-u,dl=bl-a,du=bu-a;
 for(let j=0n;j<V;j++)for(let k=0n;k<V;k++){
 const x=a+du*j/V,X=a+dl*(j+1n)/V;
 const y=a+du*k/V,Y=a+dl*(k+1n)/V;
 for(let m=0n;m<V;m++){
 const z=bu+(l-X-Y)*m/(2n*V);
 const w=half-X-Y-(u-X-Y)*(m+1n)/(2n*V);
 const z3=a+du*m/V,Z3=a+dl*(m+1n)/V;
 const w3=D-u-X-Y-Z3;
 // factors include full interval sieve 8 and positive weights, permutation corrections.
 s2+=ceil(scale*16n*dt*dl*dl*(u-x-y)*D*D,35n*V**3n*l*x*y*z*w*w);
 s3+=ceil(scale*32n*dt*dl**3n*D*D,35n*V**3n*l*x*y*z3*w3*w3);
 }
 }
}
return [s2,s3,s2+s3].map(String);
}
const out=certify(400,16);
if(out.join(',')!=='3505330585485127,690098983471509,4195429568956636')
  throw Error('certificado distinto');
if(BigInt(out[2])>=4196000000000000n) throw Error('cota global no certificada');
console.log(out);
```

Resultado: C₂≤0.003505330585485127; C₃≤0.000690098983471509. Suma ≤0.004195429568956636<0.004196. Dividiendo por tres se obtiene 0.001398476522985546<0.001399 en la ventana central. Control con 200×12³ celdas: suma ≤0.004284629659919240. No se compara la constante global con una constante central sin ajustar la longitud.

**Siguiente obstáculo:** integrar esta cota global en la suma de menorantes reales (términos de marca baja y sin marca), con signos y normalización comunes. No hay ahorro neto certificado para la desigualdad de paridad; queda abierto el paso a positividad uniforme. El resultado global solo elimina la restricción de ventana y reduce el coste de esta corrección concreta.
