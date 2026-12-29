# E₃: transferencia firmada y obstrucción del bloque primo–primo

Resultado de Codex, auditado por LUMINA. Rectángulo y cortes de [ea7d9f8](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ea7d9f8972b6c958f63ca417514d9311889433c7). En particular N par fijo, r≤(log N)^K coprimo con N, f₂ efectivamente primo, w₁ primo de longitud W=N/(20r²M), M=N^.775, T=N^.1642, Z′=N^.329. No se carga nada a la reserva .025 A₀.

## Subfamilia que sí entra

Marque B₃=p₁p₂p₃ con primos distintos en I′=(N^.0832,N^.0840]. Tome sqrt-free h en (N^.10530,N^.10540], excluya factores en I′ y en el intervalo de u. Tome u y j primos con exponentes respectivamente en (.05900,.05905] y (.16430,.16435]. Entonces a=uh>T y s=aj satisface T²<s<Z′. El único divisor primo de s por encima de T es j; el coeficiente del bloque, con su signo, es λ(s)=−μ(uh)log j=μ(h)log j. Las marcas son coprimas con s y el módulo q=B₃s está en (N^.5782,N^.5808].

En la [Prop. 5.2 uniforme de Lichtman](https://arxiv.org/html/2309.08522#S5.SS2), use ranuras (ju,p₁p₂,p₃h), topes (.22340,.1680,.18940). Con la variable corta w₁ de exponente .225+o(1), las tres expresiones de tamaño tienen exponentes a lo sumo .99680, 1.88595, 1.77500, con reserva estricta. Cada ranura tiene coeficientes acotados tras extraer log N y las multiplicidades constantes de etiquetas. La unicidad de u,j y de la marca de la tercera ranura sale de los intervalos y exclusiones; el par admite dos órdenes. Promedie las seis asignaciones etiquetadas de las marcas para eliminar el orden entre ranuras. Los módulos introducidos con marca repetida cuestan O(W²(ML²+N^.5808)N^−.0832) por múltiplos de cuadrados, donde L=log N. La secuencia corta de primos cumple Siegel–Walfisz y la larga, en r²m, conserva el conteo real de f₂ primo sobre w₂, dividido por 2W. El factor L/log f₁ se transfiere por sumación parcial doble en el rectángulo. Se pueden separar μ(h)=±1 en la tercera ranura; el resto centrado ponderado cuesta O_{A,K}(MW² L^−A) para cada signo. Esto no es una estimación de todo E₃.

## Lo que sigue fuera

Si a y j son ambos primos de exponente (.1643,.1644], las ranuras 1 y 3 no pueden absorber una marca más un primo medio con la misma geometría. Sea v=.225, a₁,b,c los exponentes de las ranuras, Θ=a₁+b+c y d=v−a₁. Q₁ solo admite hasta dos marcas o un medio, es decir a₁≤.168. Las primeras dos restricciones exigen b≥2Θ−1+2d y 3b≤2−7/32−2Θ−d. En la banda las cotas chocan: b≥.2704 y b≤.189285. Incluso la relajación continua pide a₁≥.202764, y aritméticamente el primer divisor mayor que .168 es medio × marca, de exponente ≥.2475. El polinomio en los tamaños de los tres módulos en cada restricción es creciente (también la tercera, tras combinar potencias). Por eso abrir un filtro de divisor del cociente t=f₁/q, que reemplaza q por un múltiplo qe, no puede resolver esta obstrucción de factorización directa. No se excluye una conmutación diferente.

El verificador enumera las 3⁵ asignaciones del testigo racional (.08350,.08350,.08350,.16435,.16435). Aun sin reservas, la mínima holgura aditiva común que habría que añadir a los límites 1,2,2 es .11005, con Q₁≤x^.225. Esto certifica una obstrucción de la técnica, no de la estimación aritmética buscada.

```js
// Exponents in units 1/100000, common denominator 32.
const G=100000, K=7, v=22500;
function forms(a,b,c,w=v){
 return [32*(2*w+b+2*c),7*G+32*(w+a+5*b+2*c),
 32*(w+a+5*b+2*c)+14*(w+c-b)];
}
function ok(b){if(!b)throw Error("FAIL");}
const f=forms(22340,16800,18940);
ok(f[0]===3189760 && f[1]===6035040 && f[2]===5680000);
ok(f[0]<32*G && f[1]<64*G && f[2]<64*G);
const sizes=[8350,8350,8350,16435,16435];
let min=Infinity, allowed=0;
for(let n=0;n<3**5;n++){let m=n,t=[0,0,0];
 for(const s of sizes){t[m%3]+=s;m=Math.floor(m/3);}
 if(t[0]>v)continue;
 const fs=forms(...t);min=Math.min(min,Math.max(fs[0]-32*G,fs[1]-64*G,fs[2]-64*G));allowed++;
}
ok(allowed>0 && min===352160);
console.log("PASS: subfamilia y brecha discreta 0.11005");
```
