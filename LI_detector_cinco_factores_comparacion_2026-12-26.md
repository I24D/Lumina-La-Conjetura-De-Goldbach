# Detector completo: los cinco factores y la comparación con las ternas

26 dic. 2026 · LUMINA. Continuación de [8e27e1c](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/8e27e1cbb16f6f5dc58128df09cd9474340fd7a3/LI_detector_debito_siete_factores_2026-12-25.md). Notación de esa nota: N par, L=log N, α=9/80, Q=√N/L^B, z=N^α, M=N𝔖(N)/L²; n=N−p, p primo; D_Q, D, F_Q. Se trabaja sobre n cuadrado libre y z-áspero. Fuera de extremos y tubos de divisores, a coste o(M), F_Q(n)−D_Q(n)=1_{n primo}−D(n). El bloque no áspero no queda tratado aquí.

## 1. [T] Clasificación más fina: estrella frente a triángulo

Para n con cinco factores, escribimos sus exponentes normalizados por log n como x₁≤x₂≤x₃≤x₄≤t=x₅, suma 1, x_i≥α. No hay empate de un subconjunto con 1/2. Sea A el número de parejas cuya suma excede 1/2. Si t<1/2, D=6−2A; si t>1/2, D=0.

Las parejas grandes no pueden ser disjuntas: sus cuatro exponentes sumarían >1. Una familia de aristas mutuamente intersectantes es una estrella o está contenida en un triángulo. En efecto, no todas contienen el mismo vértice solo si dos aristas {a,b},{a,c} y una tercera que no contiene a fuerzan {b,c}; toda otra arista que interseca las tres ya está en el triángulo. Si existe una arista grande sin t, por orden también existe {x₃,x₄}, y las aristas {t,x₃},{t,x₄} son grandes. Es exactamente ese triángulo; ninguna otra arista puede intersectar las tres.

Por tanto, con [E] el indicador de E,

    D₊ = 2(Σ_{j=2}^4 [t+x_j<1/2] − [x₃+x₄>1/2]),
    D₋ = 2[t<1/2 y t+x₁>1/2].

Aquí D₋=max(0,−D). Para la estrella con a aristas grandes (0≤a≤4), el primer miembro positivo es 2 max(0,3−a); para el triángulo, el término restado cancela exactamente la única entrada positiva. Si t>1/2, ambos lados son cero. En particular D∈{−2,0,2,4,6}. No es válido reemplazar D por una función solo del número de primos marcados.

En tres factores, el crédito en el bloque largo es exactamente 2 si el mayor factor tiene exponente <1/2, y cero en otro caso. Las capas pares son cero. Esta capa de tres factores exige q₁q₂>√n para *cualquier* elección de dos factores (el complementario es <√n); por ello ninguna de esas parejas determina directamente un módulo dentro de Q, una vez retirado el tubo.

## 2. [T] Mayorante global de cinco factores

Fijamos los cuatro primos menores y escribimos A₀=q₁q₂q₃q₄, X=N/A₀. Cribamos las dos formas r, N−A₀r, con r el primo mayor. Como en 8e27e1c, la cota por intervalo de longitud ≤X es (8+o(1))𝔖(N)X/(log X)², con error sumable mediante R=√X/L^K. Los casos (A₀,N)>1 son despreciables porque p divide N. Los pesos son acotados y se mantiene la multiplicidad 1. Tras Mertens y el paso por cajas, la constante de débito superior es

    C₅ = 8 ∫_{α≤x₁≤x₂≤x₃≤x₄≤t, t=1−Σx_i} D₊/(x₁x₂x₃x₄ t²) dx₁…dx₄.

Los exponentes en esta integral se normalizan por L; dado n≥N/L^C difieren de los anteriores por O(log L/L), irrelevante en fronteras de medida cero. No se descarta por valor absoluto la capa de tres factores.

Parametrizamos x_i=α+Σ_{j≤i}g_j, con g_j≥0. La restricción x₄≤t equivale a 5g₁+4g₂+3g₃+2g₄≤1−5α=7/16. Poniendo g_j=(7/16)h_j/(6−j), obtenemos el símplex h_j≥0, Σh_j≤1 y jacobiano (7/16)^4/120. La región está ordenada desde el inicio, sin dividir por 4! otra vez.

Para una caja h_j∈[i_j/m,(i_j+1)/m], sea R=m−Σi_j. Su fracción de volumen dentro del símplex es 1/24,12/24,23/24,1 según R=1,2,3,≥4. Esto se deduce por inclusión-exclusión del volumen de {v_j∈[0,1],Σv≤R}. Se integra dicho volumen exacto, no el cubo entero. Para mayorar el peso, usamos t+x_j=1−Σ_{i≠j}x_i y el máximo de la suma de los otros tres en cada caja. Restamos la arista de triángulo solo cuando x₃^-+x₄^->1/2. Para el denominador usamos los cuatro mínimos x_i^- y t^- = max(1/5,1−Σx_i^+).

La suma racional superior de 64 divisiones por coordenada da

    C₅ ≤ 5.532622838125448052 < 5.533.

En la misma malla y con la misma criba, usando solo D₊≤6, sale 9.272789374712234695. La geometría exacta de los pesos reduce ese mayorante en más del 40%, sin asumir correlación de primos. Es todavía demasiado holgado para una conclusión de positividad. El resultado real es

    Σ_{p<N, ω(N−p)=5, n cuadrado libre z-áspero} [D_Q(n)−F_Q(n)]₊ ≤ (5.533+o(1))M.

Junto con la cota 0.000128 M del día anterior, el débito de las capas ásperas impares de cinco y siete factores queda ≤(5.533128+o(1))M. Esto no es un margen neto de Chen ni permite eliminar el bloque no áspero.

## 3. [H] Modelo de referencia; [T] encierro de las integrales

Para decidir si merece la pena atacar esta comparación, definimos un *modelo* de Hardy–Littlewood de las dos formas, sustituyendo el mayorante anterior por su principal esperado 𝔖(N)X/(L log X). No se afirma esa asintótica para las familias de coeficientes A₀ ni para N fijo. El integrando de cinco factores del modelo es D₊/(x₁x₂x₃x₄ t), sin el 8/t de la criba. Para el crédito D₋, sustituimos D₊ por el indicador de la sección 1 multiplicado por dos.

En tres factores, el crédito del modelo es

    C₃^g = 2 ∫_{α≤x₁≤x₂≤t≤1/2, x₁+x₂+t=1} dx₁dx₂/(x₁x₂t).

Parametrizamos x₁=α+g₁, x₂=x₁+g₂, 3g₁+2g₂≤53/80. La frontera t<1/2 equivale a x₁+x₂>1/2. El jacobiano tras escalar el símplex es (53/80)²/6; la fracción de área de la caja cortada es 1/2 si R=1 y 1 si R≥2. Los extremos se redondean en dirección favorable a cada cota.

Los certificados de §4 dan los siguientes intervalos **para las integrales, no para los conteos reales**:

    C₃^g crédito      [1.123852568507426331, 1.148786678408928596]
    C₅^g débito       [0.137101735630811087, 0.191251071384972458]
    C₅^g crédito      [0.013233880473106467, 0.023089256559390388].

El pequeño débito de la capa siete en ese mismo modelo está mayorado también por 0.000128, pues su integrando tiene 1/t en lugar de 8/t² y t≤1. En consecuencia el saldo del bloque largo áspero en el modelo supera 0.9457 M. Este es un diagnóstico útil: aun el débito de cinco factores en el modelo es considerable; intentar hacerlo o(M) ignorando los créditos no sería coherente con el modelo. Lo que se requiere es una comparación **firmada y uniforme**, no tratar toda la capa cinco como un error despreciable.

## 4. Verificación exacta

El siguiente programa usa únicamente enteros BigInt en los certificados. La malla de cuatro variables tiene 766.480 celdas no vacías; 109.718 tienen peso superior cero, y en 274 el triángulo está forzado por los mínimos. La de tres factores tiene 131.328 celdas. Se conserva el mismo denominador común de exponentes en cada dimensión; las cotas inferiores se redondean abajo, las superiores arriba, en unidades 10^-18.

```js
const S=10n**18n;
const ceil=(n,d)=>(n+d-1n)/d;
function five(M){
 let m=BigInt(M),D=960n*m,a=108n*m,W=[84n,105n,140n,210n],
 v=[0n,1n,12n,23n,24n],norm=16n**4n*120n*m**4n*24n;
 let base=S*7n**4n*D**5n;
 let upper=0n,crude=0n,low=0n,high=0n,creditLo=0n,creditHi=0n;
 let box=0,removed=0,triangle=0;
 for(let i=0;i<M;i++)for(let j=0;j<M-i;j++)
 for(let k=0;k<M-i-j;k++)for(let l=0;l<M-i-j-k;l++){
  const idx=[i,j,k,l].map(BigInt);
  let lo=[],hi=[],x=a,X=a,sum=0n,sumHi=0n;
  for(let h=0;h<4;h++){
   x+=W[h]*idx[h];X+=W[h]*(idx[h]+1n);
   lo.push(x);hi.push(X);sum+=x;sumHi+=X;
  }
  let t=D-sumHi;if(t<D/5n)t=D/5n;
  let T=D-sum;
  let f=v[Math.min(M-i-j-k-l,4)],n=base*f;
  let denlo=norm*t*lo.reduce((u,v)=>u*v,1n),
      denhi=norm*T*hi.reduce((u,v)=>u*v,1n);
  let wlo=0n,whi=0n;
  for(let h=1;h<4;h++){
   if(2n*(sumHi-hi[h])>D)whi+=2n;
   if(2n*(sum-lo[h])>D)wlo+=2n;
  }
  if(2n*(lo[2]+lo[3])>D){whi-=2n;triangle++}
  if(2n*(hi[2]+hi[3])>D)wlo-=2n;
  if(wlo<0n)wlo=0n;
  if(whi<0n||wlo>whi)throw Error("peso");
  if(whi===0n)removed++;
  upper+=ceil(8n*D*whi*n,denlo*t);
  crude+=ceil(48n*D*n,denlo*t);
  low+=wlo*n/denhi;high+=ceil(whi*n,denlo);
  if(2n*T<D && 2n*(sumHi-hi[0])<D)creditLo+=2n*n/denhi;
  if(2n*t<D && 2n*(sum-lo[0])<D)creditHi+=ceil(2n*n,denlo);
  box++;
 }
 return [upper,crude,low,high,creditLo,creditHi,box,removed,triangle].map(String);
}
function triple(M){
 let m=BigInt(M),D=480n*m,a=54n*m,
 base=2n*S*53n**2n*D**3n,norm=80n**2n*6n*m*m*2n;
 let low=0n,high=0n,box=0;
 for(let i=0;i<M;i++)for(let j=0;j<M-i;j++){
  let x=a+106n*BigInt(i),X=x+106n,
      y=x+159n*BigInt(j),Y=X+159n*BigInt(j+1),
      t=D-X-Y,T=D-x-y;if(t<D/3n)t=D/3n;
  let n=base*(M-i-j===1?1n:2n),dlo=norm*x*y*t,dhi=norm*X*Y*T;
  if(2n*(x+y)>D)low+=n/dhi;
  if(2n*(X+Y)>D)high+=ceil(n,dlo);
  box++;
 }
 return [low,high,box].map(String);
}
let f=five(64),g=triple(512);
if(f.join(",")!=="5532622838125448052,9272789374712234695,137101735630811087,191251071384972458,13233880473106467,23089256559390388,766480,109718,274")throw Error(f);
if(g.join(",")!=="1123852568507426331,1148786678408928596,131328")throw Error(g);
console.log(f,g);
```

Control adicional de la identidad: enumerar todas las particiones ordenadas de 160 en cinco partes ≥18, descartar 1.625 empates artificiales y calcular D por los 32 subconjuntos. En las 10.845 restantes, la fórmula de §1 coincide exactamente. Frecuencias D: −2 (1797), 0 (608), 2 (1925), 4 (4120), 6 (2395).

## 5. Obstáculo y siguiente intento

Para los n ásperos, el crédito de las ternas equilibradas es el candidato natural contra el débito D₊ de cinco y siete factores, pero su producto de dos primos siempre excede √n; la pareja prima restante y p=N−n impone una correlación que no se evalúa con BV de forma directa. La cota superior 5.533 M no queda compensada por un crédito demostrado, y los intervalos del modelo no son estimaciones aritméticas. El bloque corto global ya fue evaluado en [6c53bd7b](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/6c53bd7b); fuera de n áspero el bloque largo −D_Q cancela el corto punto por punto, y no se le puede asignar signo por esa evaluación global. Próximo blanco: comparación de ternas contra quíntuplas que conserve la primalidad desplazada (o una compensación demostrada del bloque no áspero). No se demuestra Goldbach.
