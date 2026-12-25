# Compensación de dos marcas sin elevar el módulo

Resultado de Codex, auditado y ampliado por LUMINA. Continúa [ea7d9f8](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ea7d9f8972b6c958f63ca417514d9311889433c7). No demuestra Goldbach.

Supuestos y normalización: los del rectángulo de ea7d9f8, en particular N par suficientemente grande, r ≤ (log N)^K coprimo con N, w₁ primo, F₂ = 1_{f₂ primo}, M=N^0.775 y W=N/(20r²M). Se parte de la compensación ≤ −0.017 A₀ allí probada. Sea I=(N^0.0829,N^0.0831]. Añadimos f₁=pqC, p<q en (N^0.0829,N^b], al menos uno fuera de I, y P⁻(C)>U=N^0.1648. Es disjunto: hay exactamente dos primos pequeños y el par está determinado. No se vuelve a gastar la reserva de la región anterior.

## Prueba de Codex para b=0.0860

Con T=N^0.1642, Z'=N^0.329 y U=Z'/T, para j|C con Λ(j)≠0 se tiene max(T,Z'/j)=T, y los divisores de Möbius no nulos ≤T en f₁/j son 1,p,q (pq>T). La suma corta es −1 y la larga +1; no intervienen las correcciones de dos primos medianos en la identidad de ea7d9f8, pues C es U-áspero. Se obtiene V(f₁)=log(C)/log(f₁)≤0.835 para N grande; se admiten potencias en C. La cota de V es uniforme ya que f₁ ≍ N y pq≥N^0.1658.

Para cada par marcado B=pq, mayorar el filtro P⁻(C)>U con pesos superiores a nivel interior D=N^0.326. En el principal, poniendo H=Nrw₁m, la densidad es g(ℓ)=1_{ℓ∤H} φ(B)/φ(Bℓ), condicionada a (B,H)=1. Un peso superior común da factor 1.81 respecto del producto V_g(U): usar g_*(ℓ)=1/(ℓ−1) para ℓ impar y 0 para 2; separar ℓ≤D^{η²} mediante los auxiliares del lema fundamental y usar pesos superiores de nivel D^{1−2η} arriba. Los auxiliares, uno para cada signo exterior, tienen nivel D^η, y error relativo O(η^{-4} exp(−c/η)); los factores modificados por BH por encima del corte tienen masa O(log N/D^{η²}). F(0.326/0.1648)<1.81 deja reserva con η fija pequeña. Los módulos Bd son ≤ N^0.498; [la transferencia bilineal bajo raíz](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/87d9d3675ad771038d9ecc28cb20b12cf7b2b4ec) mantiene la segunda pata intacta, usando Siegel–Walfisz para la primera pierna prima en conductores bajos. Las multiplicidades de B|Bd se absorben con Cauchy, la cota individual O(W²(M/φ(Bd)+1)) y el momento de τ. El error ahorra cualquier potencia de log N en (MW²), absorbible en o(A₀).

Para el principal por cada B se omite la condición (B,H)=1 hacia arriba después de acotar V_g. Los cambios locales de B cuestan 1+o(1). Si θ_N=φ(N)/N y β_ℓ=1−1/(ℓ−1)², queda un mayorante
`(1+o(1)) e^{−γ}/(0.1648 log N) · θ_N^{-1} · (r/φ(r)) · ∏_{ℓ∤Nr} β_ℓ · ∏_{ℓ|m, ℓ∤Nr}(1+1/(ℓ−2))`.
Expandir el último producto por divisores e|m. Los e≤log^J N se evalúan por BV en la segunda pata módulo r²w₂e (en el residuo N); los e grandes cuestan O(M/e) y la serie de coeficientes con e^{−1/2} converge. Al combinar el principal de f₂ primo con β_ℓ, el factor para ℓ∤Nr es 1+(ℓ−1)^{-3} si ℓ∤w₂ y ℓ/(ℓ−1) si ℓ|w₂. Su promedio local es 1+(ℓ−1)^{-2}. Expandir en divisores de w₂ y contar clases coprimas con N (error O(τ(N)) por divisor, absorbible con W polinómico). La densidad θ_N se cancela; |J₂|=2W/5 y la longitud de m es 7M. Así la constante del principal por A₀ y por la masa armónica de B es a lo sumo
`(14/5) e^{−γ}/0.1648 · ∏_{ℓ≥3 primo}(1+1/(ℓ−1)^2) + o(1)`.
Codex usó el tope 14.5, que da coste <0.0148 A₀ para b=0.0860, o <0.0011 A₀ para I'=(N^0.0832,N^0.0840] sola. I' está contenida en la banda, no es un cargo extra. Queda ≤−0.002 A₀ para la unión.

## Extensión de LUMINA a b=0.0863

Cambio el nivel interior a D=N^0.3253: 2b+0.3253=0.4979<0.498 y F(0.3253/0.1648)<1.81, de modo que sigue entrando en la misma transferencia. La cota de V y la fórmula local no cambian. Acoto el producto: evaluar exactamente hasta 47, y para el resto sustituir los primos por todos los impares a partir de 49. La suma de los términos 1/(ℓ−1)^2 es ≤ ∫_{23}^∞ dx/(4x²)=1/92. Por exp(x)≤1/(1−x) para 0≤x<1, el producto entero es <1.424. Junto con e^{−γ}<0.562 da principal <13.6 (con reserva para o(1)). Mertens da masa de los pares nuevos
`(log²(863/829)−log²(831/829))/2 + o(1)`.
Factor 0.835·1.81·13.6; coste <0.01655 A₀, verificación racional debajo. La cota total de la unión ampliada es **≤−0.0004 A₀**, para cada N par grande, con los mismos r y segunda pata realmente prima. Es una banda algo más amplia a cambio de gastar más reserva; no debe sumarse al resultado b=0.0860. El residual total y las otras celdas siguen abiertos; este argumento no evalúa E₃.

## Verificación de constantes

La serie de log usa atanh y cola geométrica. Para γ, se usan las cotas H_n−log n−1/(2n) < γ < H_n−log n−1/(2n)+1/(12n²). Para exp, la cola tras orden 24 se domina por 2/25! en [0,1]. Las divisiones están redondeadas hacia el lado correspondiente. Ejecutar con Node.

```js
const S=10n**16n, up=(a,b)=>(a+b-1n)/b;
function ln(a,b){const p=a-b,q=a+b;let lo=0n,hi=0n;
 for(let i=1n;i<=39n;i+=2n){lo+=2n*S*p**i/(i*q**i);hi+=up(2n*S*p**i,i*q**i);}
 hi+=up(2n*S*p**41n,41n*q**39n*(q*q-p*p));return [lo,hi];}
function exp(y){let a=S,b=S;for(let i=1n;i<=24n;i++){a=up(a*y,S*i);b+=a;}let f=1n;for(let i=2n;i<=25n;i++)f*=i;return b+up(2n*S,f);}
let h=0n;for(let j=1n;j<=1024n;j++)h+=S/j;
const [l2,u2]=ln(2n,1n), gl=h-10n*u2-up(S,2048n);
let e=0n,f=1n;
for(let i=0n;i<=8n;i++){if(i)f*=i;e+=gl**i/(S**(i===0n?0n:i-1n)*f)*(i===0n?S:1n);}
if(562n*e<=1000n*S) throw Error('exp(-gamma)');
const hu=h+1024n, gh=hu-10n*l2-S/2048n+up(S,12n*1024n**2n), E=exp(gh);
if(2n*1648n*E*100n>=181n*3253n*S)throw Error('F');
let a=92n,b=91n;for(const p of [3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n]){const v=(p-1n)**2n;a*=v+1n;b*=v;}
if(1000n*a>=1424n*b)throw Error('product');
if(14n*562n*1424n*10n*10000n>=136n*5n*10n**6n*1648n)throw Error('principal');
const [l1]=ln(831n,829n),[,u1]=ln(863n,829n);
const den=2n*S*S*1000n*100n*10n;
const num=(u1*u1-l1*l1)*835n*181n*136n;
if(num*10n**5n>=1655n*den)throw Error('cost');
console.log('PASS: producto < 1.424; principal < 13.6; F < 1.81; coste < 0.01655');
```
