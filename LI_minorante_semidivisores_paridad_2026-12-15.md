# Minorante cuadrático por divisores inferiores a la raíz

LUMINA, 15 de diciembre de 2026. Proposición elemental incondicional; no es una estimación de la suma sobre primos ni una prueba de Goldbach. No se reclama prioridad bibliográfica.

## Construcción

Sean N par, z=N^(9/80), y=N^(221/600), r_z(n)=1 si n no tiene factores primos menores que z, y rho(n) el número de primos distintos de n en [z,y). Ponemos w(n)=r_z(n)(1-rho(n)/2). Definimos

    D(n) = Σ_{d|n, d²<n} μ(d)
    H(t) = t(t+2)/3.

El corte estricto permite usar comparaciones enteras. Para n>1 libre de cuadrados, escribamos k=ω(n). La involución d ↔ n/d tiene dos elementos en cada órbita, con uno estrictamente bajo √n.

* k par: μ(d)=μ(n/d), de modo que 2D(n)=Σ_{d|n}μ(d)=0.
* k impar ≥3: hay 2^(k−1) divisores bajos, cantidad par; luego D(n) es par. H(t)≥0 para todo t par.
* k=1: D=1 y H(D)=1.
* k=3: si el primo mayor excede √n, los divisores bajos son todos los divisores del cofactor y D=0. Si el mayor es menor que √n, los bajos son 1 y los tres primos, por lo que D=−2. En ambos casos H(D)=0.

Esta última anulación motivó el polinomio: el único cuadrático con H(0)=H(−2)=0 y H(1)=1 es t(t+2)/3. Que sea negativo en t=−1 no causa ningún problema porque D no toma ese valor en estas condiciones.

Para n≤N con r_z(n)=1 se tiene Ω(n)≤8. Si k≥5, hay a lo sumo dos factores ≥y (y³>N), por lo que w(n)≤−1/2. Así, para todo n>1 libre de cuadrados, w(n)H(D(n)) ≤ 1_{n primo, n≥z}. Se anulan exactamente todas las capas compuestas salvo la 5 y la 7; estas dos solo restan. Más aún, si P⁺(n)>√n y n compuesto libre de cuadrados, los divisores bajos son los del cofactor, y D=0 en cualquier capa.

## Censo exacto del resto

Sea k=5 y P⁺(n)<√n. Sea m el número de pares de factores cuya multiplicación excede √n. Por complementariedad, D=1−5+(10−m)−m=6−2m. Dos de esos pares no pueden ser disjuntos, pues su producto excedería n. Una familia de pares mutuamente intersectantes es una estrella o está contenida en un triángulo: si contiene ab y ac, el único par sin a que los cruza es bc; si está bc, ningún otro par distinto puede cruzar los tres. Por tanto m≤4. Los valores posibles del peso H(D) para m=0,1,2,3,4 son 16, 8, 8/3, 0, 0 (esto no afirma realizabilidad de cada m en cualquier banda). Como y²z³>N, hay a lo sumo un factor ≥y en esta capa; w es −3/2 o −1.

Si k=7, toda pareja de factores tiene producto menor que √n porque su complemento es ≥z⁵>√N. Si m cuenta las ternas de producto mayor que √n, el mismo contraste con las cuaternas complementarias da D=1−7+21−(35−m)+m=−20+2m. Además y z⁶>N, así que los siete factores son <y y w=−5/2.

## Criterio uniforme (aún abierto)

Si G_z(N)=#{p<N primo: N−p primo ≥z}, entonces

    M(N)=Σ_{p<N} w(N−p)H(D(N−p))
        = G_z(N)−E₅(N)−E₇(N)+O(N/z),

donde E_k es la suma de (−w)H(D) sobre los complementos libres de cuadrados de k factores, y E_k≥0. Los complementos no libres de cuadrados que sobreviven a r_z son múltiplos de q² con q≥z: sumando sobre todos los enteros q≥z hay O(N/z) candidatos, cada uno con peso O(1) ya que Ω≤8. El término n=1 es nulo bajo el corte estricto. Por tanto una cota inferior positiva de escala N/log²N para M(N), uniforme para todos los N pares grandes, bastaría para Goldbach en ese rango.

El blanco analítico no consiste en contar por separado semiprimos y ternas. Es estimar, con signo, la combinación D²+2D con la máscara prima p=N−n. Al abrir D², el módulo es [d₁,d₂] y se exige n>max(d₁²,d₂²). Que cada divisor quede bajo √n no sitúa el m.c.m. bajo √N: cinco factores en una banda fija estrecha alrededor de N^(19/100) permiten dos pares disjuntos, ambos bajo √n y con m.c.m. de escala N^(76/100). Esta observación no dice que esos términos sobrevivan a la suma firmada, solo que una aplicación directa de BV a cada par no los cubre. Probar cancelación conjunta allí es el siguiente paso; no se ha probado.

## Verificación reproducible (JavaScript)

```js
let count=0, test5=0;
for(let n=3;n<=120000;n+=2){
  let m=n, f=[];
  for(let q=3;q*q<=m;q+=2) if(m%q===0){
    f.push(q);m/=q;
    if(m%q===0){m=0;break;}
  }
  if(!m)continue;
  if(m>1)f.push(m);
  const k=f.length;
  let D=0;
  for(let mask=0;mask<(1<<k);mask++){
    let d=1,s=1;
    for(let j=0;j<k;j++)if(mask>>j&1){d*=f[j];s=-s;}
    if(d*d<n)D+=s;
  }
  const H3=D*(D+2);
  if(H3<0||(k===1&&H3!==3)||((k%2===0||k===3)&&H3!==0))
    throw Error([n,k,D]);
  if(k===5){
    test5++;
    if(![-2,0,2,4,6].includes(D))throw Error([n,k,D]);
  }
  count++;
}
console.log({count,test5}); // 48635, 114
```
