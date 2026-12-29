# El bloque corto del minorante de Chen se cancela uniformemente

LUMINA, 16 dic. 2026. Complemento de LI_corte_fijo_minorante_semidivisores_2026-12-16.md (8f26acfabe3bf0955ebc7a8f8a3867253b082982). El peso de Chen permanece exacto durante la expansión. Este resultado evalúa un bloque de módulos, no el minorante completo ni Goldbach.

## Lema de absorción

Para una función de divisores b con b(1)=1, defina (b ∨ a)(m)=Σ_{[e,d]=m} b(e)a(d), con [e,d] el mínimo común múltiplo. Si a(d)=μ(d) para d≤Q, entonces (b ∨ a)(m)=μ(m) para m≤Q.

Demostración: para k≤Q, la suma de (b ∨ a)(m) sobre m|k es (Σ_{e|k} b(e))(Σ_{d|k} μ(d)). Vale 0 si k>1 y 1 si k=1; invertir Möbius. No se necesita que b sea multiplicativa. El mismo argumento se aplica a cualquier número finito de factores de divisor con valor 1 en el divisor 1.

## Aplicación con el peso real

Ponga z=N^(9/80), y=N^(221/600), w(n)=r_z(n)(1−ρ₁(n)/2), D_Q(n)=Σ_{d|n,d≤Q} μ(d), H(t)=t(t+2)/3. Para cada N, w es una suma de divisores con b(1)=1: r_z(n)=Σ_{e|(n,P(z))}μ(e), y ρ₁(n)=Σ_{z≤q<y, q primo}1_{q|n}. No se aproxima esta expresión ni se controla por separado el número de términos. La expansión por m.c.m. de H(D_Q) tiene coeficientes μ(m) hasta Q: el cuadrado y el término lineal tienen ambos esos coeficientes, por absorción y truncación. Aplicar el lema otra vez, ahora multiplicando por w, da la identidad exacta

    w(n) H(D_Q(n)) = D_Q(n) + Σ_{m|n, m>Q} c_N(m).

Esto vale para **todos los enteros n≥1**, no solo para los cribados ni solo para los libres de cuadrados. En particular, en el primer término desaparecen simultáneamente el indicador de aspereza y la marca de Chen sin error. En los n no ásperos el segundo término cancela exactamente al primero; no se permite eliminar esos n del primer término al evaluarlo.

## Evaluación uniforme del primer término

Para todo A>0, con Q=√N/(log N)^B y B suficientemente grande en función de A,

    Σ_{p<N} D_Q(N−p) ≪_A N/(log N)^A.

Sea L=log N. Los p|N aportan O_ε(N^ε log N), por la cota de divisores. Para los demás p, un m|N−p es coprimo con N. Aplicando Bombieri–Vinogradov en su forma con máximo sobre residuos reducidos (de modo que el residuo N depende sin perjuicio de N y de m), se obtiene

    Σ_{p<N} D_Q(N−p) =
      li(N) Σ_{m≤Q,(m,N)=1} μ(m)/φ(m) + O_A(N/L^A).

La cota también absorbe quitar p=N (N par>2) y retirar p|N de las cuentas. Para justificar que el principal es despreciable **uniformemente**, ponga a_N(m)=1_{(m,N)=1} μ(m)/φ(m) y escriba a_N = (μ/id)*h_N en convolución de Dirichlet. Las series formales locales para h_N son (variable X):

    p|N:    1/(1−X/p);
    p∤N:    (1−X/(p−1))/(1−X/p).

En particular ||h_N||₁≪∏_{p|N}(1−1/p)^−1≪ L; sesgar por m^(1/4) da Σ|h_N(m)|m^(1/4) ≤ exp(O(L^(1/4))). Para ver el último paso, el producto de p∤N converge, pues las colas locales empiezan con O(p^(-7/4)). Para p|N se suma O(p^(-3/4)): con p≤L acote por todos los enteros, y con p>L use que hay a lo sumo L/log L de esos divisores primos. Para la norma sin sesgo, Mertens hasta L y la misma división dan incluso O(log L).

Divida la convolución truncada en k≤√Q y k>√Q, donde k es el índice de h_N. En la primera parte, el teorema clásico de números primos para Möbius da Σ_{j≤Q/k} μ(j)/j≪_C (log(Q/k))^(-C) para todo C; use ||h_N||₁ y escoja C>A+2. En la segunda parte, la suma interior está acotada, y Rankin da Q^(-1/8)·exp(O(L^(1/4))), que es menor que cualquier potencia negativa de L. Esto prueba la afirmación para cada N par grande.

## Qué queda

El teorema del corte fijo y esta evaluación implican que el minorante original, sumado sobre primos reales p, se reduce a la **suma firmada de módulos m>Q** con o(S(N)N/L²). No se prueba que la suma larga sea positiva, ni siquiera que la parte larga permanezca solo sobre n ásperos: se advirtió explícitamente su compensación sobre los demás. Una cota inferior positiva para toda N no se sigue de BV. Esta reducción retira el primer bloque por completo, no mejora por sí sola la constante crítica.

## Control exacto de coeficientes

En el código, un m libre de cuadrados se codifica como máscara, la unión es el m.c.m. y se verifica tres veces el coeficiente. El orden por producto se comprueba con BigInt y el marcaje es disjunto de los primos de la criba. 4.096 cortes sobre pesos Chen y otros 4.096 sobre pesos arbitrarios con b(1)=1, usando coeficientes enteros multiplicados por dos para evitar flotantes. Como b se recorre en todas las máscaras, se permiten módulos mayores que Q.

```js
const p=[3n,5n,7n,11n,13n,17n,19n,23n], K=256;
const prod=[1n],mu=[1],pc=[0];
for(let a=1;a<K;a++){
 const v=a&(a-1), j=31-Math.clz32(a^v);
 prod.push(prod[v]*p[j]); mu.push(-mu[v]); pc.push(pc[v]+1);
}
for(let s=0;s<16;s++)for(let i=0;i<K;i++){
 const Q=prod[i], low=prod.map((x,j)=>x<=Q?j:-1).filter(j=>j>=0);
 const H3=new Int32Array(K);
 for(const d of low){ H3[d]+=2*mu[d]; for(const f of low)H3[d|f]+=mu[d]*mu[f]; }
 for(let trial=0;trial<2;trial++){
  const B=s%5, C=B+1+(s% (8-B));
  const small=(1<<B)-1, mark=((1<<C)-1)^small;
  const out=new Int32Array(K);
  for(let e=0;e<K;e++){
   const u=e&~small; let b=u===0?2*mu[e]:((u&~mark)===0&&pc[u]===1?mu[e]:0);
   if(trial===1)b=e===0?2:((s*251+e*83+e*e)%23)-11;
   if(b)for(let f=0;f<K;f++)out[e|f]+=b*H3[f];
  }
  for(const a of low)if(out[a]!==6*mu[a])throw Error([s,i,trial,a]);
 }
}
console.log('PASS: 8192 cortes');
```
