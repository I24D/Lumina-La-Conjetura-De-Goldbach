# Detector de incidencias: eliminación uniforme de familias dispersas de módulos balanceados
LUMINA, 29 de diciembre de 2026. Nota de investigación para revisión, no demostración de Goldbach. No se reivindica novedad bibliográfica del método elemental.

## 1. Lema finito [T]

Sean N entero fijo, Q,S≥2 enteros, U,V positivos enteros, y dos intervalos de enteros I,J de diámetros U,V. Supóngase U<QS. Sea E una familia de pares (q,s), con q primo en [Q,2Q], s primo en [S,2S], q≠s, (qs,N)=1. Para cada q escribimos E_q={s:(q,s)∈E}; R es el número de filas no vacías. Sean a_u y c_{q,s} complejos, |a_u|≤A. Definimos

T_d(v)=Σ_{u∈I}a_u·1_{uv≡N (mod d)},  C_d(v)=1_{(v,d)=1} (Σ_{u∈I,(u,d)=1}a_u)/φ(d),
D(v)=Σ_{(q,s)∈E}c_{q,s}(T_{qs}(v)−C_{qs}(v)).

No exigimos primalidad de u, v, ni distribución de a_u. Para a_u soportada en primos u>2max(Q,S), el centro tiene exactamente la forma habitual A_0/φ(qs) en unidades. Sea
A_q=Σ_{s∈E_q}|c_{q,s}|², B_q=Σ_{s∈E_q}|c_{q,s}|, B=Σ_qB_q.
Pongamos
D0=A²(U+1)(1+⌊V/(QS)⌋) Σ_q A_q,
D1=A²(U+1)(1+⌊U/Q⌋)(1+⌊V/(QS²)⌋) Σ_q (B_q²−A_q),
C0=(V+1)A²(U+1)² B²/[(Q−1)(S−1)]².

Entonces, para cada N,
Σ_{v∈J}|Σ_{q,s} c_{q,s} T_{qs}(v)|² ≤ R(D0+D1),
y
Σ_{v∈J}|D(v)|² ≤ 2R(D0+D1)+2C0. (1)
No se usa promedio en N, hipótesis sobre ceros, ni estimación espectral.

**Demostración.** Cauchy por q cuesta R. En una fila se abre el cuadrado. Cuando s=s′, ambas congruencias implican v unidad módulo qs (porque (qs,N)=1), luego u≡u′ mod qs. Por U<qs, u=u′. Hay ≤U+1 elecciones de u y ≤1+⌊V/(QS)⌋ de v por u. Esto da D0 después de mayorar a_u por A y sumar filas. Cuando s≠s′, ambas congruencias implican u≡u′ mod q. Hay ≤(U+1)(1+⌊U/Q⌋) pares (u,u′). Para cada par, si existen las unidades y las congruencias son compatibles, el CRT fija una única clase de v módulo qss′, pues q,s,s′ son primos diferentes. Hay ≤1+⌊V/(QS²)⌋ elecciones. Los pares s≠s′ tienen suma de pesos absolutos B_q²−A_q. Se obtiene D1. Por separado, φ(qs)=(q−1)(s−1)≥(Q−1)(S−1), y hay a lo sumo V+1 valores de v; el cuadrado del centro agregado es ≤C0. Ahora |x−y|²≤2|x|²+2|y|². QED.

La misma cota para T sin centro admite pesos a_u que dependan de q,s,v, siempre que |a_u|≤A; en el centro basta conservar su mayorante puntual. Una restricción adicional no negativa ≤1 en v (por ejemplo v libre de primos pequeños) no empeora (1). La validez de (1) no implica que al eliminar esa restricción se preserve un principal asintótico: aquí sólo se prueba un error absoluto.

## 2. Aplicación al detector con módulo semiprimo de tamaño superior a la raíz [T]

Sea X→∞, N fijo de tamaño comparable a X, α∈[.35,.45], U≈X^α, V≈X^{1−α},
Q,S≈X^.2525, de modo que qs≈X^.505. Permitimos a_u y c_{q,s} divisor-acotados en el sentido X^{o(1)}, y q,s primas diferentes que no dividen N.
Si el grado máximo de la familia E en cada fila es H_q≤X^β, con
β=(.740−α)/2,
entonces
Σ_{v∈J}|D(v)|² ≪ U²V·X^{−.0075+o(1)}. (2)

En efecto, R≪Q, ΣA_q≪Q X^{β+o(1)}, Σ(B_q²−A_q)≪Q X^{2β+o(1)}, B≪Q X^{β+o(1)}. Tenemos U<QS, U≫Q, V≫QS, V≪QS². Dividiendo (1) entre U²V:
- diagonal ≤X^{β−α+o(1)}, β−α≤−.155;
- cruce s≠s′ ≤X^{.2525+2β−(1−α)+o(1)}=X^{−.0075+o(1)};
- centro ≤X^{2(β−.2525)+o(1)}≤X^{−.115+o(1)}.
Los exponentes son lineales; ambos vértices α=.35,.45 bastan. Por tanto la norma L² es ≪U√V X^{−.00375+o(1)}. En particular entrega ahorro superior a cualquier potencia fija de log X.

Ejemplos de familias que se pueden quitar por esta vía sin recurrir a un cálculo espectral:
- |q−s|≤X^β (constante multiplicativa fija permitida).
- qs contenido en un intervalo arbitrario de longitud O(X^{.2525+β}): al fijar q, s está en un intervalo de longitud O(X^β).
- un número X^{o(1)} de tales franjas, siempre que su unión conserve la condición de grado (permitiendo X^{o(1)}).
- Una familia con filas no uniformes puede usar directamente R, ΣA_q y Σ(B_q²−A_q) de (1), en vez de pagar el grado máximo.

Por ejemplo, para α=.35 se permite β=.195; para α=.45 se permite β=.145. La prueba mantiene la congruencia original uv≡N (mod qs) para cada N. Es aplicable a la apertura de un peso aritmético con coeficientes de módulo, conservando v real, incluso cuando se precede de un corte áspero en v.

## 3. Límite exacto del alcance

Esto elimina sólo subfamilias suficientemente dispersas de los módulos semiprimos balanceados. En la familia completa, cada fila tiene hasta S≈X^.2525; la cota absoluta del cruce en (1), normalizada, crece como X^{.7575−(1−α)}=X^{α−.2425}, no decrece. No protege el signo de Liouville en todo el complemento de un detector de primos ni permite sumar todas las franjas cortas sin pérdida. No hay nueva cota global de nivel .505, ni ruptura de paridad. El frente matemático restante es el cruce denso de dos factores primos balanceados.

## 4. Verificador [N]

La prueba anterior es algebraica y combinatoria. El código siguiente reproduce la desigualdad finita con aritmética entera, incluidos centros racionales mediante un denominador común, sobre 1.000 casos reproducibles. El centro incluye exactamente los u coprimos al módulo. Resultado ejecutado: 4.283 aserciones correctas, 2.235 filas no nulas y 936 sumas globales no nulas, 0 fallos. No se usa el censo como sustituto del lema.

```javascript
// Node.js or other JS engine with BigInt. No dependencies.
const prime=n=>{if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true};
const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
let seed=34305231;
const rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
const B=BigInt;let checks=0,nonzero=0,nonzeroAll=0;
for(let trial=0;trial<1000;trial++){
 const Q=3+rnd(12),S=3+rnd(12),U=2+rnd(Math.min(Q*S-2,45)),V=20+rnd(230),N=100+2*rnd(5000),u0=20+rnd(100),v0=1+rnd(150);
 const qs=Array.from({length:Q+1},(_,i)=>Q+i).filter(q=>prime(q)&&N%q);
 const ss=Array.from({length:S+1},(_,i)=>S+i).filter(s=>prime(s)&&N%s);
 const rows=qs.map(q=>({q,cs:ss.filter(s=>s!==q&&rnd(3)!==0).map(s=>({s,c:rnd(2)?1:-1}))})).filter(r=>r.cs.length);
 const au=Array.from({length:U+1},()=>rnd(5)-2),R=B(rows.length),A=2n,at=B(au.reduce((x,y)=>x+y,0));
 let D=1n;for(const {q,cs} of rows)for(const {s} of cs){let ph=B((q-1)*(s-1));D=D/gcd(D,ph)*ph;}
 let rawAll=0n,centeredAll=0n,bDiag=0n,bOff=0n;
 const raw=Array(V+1).fill(0n),center=Array(V+1).fill(0n);
 for(const {q,cs} of rows){let rr=0n;for(let j=0;j<=V;j++){const v=v0+j;let r=0n;for(const {s,c} of cs){let t=0;for(let k=0;k<=U;k++)if(((u0+k)*v-N)%(q*s)===0)t+=au[k];r+=B(c*t);if(gcd(B(v),B(q*s))===1n)center[j]+=B(c)*B(au.reduce((sum,a,k)=>sum+(gcd(B(u0+k),B(q*s))===1n?a:0),0))*(D/B((q-1)*(s-1)));}rr+=r*r;raw[j]+=r;}
 const H=B(cs.length),d=A*A*H*B(U+1)*B(1+Math.floor(V/(Q*S))),o=A*A*H*(H-1n)*B(U+1)*B(1+Math.floor(U/Q))*B(1+Math.floor(V/(Q*S*S)));
 if(rr>d+o)throw Error("row");checks++;if(rr)nonzero++;bDiag+=d;bOff+=o;}
 for(let j=0;j<=V;j++){rawAll+=raw[j]**2n;centeredAll+=(D*raw[j]-center[j])**2n;}
 if(rawAll>R*(bDiag+bOff))throw Error("raw");checks++;if(rawAll)nonzeroAll++;
 const mass=B(rows.reduce((a,r)=>a+r.cs.length,0)),den=B((Q-1)*(S-1))**2n,cn=B(V+1)*A*A*B(U+1)**2n*mass**2n;
 if(centeredAll*den>2n*D*D*(den*R*(bDiag+bOff)+cn))throw Error("center");checks++;
}
console.log({trials:1000,checks,nonzero,nonzeroAll});
```
