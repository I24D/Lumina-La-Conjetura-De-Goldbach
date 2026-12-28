# LUMINA — Uniformidad del corte armónico de Möbius y compensación entre cortes

28 de diciembre de 2026. Nota de investigación para revisión. **No es una demostración de Goldbach.**

[T] denota las afirmaciones demostradas aquí, con sus hipótesis; [C] denota una consecuencia condicionada a una estimación explícita que no demostramos en esta nota. La novedad de los lemas respecto de toda la literatura no se afirma.

## 1. Lema de uniformidad para una primorial subexponencial [T]

Sea \(X\to\infty\), \(L=\log X\), \(K\) par con \(\log K\le A L\), \(2\le P\le\exp(\sqrt L)\). Ponemos \(K_P=K\prod_{\ell\le P,\,\ell\;primo}\ell\). Sea \(Z=X^\theta\), para un \(\theta>0\) fijo, y sean \(D,D'\) tales que \(\theta+\varepsilon\le\log D/L,\log D'/L\le 2\theta-\varepsilon\), con \(\varepsilon>0\) fijo. Definimos

\[
 B_H(v)=\sum_{d\le v,(d,H)=1}\frac{\mu(d)}{\varphi(d)},\quad
 C_H=\prod_{\ell\mid H}\frac{\ell}{\ell-1}\prod_{\ell\nmid H}\left(1-\frac1{(\ell-1)^2}\right),
\]
\[
 A_Z(D;H)=\sum_{\substack{d\le D,\;P^+(d)\le Z\\(d,H)=1}}\frac{\mu(d)}{\varphi(d)}.
\]

Primo máximo de 1 igual a 1. Entonces, uniformemente en las variables anteriores:

\[
 A_Z(D;K_P)=\frac{C_{K_P}}{\log D}
       +O\!\left(\frac{C_{K_P}(1+\log P+\log L)}{L^2}\right).
\tag{1}
\]

Más importante para las fronteras de un corte:

\[
 |A_Z(D;K_P)-A_Z(D';K_P)|
 \ll C_{K_P}\left(\frac{|\log(D/D')|}{L^2}+e^{-c\sqrt L}\right)
\tag{2}
\]

para algún \(c>0\). La constante puede depender de \(A,\theta,\varepsilon\), no de \(P,K,D,D'\). No se supone \(\log K_P=O(L)\); generalmente eso sería falso.

**Prueba.** Para \(\Re s>0\),

\[
 \sum_{(d,H)=1}\frac{\mu(d)}{\varphi(d)d^s}
 =\frac{U_H(s)}{\zeta(1+s)},\qquad U_H(0)=C_H.
\]
En \(x_\ell=\ell^{-1-s}\), los factores de \(U_H\) son \((1-x_\ell)^{-1}\) si \(\ell\mid H\), y \(1-(\ell-1)^{-1}\sum_{j\ge1}x_\ell^j\) si \(\ell\nmid H\). Puesto que \(2\mid H\), todos los factores de \(C_H\) son positivos. Si \(u_H(d)\) son los coeficientes de \(U_H\), esta factorización da
\[
 \sum_d|u_H(d)|\ll C_H,\qquad
 \sum_d|u_H(d)|\log d\ll C_H(1+\log P+\log L)
\tag{3}
\]
para \(H=K_P\). Para la segunda desigualdad, la masa logarítmica relativa de los factores externos es sumable, y la de los factores internos está controlada por \(\sum_{\ell\mid H}\log\ell/(\ell-1)\). Los primos hasta \(P\) cuestan \(O(1+\log P)\); los de \(K\) cuestan \(O(1+\log L)\), separando en \(L^2\) y usando \(\log K\le AL\).

Además, para \(\sigma=1/\sqrt L\), se tiene
\[
 \sum_d|u_H(d)|d^\sigma\ll C_H.
\tag{4}
\]
En efecto, los factores externos, para \(\sigma\le1/4\), tienen producto de masas absolutas acotado. Para los primos de \(H\) menores o iguales a \(e^{\sqrt L}\), el cociente de la masa evaluada en \(-\sigma\) a la evaluada en 0 es \(\exp(O(\sigma\sum_{\ell\le e^{\sqrt L}}\log\ell/(\ell-1)))=O(1)\). Los restantes primos de \(H\) son de \(K\); su suma \(\sum_{\ell\mid K,\ell>e^{\sqrt L}}\ell^{-1+\sigma}\) es \(O(L e^{-(1-\sigma)\sqrt L})\).

Sea \(B_0(v)=\sum_{n\le v}\mu(n)/n\). Usamos el TNP clásico con región libre de ceros de de la Vallée Poussin y su consecuencia para Möbius:
\(B_0(v)\ll\exp(-c_0\sqrt{\log v})\).
En particular \(\int_1^\infty |B_0(v)|(1+\log v)dv/v<\infty\), y \(\int_1^\infty B_0(v)dv/v=1\), por \(1/(s\zeta(1+s))\to1\) cuando \(s\downarrow0\). Estos son insumos clásicos, no hipótesis nuevas.

La convolución exacta \(B_H(v)=\sum_{d\le v}u_H(d)B_0(v/d)\), (3), Fubini y cambio de variable proporcionan
\[
 \int_1^\infty B_H(v)dv/v=C_H,\quad
 \int_1^\infty|B_H(v)|(1+\log v)dv/v\ll C_H(1+\log P+\log L).
\]
También \(\int_1^\infty|B_H(v)|dv/v\ll C_H\). Separando \(d\le\sqrt v\) de \(d>\sqrt v\) y usando (4), para todo \(v\ge X^{\varepsilon/2}\),
\[
 |B_H(v)|\ll C_H(e^{-c_1\sqrt{\log v}}+v^{-\sigma/2}).
\tag{5}
\]
La integral de esta cota desde \(X^{\varepsilon/2}\) hasta infinito, con medida \(dv/v\) y cualquier potencia fija de \(\log v\), es \(O(C_H e^{-c_2\sqrt L})\) después de reducir \(c_2\).

Como \(D<Z^2\), cada divisor excluido de \(B_H(D)\) contiene un único primo \(r>Z\), y su otro factor es menor que \(Z\). Por tanto
\[
 A_Z(D;H)=B_H(D)+\sum_{Z<r\le D,r\nmid H}\frac{B_H(D/r)}{r-1}.
\tag{6}
\]
Para \(X\) grande \(P<Z\); los primos \(r>Z\) que dividen \(H\) dividen \(K\), y son \(O(1)\) en número. Suprimir la exclusión y reemplazar \(1/(r-1)\) por \(1/r\) cuesta \(O(L/Z)\), ya que \(\sum_{n\le V}1/\varphi(n)\ll1+\log V\). Esta última cota resulta, por ejemplo, de \(n/\varphi(n)=\sum_{d\mid n}\mu(d)^2/\varphi(d)\).

El TNP por sumación parcial da, uniformemente para \(Z\le y\le D\), un error \(O(L e^{-c_3\sqrt L})\) al reemplazar \(\sum_{Z<r\le y}1/r\) por \(\int_Z^y dt/(t\log t)\). El peso \(B_H(D/r)\) tiene variación total \(O(L)\), por su suma de saltos en valor absoluto. Integración de Stieltjes y (5) permiten escribir (6) como
\[
 A_Z(D;H)=\int_1^{D/Z}\frac{B_H(v)}{v(\log D-\log v)}\,dv
                 +O(C_H e^{-c_4\sqrt L}).
\tag{7}
\]
Para (1), el denominador es al menos \(\log Z\); sustituirlo por \(\log D\) cuesta \(O(C_H(1+\log P+\log L)/L^2)\) por (3), y completar la integral cuesta exponencialmente poco por (5).

Para (2), restar las dos integrales **antes** de aproximarlas. En su dominio común, la diferencia de recíprocos de los denominadores es \(\ll |\log(D/D')|/L^2\), y la integral absoluta sin peso logarítmico de \(B_H\) es \(O(C_H)\). El segmento entre los dos extremos es exponencialmente pequeño por (5), porque ambos extremos superan \(X^\varepsilon\). Esto demuestra (2).

## 2. Localización exacta de las diferencias de corte [T]

Sea \(R_Z(m)=1_{P^-(m)>Z}\), con \(R_Z(1)=1\), \(P_Z=\prod_{p\le Z}p\). Para dos funciones \(T_1,T_2\) iguales a 1 hasta \(\theta\) e iguales a 0 desde \(b<1/2\), ponemos
\[
 E_i(m)=R_Z(m)-\sum_{d\mid(m,P_Z)}\mu(d)T_i(\log d/L).
\]
Entonces
\[
 E_2(m)-E_1(m)=\sum_{d\mid(m,P_Z)}\mu(d)(T_1-T_2)(\log d/L).
\tag{8}
\]
Todo divisor que contribuye es cuadrado libre, compuesto, y satisface \(Z<d<X^b\). Si \(m\) no tiene dos **primos distintos** \(p,q\le Z\) con \(pq<X^b\), la diferencia es idénticamente cero. En particular, si \(P^-(m)>X^{b/2}\), los dos errores coinciden y su valor común es \((k-1)_+\), siendo \(k\) el número de primos distintos \(\le Z\) que dividen a \(m\). Este hecho es independiente de cómo se suavice el corte.

## 3. Consecuencia para una marginal bilateral [C]

Fijemos un intervalo macroscópico y dos clases reducidas compatibles módulo \(Q\); \(K=XQ\) par (aquí \(X\) es el entero par), \(M=|I| C_K/(\varphi(Q)L^2)\). Supongamos una estimación **explícita** de distribución agregada en los módulos \(Qd\), suficiente para evaluar
\[
 \sum_{d\mid P_Z}\mu(d)T_i(\log d/L)
 \sum_{n\in I_i,, n\equiv b_i\bmod Q,, n\equiv X\bmod d}\lambda(n)R_Z(n)
\]
por su principal coprimo con error \(o(M)\). Se exige esto en ambas orientaciones y para cada \(X\), no un promedio sobre los enteros pares. Si \(Qd\) comparte factores, hay que imponer/justificar las condiciones de coprimalidad correspondientes; la hipótesis se formula solo con \((d,K)=1\), los demás términos se excluyen por aspereza y clases.

Con el principal de la semilla en una clase \(-a_\theta |I|/(\varphi(Q)L)\), donde \(a_\theta=\rho(1/\theta-1)\), y con \(T_i(t)=\int_t^\infty d\nu_i(u)\) para medidas de probabilidad soportadas en un intervalo compacto de \((\theta,\min(2\theta,1/2))\), (1) y la hipótesis de distribución implican
\[
 S=-a_\theta M J_i+\mathcal R_i+o(M),\quad
 J_i=\int u^{-1}d\nu_i(u),
\]
donde \(S\) es la marginal firmada en ambas patas ásperas y \(\mathcal R_i\) la media de \(\lambda(n)R_Z(n)E_i(X-n)\) y su orientación reflejada. Por ello

\[
 \mathcal R_2-\mathcal R_1=a_\theta M(J_2-J_1)+o(M).
\tag{9}
\]

La diferencia completa vive en la región del lema (8), incluso si se usan ventanas asimétricas compatibles. **Aumentar el principal negativo bajando el corte no constituye por sí solo una ganancia:** el residual cambia exactamente en la misma cantidad, y lo hace fuera de la región donde el menor primo supera \(X^{b/2}\). Falta controlar la correlación firmada localizada. No se postula que una estimación de una sola pata cierre esta condición.

## 4. Verificador finito (Node.js)

Prueba exacta de (8) y su localización sobre 100.000 enteros, cortes discretos promediados. No es una prueba numérica de (1), (2) ni Goldbach. El peso del corte se multiplica por 2 para evitar coma flotante.

```js
const assert = require('node:assert/strict');
const ps=[2,3,5,7,11,13], ds=[];
for(let bits=0;bits<(1<<ps.length);bits++){
  let d=1,k=0;
  for(let j=0;j<ps.length;j++) if(bits>>j&1){d*=ps[j];k++;}
  if(d<=31)ds.push([d,k%2?-1:1]);
}
let nonzero=0,high=0,nopair=0,local=0;
for(let m=1;m<=100000;m++){
  const divs=ps.filter(p=>m%p===0);
  let e1=2*Number(divs.length===0),e2=e1,delta=0;
  for(const [d,mu] of ds)if(m%d===0){
    const w1=Number(d<=17)+Number(d<=23);
    const w2=Number(d<=29)+Number(d<=31);
    e1-=mu*w1;e2-=mu*w2;delta+=mu*(w1-w2);
  }
  assert.equal(e2-e1,delta);
  if(e1!==e2){nonzero++;assert(divs.some((p,i)=>divs.slice(i+1).some(q=>p*q<=31)));}
  if(divs.length<2||divs[0]*divs[1]>31){nopair++;assert.equal(e1,e2);}
  if(divs.every(p=>p*p>31)){
    high++;assert.equal(e1,e2);assert.equal(e1,2*Math.max(0,divs.length-1));
  }
  if(divs.length>=2&&divs[0]*divs[1]<=31)local++;
}
console.log({nonzero,high,nopair,local});
assert.deepEqual({nonzero,high,nopair,local},{nonzero:14177,high:26666,nopair:63944,local:36056});
```

Resultado reproducido: 14.177 diferencias no nulas, 26.666 casos de mínimo alto, 63.944 casos sin par de primos pequeños cuyo producto no supere 31; 0 fallos.

## 5. Alcance

La uniformidad armónica y la localización puntual permiten separar el coste realmente analítico de una mera elección de parámetros. En particular, (2) evita exigir un tamaño logarítmico falso para la primorial suplementaria. La distribución ponderada necesaria en §3 y la cota uniforme del residual **no quedan demostradas aquí**. La conjetura fuerte de Goldbach continúa abierta.
