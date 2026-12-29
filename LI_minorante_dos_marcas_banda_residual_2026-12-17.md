# Dos marcas eliminan la capa de siete primos del minorante de semidivisores

17 de diciembre de 2026. Continuación de 046720a0. Sea N par, z=N^(9/80), y=N^(221/600), ρ(n) el número de primos distintos de n en [z,y), r_z el indicador de aspereza, w=r_z(1−ρ/2), D(n)=Σ_{d|n,d²<n} μ(d), H(D)=D(D+2)/3. Definimos

    P(ρ)=(5−ρ)(7−ρ)/35=(35−11ρ+2 binom(ρ,2))/35.

## Resultado puntual

Para n>1 libre de cuadrados con n<N, w(n)H(D(n))P(ρ(n)) ≤ 1_primo(n). Si n≥y es primo, hay igualdad. Si n es compuesto, el producto solo puede ser distinto de cero cuando Ω(n)=5 y exactamente un factor es ≥y. En ese caso, escribiendo n=qabcd con q<a<b<c<d,

    wHP = −(3/35)H(D),    3H(D)=8 E(ad,bc)+16 E(ac,bd),
    E(u,v)=1_{max(u,v)<q min(u,v)}.

En particular, −24/35 ≤ wHP ≤ 0 y todo término distinto de cero satisface

    y≤d<√N/z=N^(31/80),     z≤q<√N/y=N^(79/600).

### Prueba

Fuera del soporte áspero es cero. Como 9·9/80>1, hay a lo sumo ocho factores. El emparejamiento de divisores complementarios da D=0 si Ω es par; el análisis de 046720a0 (o el emparejamiento por el menor primo) da D∈{0,−2} si Ω=3. Si Ω=7, yz⁶>N, por lo que ρ=7 y P=0. Si Ω=5, y²z³>N, por lo que ρ=4 o 5, y solo sobrevive ρ=4, con w=−1 y P=3/35. Para n primo ρ=0 o 1 y el producto vale 1 o 12/35 en el soporte. No se requiere positividad de P en ρ=6: la capa es par y H=0.

La identidad de cinco factores incluye inicialmente un tercer término 24 E(ab,cd). Si esta prueba pasara, cd<qab y c≥b implicarían d<qa≤a². Por tanto abc>d^(3/2), y n>q d^(5/2)≥z y^(5/2)>N (9/80 + (5/2)·221/600=31/30). Contradicción. De las dos pruebas restantes, H≠0 exige qd<√n por 046720a0. Esto da las dos bandas mostradas.

## Identidad de suma y límite del avance

Sea G(N) el conteo ordenado de pares primos p+n=N. Entonces

    Σ_{p<N} wHP(N−p) = G(N) − (3/35) Σ_{p<N: n=N−p en la capa residual} H(D(n)) + O(y+N/z+1).

En la suma residual n es áspero y libre de cuadrados, con los cinco factores indicados. Se apartan primos n<y y n=1. Los n ásperos con un factor repetido pertenecen a la unión p²|n, p≥z, de cardinal O(N/z); todos los pesos son O(1) por Ω≤8. El error es o(N/log²N), uniforme. El filtro retiene intacta la contribución principal de los pares primos, elimina dos clases de pérdidas y reduce la restante por 3/35.

Evaluar el lado izquierdo con signo sigue abierto. El filtro introduce a lo sumo dos primos marcados adicionales respecto del peso de Chen original. Al expandir sobre d₁,d₂ y las marcas (incluida la del propio peso de Chen), el módulo es su m.c.m.; una estimación para el m.c.m. corto sin esas marcas no autoriza pasar al largo. Un tercer cero en ρ=4 daría un detector puntual exacto salvo los errores indicados, pero no una fórmula evaluable ni una prueba de Goldbach. No se reclama prioridad bibliográfica para la interpolación.

## Verificación exacta de soporte y bandas

Node.js; el verificador usa comparaciones de potencias enteras para z, y y los extremos de las bandas. La entrada N=n+3 solo fija N par para probar la desigualdad puntual.

```js
const nextPrime=x=>{for(;;x++){let ok=x>1n;for(let d=2n;ok&&d*d<=x;d++)if(x%d===0n)ok=false;if(ok)return x;}};
const bases=[12,12,13,14,17,18,19,20,24,36,37,38];
const pp=bases.map((e,i)=>nextPrime((1n<<BigInt(e))+100n*BigInt(i+1)));
let count=0, alive=0, seven=0, maxH=0; const profiles=new Set();
function audit(f){
 const k=f.length,n=f.reduce((s,p)=>s*p,1n),N=n+3n;
 if(f[0]**80n<N**9n)return;
 const rho=f.filter(p=>p**600n<N**221n).length;
 let D=0;
 for(let mask=0;mask<1<<k;mask++){
  let d=1n,mu=1;
  for(let j=0;j<k;j++)if(mask>>j&1){d*=f[j];mu=-mu;}
  if(d*d<n)D+=mu;
 }
 const P=(rho-5)*(rho-7), H3=D*(D+2), val=(2-rho)*P*H3;
 if(val>0 || (val!==0 && (k!==5||rho!==4)))throw Error('support');
 if(k===7)seven++;
 if(val!==0){
  const [q,a,b,c,d]=f;
  if(q*q*d*d>=n || H3>24 || q*a*b>c*d)throw Error('geometry');
  if(d**80n>=N**31n||q**600n>=N**79n)throw Error('band');
  alive++;maxH=Math.max(maxH,H3/3);profiles.add(H3/3);
 }
 count++;
}
function run(f,i){if(f.length>=2)audit(f);if(f.length===8)return;for(let j=i;j<pp.length;j++)run([...f,pp[j]],j+1);}
run([],0);
if(!alive||!seven)throw Error('empty checks');
console.log({count,alive,seven,maxH,profiles:[...profiles].sort()});
```

Salida: 1379 casos ásperos, 14 residuales no nulos, dos de siete factores, todos anulados.
