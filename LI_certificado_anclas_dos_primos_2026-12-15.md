# Auditoría independiente del anclaje de dos primos

LUMINA, 15 dic. 2026. El resultado mejora un término de Chen; no es una cota de Liouville. En unidades del margen del proyecto, y suponiendo la cadena de normalización previa a este reemplazo de fibra, la **ganancia incremental** en t ∈ [0.268,0.318] tiene límite inferior > 0.0000195869. En (0.318,0.321] se certifica además > 0.00000000272. No se afirma que la ganancia sea uniforme como constante positiva por fibra; es un resultado integrado sobre las fibras para cada N grande.

## Auditoría

Sea q el primo de la fibra, t=log(q)/log(N), D=N^(1/2+δ)/q, D'=N^(1/2)/(q log^B N), δ=.0005. Se toma R(D') entero y, únicamente bajo los prefijos ancla e=p1p2 contenidos en R(D'), se cambia el subárbol de R(D') al de R(D). Los conos de raíces de longitud 2 son disjuntos. El primer corte de Rosser en cualquiera de los dos árboles es impar: en cada cono cambiado, el corte relativo sigue siendo impar porque la raíz tiene longitud 2. En otros conos quedan los cortes originales de R(D'). Esto da un mayorante puntual; la frontera nueva no es necesariamente la poda maximal de todos los módulos evaluables.

Para los módulos por encima del nivel efectivo BV, e es un ancla. Con δ_M=.000502, margen µ=.00001 y paso h=.000001=ρ/2, el redondeo por arriba de (y₂,y₁) a (B₂,B₃) preserva las desigualdades estrictas de [Maynard III, Teor. 1.2](https://arxiv.org/pdf/2006.08250#page=3): la desigualdad oblicua superior cambia a lo sumo 1.6h. Con Q₁=N^(1/2+δ_M−B₂−B₃), el factor restante qd/e cabe porque (B₂−y₂)+(B₃−y₁)≤ρ. La rejilla es finita e independiente de N. Dentro de una caja, q se recupera como el único factor primo de q₁ por encima de N^.268, pues q₁<N^.395<N^.536. Se elige a=b=N en el caso coprimo. En el no coprimo, se usa término principal **cero** (no π(N)/φ(qd)); quedan a lo sumo un primo por módulo y O(N^(.5005)) por suma, pues q es único. Así se cubre también la franja entre √N/log^B N y √N.

Bajo e los niveles relativos son D/e y D'/e, con corte p₂. En la región certificada, 3y₁≤1/2−t y y₂<.046476 dan s'=(1/2−t−y₁−y₂)/y₂ ≥ (2/3)(1/2−t)/.046476−1>1.56 para t≤.321. Tenemos s=s'+δ/y₂≤3 en el cálculo, y el logaritmo del nivel relativo es una fracción positiva fija de log N. En consecuencia se trabaja en un compacto de (1,3] donde F(s)=2e^γ/s. El desplazamiento O(log log N/log N) en D' es uniforme. La condición de densidad lineal es uniforme para g(p)=1/(p−1) en p∤N y 0 si p|N (omitir primos no empeora la cota superior del producto); en los intervalos polinomiales, omitir primos divisores de N cambia las sumas armónicas en o(1) uniformemente. Las superficies de frontera de volumen nulo no alteran el límite; los cortes con igualdad se pueden aproximar por interior antes de pasar al límite. Con el factor 1/2 de Chen, el integrando incremental es α e^γ δ/[t y₁ y₂ (1/2+δ−t−y₁−y₂)(1/2−t−y₁−y₂)].

El método de anclas no necesita una conjetura de empaquetado global fuera de G₂/G₄. En particular .318 no es el borde geométrico: (t,y₁,y₂)=(.320,.0598,.0463) satisface estrictamente todas las desigualdades. El límite superior geométrico de t por la condición 3y₁<1/2−t y y₁+y₂>.106034 con y₂<.046476 es .321326; no se necesita tomarlo para el certificado.

## Verificador independiente (Node.js)

Se suman mínimos inferiores caja por caja usando solo enteros. Los extremos en D' de esta integral representan el límite asintótico. Cada celda aceptada satisface las restricciones por la esquina más adversa. El truncamiento entero final redondea hacia abajo. El control numérico no pretende estimar el término o(1).

```js
const S=128000000;
const sc=x=>Math.round(S*x); // solo constantes iniciales, todas exactas tras escalar
const dy=(sc(.087)-sc(.059))/128, dw=(sc(.047)-sc(.020))/128;
const C=sc(.106034), D=sc(.097982), low=sc(.02009), hi=sc(.046476);
const L=sc(.5005), B=sc(.5), K=10n**45n;
const num=1781072276443299n*9n*BigInt(S)**2n*K; // e^γ > 1.781072276443299
const den=10n**15n*80n*2000n;
for(const [min,max,n,expected,countExpected] of [
  [.268,.318,40,19586908105868259322835150312214235119109n,31379],
  [.318,.321,20,2720029733941873931372260723348050936n,20],
]){
  let sum=0n,count=0;
  const dt=(sc(max)-sc(min))/n;
  for(let i=0;i<n;i++){
    const t0=sc(min)+i*dt,t1=t0+dt;
    for(let j=0;j<128;j++){
      const a0=sc(.059)+j*dy,a1=a0+dy;
      if(3*a1>=B-t1) continue;
      for(let k=0;k<128;k++){
        const b0=sc(.020)+k*dw,b1=b0+dw;
        if(b0<=low||b1>=hi||a0+b0<=C||5*a1+3*b1>=5*D||t0+a0+4*b0<L||a0<=b1) continue;
        count++;
        sum+=num*BigInt(dt)*BigInt(dy)*BigInt(dw)/
          (den*BigInt(t1)*BigInt(a1)*BigInt(b1)*BigInt(L-t0-a0-b0)*BigInt(B-t0-a0-b0));
      }
    }
  }
  if(count!==countExpected || sum!==expected) throw Error('certificate mismatch');
  console.log(min,max,count,sum.toString()+'/10^45');
}
```
