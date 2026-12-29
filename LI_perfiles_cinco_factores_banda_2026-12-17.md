# Pérdida de cinco factores: identidad exacta y estabilidad de sus fronteras

17 dic. 2026. Continuación del minorante cuadrático e11d896ce15686ab0ff20149346cfbfdcdd843b3. Conservamos p=N−n primo y el peso exacto de Chen w(n)=r_z(n)(1−ρ₁(n)/2), con z=N^(9/80), y=N^(221/600).

## 1. Identidad para las dos capas impares restantes

Escriba D(n)=Σ_{s|n,s²<n} μ(s), H(D)=D(D+2)/3. Si q=P⁻(n), n>1 libre de cuadrados, emparejamos s con qs para s|n/q. Solo queda s en el intervalo √n/q<s<√n; no hay igualdad porque n es libre de cuadrados. Estos s forman una anticadena: el cociente de dos comparables sería ≥q. El complemento s↦n/(qs) conserva la ventana. Si entra un factor individual, su complemento entra y no puede entrar otro subconjunto, pues o contiene ese factor o está contenido en su complemento. En las capas 5 y 7 el resultado es D=−2 y H=0 en este caso.

Para n=qabcd con q<a<b<c<d, defina E(u,v)=1_{max(u,v)<q min(u,v)}. Si no entra un singleton, D=2j, donde j es el número de biparticiones 2+2 que entran. Sus imbalances logarítmicos, en orden creciente, son |log(d/c)−log(b/a)|, log(d/c)+log(b/a), y esta última expresión más 2log(c/b). Por tanto,

    3H(D) = 8 E(ad,bc) + 16 E(ac,bd) + 24 E(ab,cd).

Si hay singleton, ninguna de las tres pruebas pasa, por la anticadena. Si qd≥√n, ninguna parte que contiene d en una bipartición 2+2 puede entrar, de modo que H=0. En soporte áspero, w=−3/2 o −1: dos factores ≥y serían imposibles ya que y²z³>N. Para n de siete factores, sin singleton, D=2(A−B), donde A cuenta biparticiones 2+4 de los seis factores restantes dentro de la ventana y B las 3+3, sin orden. Aquí w=−5/2, pues yz⁶>N. Esta fórmula no reemplaza A−B por A+B.

## 2. Banda de frontera: cota uniforme con el primo real

Sea L=log N, 0≤η≤1, y sea S(N) la serie singular de Goldbach. Fijada una de las tres pruebas para cinco factores, escriba ad frente a uv, renombrando los factores distintos de q y d. Para σ∈{−1,+1}, el conjunto de complementos n=qauvd con r_z(n)=1, p=N−n primo y

    |log(ad/(uv)) − σ log q| ≤ η L

tiene cardinal ≪ S(N) N (η+1/L)/L², uniformemente para cada N par grande. También vale para la masa ponderada absoluta de esta capa, pues |w H(D)|≤24. En particular, redondear las fronteras en O(1/L) en coordenadas normalizadas cuesta o(S(N)N/L²).

**Demostración.** Excluya p≤N^0.1 y p|N, a coste O(N^0.1+log N), que se absorbe. Con q,a,u,v fijos, d≤X=N/(qauv) y d∈[T N^(−η),T N^η] donde T=q^σ uv/a. La razón T/X es (u/u₀)², con u₀=√N/(v q^((1+σ)/2)). Si u>u₀N^(η/2), la banda está vacía. En otro caso sea M=min(X,TN^η); ignore M<z. Cribe conjuntamente d y N−(qauv)d en 1≤d≤M. Como (qauv,N)=1 en los términos no apartados y qauv es z-áspero e impar, los factores de criba hasta M^c (c fijo suficientemente pequeño <0.1) son exactamente los que dependen de N: una clase prohibida en 2 y en cada primo que divide N; dos en los demás. Ambas formas primas son mayores que M^c. La cota de Selberg del lema de corte fijo (8f26acfabe3bf0955ebc7a8f8a3867253b082982, §1, con longitud M) da O(S(N) M/L²), porque M≥z. No se aplica una cota asintótica para dos primos.

Fije ahora q,a,v. La suma armónica de u, con su factor M/X, se acota por la de

    1_{u≤u₀N^(η/2)} min(1,(u/u₀)² N^η)/u

sobre primos u≥z. Entre u₀N^(−η/2) y u₀N^(η/2) hay O(1+ηL) bandas diádicas, cada una con masa O(1/L). Por debajo del primer extremo, el factor cae geométricamente en bandas diádicas, con coste O(1/L) en total. Se pueden intersectar las bandas con [z,N] sin cambiar esas cotas, por Chebyshev. Los otros tres primos tienen cada uno masa armónica O(1) sobre [z,N]. Sustituir X=N/(qauv) da el resultado. La suma de las seis bandas (tres pruebas, dos signos) tiene el mismo orden. No se afirma aquí una desigualdad de compensación entre capas ni una cota de masa pequeña en todo el interior negativo.

## 3. Verificador exacto de las identidades de capas

```js
const pp=[11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n,53n,59n,61n,67n,71n,73n,1009n];
let cnt=[0,0]; let states=new Set();
function check(f){
  const q=f[0], n=f.reduce((s,p)=>s*p,1n), k=f.length, full=(1<<k)-1;
  let D=0, Dw=0, A=0, B=0, singleton=false;
  for(let a=0;a<=full;a++){
    let d=1n,h=0;for(let i=0;i<k;i++)if(a>>i&1){d*=f[i];h++;}
    if(d*d<n)D+=(-1)**h;
    if(!(a&1)&&d*d<n&&n<q*q*d*d){
      Dw+=(-1)**h;
      if(h===1)singleton=true;
      if(h===2)A++;
      if(h===3)B++;
    }
  }
  if(D!==Dw)throw Error('window');
  if(k===5){
    const [,a,b,c,d]=f,E=(u,v)=>Number(u<q*v&&v<q*u);
    const j=E(a*d,b*c),h=E(a*c,b*d),i=E(a*b,c*d);
    if(!(j>=h&&h>=i)||D*(D+2)!==8*j+16*h+24*i)throw Error('five');
    if(q*q*d*d>=n&&D*(D+2)!==0)throw Error('large factor');
    states.add(D);cnt[0]++;
  }else{
    if(singleton?D!==-2:D!==2*A-B)throw Error('seven');
    cnt[1]++;
  }
}
function rec(k,i,f){if(f.length===k){check(f);return;}
 for(let j=i;j<=pp.length-(k-f.length);j++)rec(k,j+1,[...f,pp[j]]);}
rec(5,0,[]);rec(7,0,[]);
console.log({cnt,states:[...states].sort((a,b)=>a-b)});
```
