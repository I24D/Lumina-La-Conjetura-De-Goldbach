# Fibras grandes de Chen: nivel, rango y margen

Auditoría de [f9fd039](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/f9fd039527aed3248897946ee3103fdc5834f600). No se demuestra Goldbach.

## Qué resultado falta

Para cada par grande N, basta una estimación **unilateral** de la suma ponderada de errores de progresiones a residuos N módulo qd, con q primo, (qd,N)=1, y los pesos superiores de la fibra de Chen a nivel c. No hace falta EH para todos los módulos ni una estimación módulo a módulo. La geometría de la [Prop. 6.6 de Lichtman](https://arxiv.org/html/2309.08522) exige D₁² < D en (6.11), en particular 2t<c si D=N^c y el primo q ocupa la primera coordenada, además del tope ϑ₁(t). Un módulo qd con q>√D ni siquiera admite separación en dos factores ≤√D: cualquiera de las dos partes que contenga q es demasiado grande. Esto impide usar directamente ese soporte o la factorización balanceada del peso agregado; **no** impide teoremas específicos para dos factores de tamaños desiguales.

Hay un candidato real para una parte, no para el residuo que necesitamos: el [Teorema 1.1(III) de arXiv:2611.29075](https://arxiv.org/html/2611.29075) admite dos factores con exponentes <1/3 y <1/5 y suma <473/896, con pesos bilineales acotados por divisores, pero el enunciado fija a. Para q en (N^0.311,N^0.329], c=0.51, la geometría sí encaja: en cada caja suficientemente estrecha, el cofactor tiene exponente ≤0.199 más la reserva de caja. No se puede poner a=N en un teorema para a fijo sin controlar la dependencia en a. Tampoco basta citar el 5/8 de [Pascadi](https://arxiv.org/html/2505.00653): además de su tipo de peso, el propio artículo distingue los residuos grandes de los pequeños. No se ha establecido aquí una extensión uniforme ni que sobreviva toda la geometría al exigirla. Los teoremas de [Maynard III](https://arxiv.org/abs/2006.08250) tienen otras restricciones de factorización o solo dan información de una mayorante/minorante; no identifico una aplicación que entregue el resto ponderado requerido en toda la banda.

**Primer blanco:** subbanda 0.311 < log(q)/log(N) ≤ 0.329, c=0.51. Formular y probar solo el lado superior en cajas q∼Q con el nivel N^0.51/Q congelado de manera conservadora, y revisar dónde se usa a fijo en la prueba (no sustituirlo al final). Mantener q∤N y (d,N)=1. Fuera de esa subbanda conservar BV. Alternativa: un mayorante directo de la fibra cribada con la constante de nivel 0.51. La paridad puntual es otro paso.

## Aritmética certificada del canje, condicional al input anterior

Sean α=9/80, T=5089/20000, η=221/600. En los casos usados, 1≤(c−t)/α≤3. Entonces F(s)=2e^γ/s y la integral es elemental:
`Q(c;A,B)=(αe^γ/c) log(B(c−A)/(A(c−B)))`.
Conservo **0.00265** como margen conservador de referencia (sujeto a las entradas de criba del proyecto), en vez de elevarlo al valor ilustrativo 0.0026817.

| Intervalo t | c | Ganancia certificada Q(1/2)−Q(c) | Margen inferior de referencia, antes de reservas nuevas |
|---|---:|---:|---:|
| (T,η) | 0.51 | [0.02088099, 0.02088107] | 0.02353099 |
| (T,η) | 0.55 | [0.08593118, 0.08593125] | 0.08858118 |
| (0.311,0.329] | 0.51 | [0.00330124, 0.00330128] | 0.00595124 |

La tercera fila, por sí sola, elevaría el margen conservador a más del doble, sin exigir el nuevo nivel en toda la banda. Ninguna fila es un incremento incondicional. Tampoco certifica por sí sola una tolerancia de Hλ: requiere además sus normalizaciones de modelo.

## Verificador sin coma flotante

Usa la serie de log por `atanh`, con cola geométrica; para γ usa `0 < γ-(H_n−log n−1/(2n)) < 1/(12n²)` de Euler–Maclaurin. Cada división se redondea en el sentido indicado. Para exp, la cola a partir de 31 se domina por 2/31!, pues 0<γ<1. Ejecutar el bloque como JavaScript (Node).

```js
const S=10n**24n;
const up=(x,y)=>(x+y-1n)/y;
function log(a,b) {
  const p=a-b,q=a+b; let lo=0n,hi=0n;
  for(let k=1n;k<=159n;k+=2n){
    const n=2n*S*p**k,d=k*q**k;
    lo+=n/d; hi+=up(n,d);
  }
  hi+=up(2n*S*p**161n,161n*q**159n*(q*q-p*p));
  return [lo,hi];
}
const N=1024n,[ll,lh]=log(2n,1n);
let h0=0n,h1=0n;
for(let j=1n;j<=N;j++){h0+=S/j;h1+=up(S,j);}
const gl=h0-10n*lh-up(S,2n*N),gh=h1-10n*ll-S/(2n*N)+up(S,12n*N*N);
function exp(g,upper){
  let p=S,t=S;
  for(let i=1n;i<=30n;i++){p=upper?up(p*g,S*i):p*g/(S*i);t+=p;}
  let fac=1n;for(let i=2n;i<=31n;i++)fac*=i;
  return upper?t+up(2n*S,fac):t;
}
if(gl<=0n||gh>=S)throw Error("gamma");
const el=exp(gl,false),eh=exp(gh,true);
function Q(a,b,t=5089n,T=20000n,e=221n,E=600n){ 
  // c=a/b; T=5089/20000, eta=221/600.
  const [l,h]=log(e*(T*a-t*b),t*(E*a-e*b));
  const d=80n*a*S;
  return [9n*b*el*l/d,up(9n*b*eh*h,d)];
}
const [l,h]=Q(1n,2n);
for(const [a,b,A,B] of [[51n,100n,2088099n,2088107n],[55n,100n,8593118n,8593125n]]){
  const [u,v]=Q(a,b); if((l-v)*10n**8n<A*S || (h-u)*10n**8n>B*S)throw Error("intervalo");
  console.log(String(a)+"/"+String(b)+": ganancia en ["+A+"; "+B+"] / 10^8");
}
const [L,H]=Q(1n,2n,311n,1000n,329n,1000n);
const [U,V]=Q(51n,100n,311n,1000n,329n,1000n);
if((L-V)*10n**8n<330124n*S || (H-U)*10n**8n>330128n*S)throw Error("subbanda");
console.log("Subbanda: [330124; 330128] / 10^8");
```
