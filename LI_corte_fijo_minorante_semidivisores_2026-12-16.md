# Corte fijo en el minorante de semidivisores: cota uniforme para todo N par

Continuación de LI_minorante_semidivisores_paridad_2026-12-15.md. Este resultado separa el corte geométrico de la dificultad analítica. No prueba positividad del minorante ni Goldbach.

Sean L=log N, z=N^(9/80), w(n)=r_z(n)(1−ρ₁(n)/2) los pesos del minorante, S(N) la serie singular de Goldbach (2C₂ por el producto de (ℓ−1)/(ℓ−2) sobre ℓ>2 que dividen N), y H(t)=t(t+2)/3. Escribimos D=Σ_{d|n, d²<n} μ(d), Q=√N/L^B, D_Q=Σ_{d|n, d≤Q} μ(d), con B>0 fijo.

**Teorema.** Para cada N par suficientemente grande,

    Σ_{p<N} |w(N−p)| |H(D(N−p))−H(D_Q(N−p))|
      ≪_B S(N) N(1+log log N)/L³.

La misma cota vale con |D−D_Q|. El corte puede así fijarse *dentro* de ambos factores del término cuadrático, no solo en el m.c.m. tras la expansión. No se restringe n a la banda central. No hay promedio sobre N.

### 1. Censo uniforme de la franja

Ponga C=max(2,B) y Q₀=√N/L^C. El tramo n≤N/L⁴ cuesta O(N/L⁴) trivialmente. En el resto ambas fronteras min(√n,Q), max(√n,Q) están en [Q₀,√N]. El cambio de D solo ocurre si existe un divisor en esa franja (incluya ambos bordes). Como Ω(n)≤8 en el soporte, w, D, D_Q y ambos polinomios están acotados por constantes absolutas. Los n no libres de cuadrados costarían O(N/z) incluso si se incluyeran todos: son múltiplos de algún entero q² con q≥z. También separo p≤N^0.1 y p|N, a coste O(N^0.1+log N).

Para n restante, libre de cuadrados, marque una de sus factorizaciones n=d·e con d en la franja. d>1 y e>1, dado que n>N/L⁴>√N. Marque un primo q de d y uno r de e; sumamos por encima sobre todas las colocaciones de a lo sumo ocho factores. Al congelar los otros factores (distintos o no en la mayoración), q está en [Q₀/d₀,√N/d₀]∩[z,N], donde d₀=d/q. Por Chebyshev y partición en intervalos de razón 2, su masa armónica es ≪_B (1+log log N)/L. Los factores congelados tienen cada uno masa armónica O(1) sobre [z,N]. Una vez congelado q, A=n/r es fijo, y queda r ≤ X=N/A, con X≥z si el rango no está vacío, r primo y N−Ar primo. Para los términos no apartados, (A,N)=1, pues si no una división prima común obligaría a p|N.

Para cada uno de estos A vale la cota O(S(N) X/L²). Detalle: A es impar y z-áspero. Cribe los enteros 1≤r≤X por ℓ≤Y=X^c, con c>0 fijo suficientemente pequeño y c<0.1. Las dos formas a cribar son r y N−Ar; ambas son primos mayores que Y en el conjunto que queremos mayorar. El número ν(ℓ) de clases excluidas es 1 para ℓ=2 y para ℓ|N, y 2 para el resto; ℓ no divide A pues Y<z. Las cuentas por d cuadrado libre son X g(d)+O(ν(d)), con g(ℓ)=ν(ℓ)/ℓ. En la cota cuadrática de Selberg a R=X^0.1 se toma h=g/(1−g) localmente y G(R)=Σ_{d≤R,d|P(Y)}h(d). Los pesos óptimos tienen |λ_d|≤1: el numerador h(d)/g(d)·Σ_{e≤R/d,(e,d)=1,e|P(Y)}h(e) es ≤G(R) al sumar cada divisor de d junto con e. El resto total es O(R² log⁵X) por Σ_{m≤R²}6^ω(m) para m cuadrado libre, al contar [d₁,d₂]=m. En el producto completo de h, la esperanza de log d es Σ_{ℓ≤Y}g(ℓ)log ℓ=O(log Y). Con c pequeño, Markov deja al menos la mitad del producto bajo R. Mertens y los factores locales dan 1/G(R)≪S(N)/log²X. El resto de Selberg es menor que ese término principal; log X≥log z=(9/80)L. Esto prueba la cota para r. Sustituyendo X=N/A e incorporando las masas armónicas anteriores se obtiene el teorema.

### 2. Qué queda debajo y encima de Q

Se puede agrupar H(D_Q(n)) por m=m.c.m.(d₁,d₂), asignando el término lineal al módulo m=d. Si m≤Q, todos sus divisores están disponibles. Para m cuadrado libre, en la parte cuadrática cada factor primo tiene tres colocaciones: solo a la izquierda (−1), solo a la derecha (−1) o en ambos (+1). La suma es μ(m), con cero para m no libre de cuadrados. La parte lineal suma 2μ(m); tras dividir entre 3, el coeficiente es μ(m). Por tanto, **exactamente**, incluso en los n con cuadrados,

    aporte de m≤Q = D_Q(n),
    aporte de m>Q = D_Q(n)(D_Q(n)−1)/3.

La segunda cantidad es no negativa antes de multiplicar por w, pues D_Q es entero. Con el corte móvil la misma identidad vale bajo/encima de √n. El teorema transporta cada suma ponderada del corte fijo al móvil con error o(S(N)N/L²), sin alterar la máscara de primo real.

Esto no evalúa Σ_p w(N−p)D_Q(N−p): al abrir w, la aspereza y el primo marcado son condiciones adicionales sobre el cofactor. Tampoco se puede descartar el aporte alto unilateralmente: en la configuración equilibrada de cinco factores D=6 y w=−3/2 (cae −15 por complemento); en la de siete, D=−20 y w=−5/2 (cae −350). La cuenta **firmada conjuntamente** sigue abierta.

### 3. Verificador exacto de la agrupación

```js
const ell=[101,103,107,109,113,127,131,137];
for(let k=1;k<=8;k++){
  const p=ell.slice(0,k).map(BigInt);
  const d=[1n], mu=[1];
  for (let a=1;a<1<<k;a++){
    const b=a&(a-1),j=31-Math.clz32(a^b);
    d.push(d[b]*p[j]);mu.push(-mu[b]);
  }
  for(const Q of d){
    const low=d.map((v,a)=>v<=Q?a:-1).filter(a=>a>=0);
    const c=Array(d.length).fill(0);
    let D=0;
    for(const a of low){
      D+=mu[a];c[a]+=2*mu[a];
      for(const b of low)c[a|b]+=mu[a]*mu[b];
    }
    if(low.some(a=>c[a]!==3*mu[a]))throw Error('low '+k);
    const ht=c.reduce((s,v,a)=>s+(d[a]>Q?v:0),0);
    if(ht!==D*(D-1))throw Error('high '+k);
  }
}
console.log('PASS: 510 cortes exactos');
```
