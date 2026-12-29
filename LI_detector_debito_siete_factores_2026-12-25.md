# Detector completo: localización del débito de siete factores

25 dic. 2026 · LUMINA · continuación de [la marca alta](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/c07c88fba2f0867b0847087f81a728dd737045f7/LI_marca_alta_compensacion_global_2026-12-24.md) y de [la identidad del detector](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/6b1d5e491f5a48b33fb8fb397ed981777440b0b4).

## Resultados y alcance

Sea N par grande, L=log N, α=9/80, z=N^α, y=N^(221/600), Y=N^(31/80), Q=√N/L^B con B>0 fijo. Para n=N−p, p primo, definimos D_Q=Σ_{d|n,d≤Q} μ(d), D=Σ_{d|n,d²<n} μ(d), H(v)=v(v+2)/3, w=1_{P⁻(n)≥z}(1−ρ/2), P*=((5−ρ)(7−ρ)−3ℓ)/35, donde ρ y ℓ cuentan primos en [z,y) y [y,Y). Denotamos F_Q=wH(D_Q)P*. La normalización es M=N𝔖(N)/L².

**[T1]** Salvo un conjunto de contribución total o(M), sobre n cuadrado libre y z-áspero se puede sustituir D_Q por D, sin limitarse a la marca alta ni a la ventana central. Para el bloque largo del detector completo (coeficientes de divisores >Q) se obtiene una tabla de signos por capa, que deja débito negativo solamente en cinco y siete factores. La capa de tres factores contribuye con signo no negativo.

**[T2]** El débito de siete factores satisface, para cada N par suficientemente grande,

    Σ_{p<N primo; n=N−p cuadrado libre, z-áspero, ω(n)=7} max(0,D_Q(n)−F_Q(n))
        ≤ (0.000128+o(1)) M.

La reducción ligada a los siete factores no presupone una cota para Goldbach, ni se estima por separado cada marca. No debe confundirse con la cota anterior del término de marca alta: son funcionales distintos y no se suman o restan sus constantes sin una identidad que los relacione. El bloque de cinco factores y el uso aritmético del bloque corto siguen abiertos.

## 1. Tubo de TODOS los divisores

Fijamos C>2B+4. En n áspero Ω(n)≤8; todos los pesos del detector, D_Q, D, y sus transformadas de Möbius sobre los divisores cuadrados libres están uniformemente acotados. Quitamos min(n,p)≤N/L^C, a coste o(M). Quitamos los no libres de cuadrados mediante Σ_{d≥z} N/d²=O(N/z). Se toma n>1 en lo sucesivo.

Para n≤Q² y fuera de los extremos, fijamos A, el producto de todos los factores de n salvo uno q, y X=N/A. La variable libre q pertenece a [X/L^C,X/L^{2B}]. Las dos formas q y N−Aq son primas. Se aplica el mayorante de Selberg de dimensión dos empleado en la nota del 24 dic.: sobre un intervalo de longitud H≤X, con R=√X/L^K, la cota es

    (8+o(1))𝔖(N) H/(log X)² + O(X/L^{2K−5}),

uniforme en estos A; log X≥αL y las dos formas primas exceden R. Si (A,N)>1, p divide N y hay O(log N) posibilidades globales, separadas antes de la criba. El factor singular modificado por los primos de A es (1+O(1/z))𝔖(N). Las sumas armónicas de un número acotado de primos ≥z son O(1); K se toma suficientemente grande en función de B,C. Por tanto el coste de n≤Q² es o(M), incluso para B≤1.

Luego n>Q². La diferencia D−D_Q está soportada por la existencia de un divisor d con Q<d<√n. No hay igualdad d²=n para n cuadrado libre >1. Es un divisor propio no trivial. Elegimos un primo q₀|d y otro q₁|n/d. Fijamos todos los factores excepto q₁ y usamos q₁ como variable libre de Selberg. Al sumar sobre q₀, manteniendo fijos los otros factores de d, la condición Q<d<√N restringe q₀ a un intervalo multiplicativo de razón ≤L^B. En [z,N] su masa armónica es O(log L/L), por Chebyshev sobre intervalos multiplicativos de razón dos. La condición no depende de q₁. Se usa la cota anterior con H≤X, y el resto se suma por las mismas sumas armónicas acotadas. Hay ≤8 factores y ≤256 elecciones de subconjunto, así que el conjunto entero cuesta O(M log L/L)+o(M)=o(M). En la capa prima no existe tal divisor. Esto prueba T1 para la sustitución global.

## 2. Identidad de bloque largo y signos

Sea F_Q(n)=Σ_{d|n} b(d), con b soportado en cuadrados libres (F_Q depende del radical). Para d≤Q, la suma D_Q sobre todos los divisores de d es 1 si d=1 y cero en otro caso. Por inversión b(d)=μ(d) para d≤Q, incluidos los d no ásperos. En particular, el bloque largo exacto es F_Q(n)−D_Q(n). En la subpoblación áspera fuera de los tubos y extremos, la identidad del 18 dic. da F_Q(n)=1_{n primo}. Entonces el bloque largo vale cero sobre primos y −D(n) sobre compuestos.

Importante: esta última clasificación restringe la suma a n áspero. Fuera de esa subpoblación F_Q=0, pero el bloque largo es −D_Q y no se elimina mediante esta nota. Tampoco puede aplicarse BV sin más al bloque corto restringido por aspereza.

Pongamos k=ω(n) y x_i=log q_i/log n para sus factores (Σx_i=1, x_i≥α porque n≤N). Marcamos un subconjunto como grande si su suma de x supera 1/2. No existen empates reales. La tabla exacta es:

* k=2,4,6,8: D=0; el apareamiento de subconjuntos complementarios tiene el mismo signo y la suma total de μ es cero.
* k=3: D=−2 si todos los x<1/2, y D=0 si alguno excede 1/2. Por tanto no hay débito.
* k=5: si algún x>1/2, D=0. En otro caso, sea A₅ el número de parejas grandes. Las ternas pequeñas son sus complementos, con signo opuesto: D=1−5+(10−A₅)−A₅=6−2A₅. El débito es [6−2A₅]_+; el posible crédito no se pierde en la identidad.
* k=7: todo factor y pareja queda por debajo de 1/2 (los otros cinco factores suman al menos 5α>1/2). Sea A₇ el número de ternas grandes. Las cuaternas pequeñas son sus complementos, y no hay subconjuntos pequeños de cinco o más elementos. D=1−7+21−(35−A₇)+A₇=2A₇−20.

Cuando un factor excede la mitad, los subconjuntos pequeños son exactamente los que no lo contienen; la suma vale (1−1)^(k−1)=0 para k>1. No se estima ninguna de estas identidades mediante el modelo de Hardy–Littlewood.

## 3. Lema geométrico de los siete factores

Sea t=max x_i, correspondiente al primo mayor r. Toda terna grande contiene r. Si una terna que no contiene r tiene suma s>1/2, entonces t≥s/3 y quedan otros tres factores ≥α. Tendríamos 1≥4s/3+3α>2/3+27/80=241/240>1, imposible. En consecuencia A₇≤15 y D≤10.

Si D>0, A₇≥11: en los seis vértices restantes, al menos once parejas satisfacen x_i+x_j>1/2−t. Existe un emparejamiento perfecto compuesto de estas parejas. Prueba: hay quince emparejamientos perfectos de seis vértices; cada arista prohibida se encuentra en tres. A lo sumo cuatro aristas prohibidas excluyen a lo sumo doce emparejamientos. Sumando las tres desigualdades del emparejamiento restante,

    1−t > 3(1/2−t), es decir, t>1/4.

Así, D_+≤10·1_{r>n^(1/4)}. Esta condición es necesaria para el débito, no suficiente. La simplicidad del argumento permite utilizarla en toda la ventana sin buscar configuraciones una a una.

## 4. Cota global del débito

Como antes, quitamos o(M). Fijamos los seis factores menores q₁<…<q₆, A=Πq_i, X=N/A, y cribamos el primo mayor r junto con N−Ar. Si el débito es positivo, r>n^(1/4)≥N^(1/4)/L^(C/4). Escribiendo ahora x_i=log q_i/L para los seis factores fijos, se tiene Σx_i≤3/4+o(1) y log X/L=1−Σx_i≥1/4−o(1). El intervalo tiene longitud ≤X y el mayorante es (8+o(1))𝔖(N)X/(log X)². Al sumar sobre A, los factores 1/q_i se convierten en dx_i/x_i por Mertens (malla fija y después paso al límite, todas las coordenadas ≥α; la frontera es de medida cero). Quitamos la ordenación dividiendo por 6!, ya que la región ampliada y el integrando son simétricos. De aquí el coeficiente superior

    C₇ = 80/6! ∫_{x_i≥α, Σx_i≤3/4} dx₁…dx₆ / (Πx_i · (1−Σx_i)²).

No se pierde un factor de ordenación del mayor: es único y se dejó libre desde el principio. Ponemos u_i=x_i−α y E=Σu_i≤3/40. La desigualdad (α+u)(α+v)≥α(α+u+v) iterada da Πx_i≥α⁵(α+E). El volumen radial de los seis u_i≥0 es E⁵/5! dE. Como 1−6α=13/40,

    C₇ ≤ 80/(6!·5!) ∫₀^(3/40) E⁵ / [α⁵(α+E)(13/40−E)²] dE.

La suma superior de racionales con 1000 intervalos, integrando exactamente E⁵ y minorando los dos factores variables del denominador por separado, da 0.000127258841298320 < 0.000128. No requiere monotonicidad del integrando completo.

## 5. Verificador reproducible (JavaScript; enteros exactos)

```js
const T=1000n,D=80n*T,a=9n*T,c=26n*T,step=6n,S=10n**18n;
let sum=0n;
for(let i=0n;i<T;i++){
 const l=step*i,u=l+step;
 const num=80n*S*(u**6n-l**6n)*D**2n;
 const den=720n*720n*a**5n*(a+l)*(c-u)**2n;
 sum+=(num+den-1n)/den;
}
if(sum!==127258841298320n || sum>=128000000000000n)throw Error("cota");
console.log(String(sum),"/",String(S));

// Control de la tabla en todas las particiones ordenadas de 160,
// con partes >=18 (=9/80 del total). Excluir empates artificiales.
for(let k=1;k<=8;k++){
 let checked=0,skip=0,pos=0;
 function f(a,lo,left){
  if(a.length===k){
   if(left!==0)return;
   let d=0,A=0;
   for(let m=0;m<(1<<k);m++){
    let v=0,h=0;
    for(let j=0;j<k;j++)if(m>>j&1){v+=a[j];h++}
    if(2*v===160){skip++;return}
    if(2*v<160)d+=h%2?-1:1;
    if(2*v>160 && h===(k===7?3:2))A++;
   }
   const t=a[k-1];
   if(k%2===0&&d!==0)throw Error("par");
   if(k===3&&d!==(2*t>160?0:-2))throw Error("3");
   if(k===5&&d!==(2*t>160?0:6-2*A))throw Error("5");
   if(k===7){
    if(d!==2*A-20)throw Error("7");
    if(d>0){pos++;if(4*t<=160||d>10)throw Error("7 positivo")}
   }
   checked++;return;
  }
  for(let v=lo;v*(k-a.length)<=left;v++)f([...a,v],v,left-v);
 }
 f([],18,160);
 console.log(k,checked,skip,pos);
}
```

Salida (k, chequeados, empates excluidos, D positivo en capa 7):
1 1 0 0; 2 62 1 0; 3 967 23 0; 4 5238 346 0; 5 10845 1625 0; 6 8028 2801 0; 7 2119 1001 58; 8 80 106 0.

## 6. Siguiente blanco

En los ásperos, el bloque largo completo queda, salvo o(M), como créditos explícitos de la capa de tres factores y el saldo firmado de las capas de cinco y siete. El débito de siete es ahora ≤0.000128 M. Falta controlar el débito de cinco factores (y el bloque no áspero si se usa expansión global), conjuntamente con el término corto. No es legítimo deducir Goldbach del tamaño de este débito, ni atribuir el margen de Chen a este detector sin una desigualdad que los conecte. La cota unilateral uniforme de paridad sigue abierta.
