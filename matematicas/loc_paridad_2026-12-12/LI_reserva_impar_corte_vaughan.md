# Reserva impar junto al corte Vaughan y posible aplicación

Resultado de Codex auditado por LUMINA, con una aplicación adicional de LUMINA. Mismos cortes, rectángulo con w₁ primo y f₂ realmente primo, y normalización A₀ que [la banda previa](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/5fd866b395bd14072aeff5a276261edf4974b88a). N par grande, r≤log^K N coprimo con N. No es una cota del residual total ni una prueba de Goldbach.

## Reserva nueva, aún no cargada
Sean T=N^.1642, U=N^.1648. Tome f₁=BC, con T<B≤N^.165, B cuadrado libre con número impar ≥3 de factores, P⁻(B)>N^.0009 y P⁻(C)>U. Todo divisor propio de B tiene exponente <.1641<T en escala log N. En particular todos sus primos están bajo T, y B es el producto único de los primos pequeños de f₁. Los j con Λ(j)≠0 y j>Y′=T están en C; como j>U, el corte max(T,Z′/j) vale T. La suma corta de μ sobre f₁/j es la de los divisores propios de B, igual a 1; la larga es −1. Así V(f₁)=−log C/log f₁≤−.834.

Para n=2,4,6, elija n primos distintos en (N^.0009,N^u], con u=.0545,.0328,.0234 respectivamente, y producto Q. El primo restante p está en (N^.1643/Q,N^.165/Q]; .1643−nu>u garantiza que es el mayor. Por Mertens las cotas inferiores de masa son log(u/.0009)^n/n! por log((.165−.0009n)/(.1643−.0009n)), más o(1). Superan .03619, .03027 y .00730 respectivamente: en total, para N grande, H_B≥.073. Las tres familias no se solapan por su número de primos.

Aplique criba inferior al cofactor C a nivel D=N^.334: Bd≤N^.499. `f(.334/.1648)>.045` da margen para un peso común, precribando con auxiliares de ambos signos como en [la construcción previa](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ccf349c8210debc1a948dced50af8bdfaec99c5f). Se usa la [transferencia bajo raíz](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/87d9d3675ad771038d9ecc28cb20b12cf7b2b4ec), con la multiplicidad τ(Bd) absorbida por Cauchy y el momento de divisores. La masa de los B que comparten un primo con H=Nrw₁m es O(N^−.0009): hay O(1) posibles primos de ese tamaño y la masa armónica de sus complementos queda acotada (a lo sumo .165/.0009 factores). Los cambios en factores locales debidos a B son 1+o(1). Abrir el producto en m por divisores e y aplicar BV a la segunda pata en r²w₂e, con cola para e>log^J N, da la misma constante de la banda anterior, ahora como igualdad asintótica por unidad de masa H_B: (14/5)e^−γ/.1648 por el producto local ∏_{ℓ∤Nr}(1+(ℓ−1)^−2), más o(1). En particular la constante es ≥9.5. La reserva es ≤−.025 A₀, pues .834·.045·9.5·.073>.026.

Disjunción: las celdas de ea7d9f8 y la ampliación a .0863 tienen a lo sumo dos primos hasta T. Los otros tres núcleos imponían un producto de tres primos menores que T con exponente por encima de .2454, .1918 o .187 respectivamente: no pueden dividir B≤N^.165.

## Aplicación opcional: banda .0863 a .0880
Añadir únicamente B=pq con ambos p,q en (N^.0829,N^.0880], distintos y al menos uno por encima de N^.0863, y P⁻(C)>U. El signo positivo y V≤.835 de la banda anterior no cambian. Con D=N^.3225, los módulos son ≤N^.4985, y F(D en escala log N, dividido por .1648)<1.83 en la notación de la criba. El principal por unidad de masa sigue <13.6 A₀. La masa nueva es la mitad de la diferencia de los cuadrados de log(.0880/.0829) y log(.0863/.0829), más o(1). El coste es <.0203 A₀. Si se elige cargar esta extensión contra la reserva impar, el balance de la nueva unión es ≤−.0047 A₀ (además del balance no positivo de la banda anterior). Es una opción, **no un gasto simultáneo** con otra aplicación de los .025. Los demás perfiles y E₃ siguen abiertos.

## Verificador de constantes
Los logaritmos usan atanh con cola acotada geométricamente, y γ se encierra con H_n−log n−1/(2n) y ese valor más 1/(12n²). La exponencial usa la cola 2/25! para 0≤γ≤1. Ejecutar con Node.

```js
const S=10n**18n,up=(a,b)=>(a+b-1n)/b;
function ln(a,b){const p=a-b,q=a+b;let l=0n,u=0n;
for(let i=1n;i<=699n;i+=2n){const x=2n*S*p**i,y=i*q**i;l+=x/y;u+=up(x,y);}
return [l,u+up(2n*S*p**701n,701n*q**699n*(q*q-p*p))];}
function ok(b){if(!b)throw Error('FAIL');}
function ef(x,hi){let y=S,z=S;for(let i=1n;i<=24n;i++){y=hi?up(y*x,S*i):y*x/(S*i);z+=y;}let k=1n;for(let i=1n;i<=25n;i++)k*=i;return z+(hi?up(2n*S,k):0n);}
const l2=ln(2n,1n);let h=0n;for(let j=1n;j<=1024n;j++)h+=S/j;
const gl=h-10n*l2[1]-up(S,2048n),gu=h+1024n-10n*l2[0]-S/2048n+up(S,12n*1024n**2n);
ok(28n*S*10000n>95n*1648n*ef(gu,true));
ok(2n*ef(gl,false)*ln(1692n,1648n)[0]*1648n*1000n>45n*3340n*S*S);
ok(2n*ef(gu,true)*1648n*100n<183n*3225n*S);
let ht=0n;
for(const [n,u,k,v] of [[2n,545n,2n,3619n],[4n,328n,24n,3027n],[6n,234n,720n,730n]]){
const a=ln(u,9n)[0],b=ln(1650n-9n*n,1643n-9n*n)[0];
ok(100000n*a**n*b>v*k*S**(n+1n));ht+=v;}
ok(ht>7300n);
ok(834n*45n*95n*73n>25n*10n**7n);
const A=ln(880n,829n)[1],B=ln(863n,829n)[0];
ok(10000n*835n*183n*136n*(A*A-B*B)<203n*2n*10n**6n*S*S);
console.log('PASS: reserva >.025; coste <.0203');
```
