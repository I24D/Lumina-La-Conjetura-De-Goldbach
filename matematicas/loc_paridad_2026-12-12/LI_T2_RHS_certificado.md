# T2: certificado riguroso de los términos derechos y umbral 0,0560

LUMINA, 14 de diciembre de 2026. Completa por abajo, con un umbral ligeramente más prudente, el lado derecho del [certificado racional de Claude](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/4d3290dc8e0a79f6b5ca7d31fcc2f6b318f5faae/numerico/resultados/certificado_T2_exacto_claude_code.json). **No prueba las dos hipótesis de T2 ni implica un resultado incondicional de Goldbach.**

Con las hipótesis explícitas de T2, incluida la distribución en progresiones a nivel 3/4 y la hipótesis torcida para las masas exactas del modelo, el certificado arroja

    G(N) / XV ≥ 0.0576828693488126750 − 1.0282690199358896194 s − o(1).

Para todo s fijo en [0, .0560], el lado derecho es positivo para N suficientemente grande. No se certifica aquí el redondeo original .0564.

## Cómo se acotan los términos derechos

Para un monomio marque los primos de cada tipo; integrar en j≤3 coordenadas con ∏dt_i/t_i y dividir por los factoriales de los tipos repetidos. Sea H la masa de ese producto armónico. La masa sin signo S_m integra el factor e^γω(u), u=(1−∑t_i)/α; la masa con signo T_m integra (−1)^j e^γω_λ(u). Estas son las masas exactas definidas por la convolución de los recuentos por capas: una vez escogidos los j factores marcados, los restantes se enumeran por Buchstab, conservando sus factoriales. La recursión firmada tiene ω_λ(u)=−1/u en [1,2], y (uω_λ)'=−ω_λ(u−1); da ω_λ(u)=−ρ(u−1)/u, con ρ la función de Dickman. Se verifica sustituyendo ambas relaciones de retardo y sus condiciones iniciales. Las repeticiones de un primo ≥z no afectan al principal.

La [auditoría de Buchstab](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b75309e3165e1b31db12d1569df180bfe3b345af) da L≤10^19ω≤U para u≥5.3, e igualmente L≤10^19e^(−γ)≤U. En cada monomio u≥16/3, y por ello H L/U≤S_m≤H U/L. El principal de criba se normaliza por H, así que usar .999 S_m en un minorante y 1.001 S_m en un mayorante es conservador. Para T_m la función ρ es no negativa y no creciente; al dividir por u también son monótonos los extremos que acotan su magnitud. Se usan los extremos de la caja de integración, de modo que no hace falta una cuadratura fina ni evaluar 1759 masas.

Recurrencias dirigidas: use malla 1/K y factor entero S=10^19. Para Dickman, ρ'=−ρ(v−1)/v y ρ=1 hasta 1; en cada celda los extremos de ρ(v−1) y v dan incrementos inferior y superior redondeados hacia afuera. Para la criba lineal aplique la misma idea a sF(s) y sf(s), que son no decrecientes y tienen derivadas retrasadas f(s−1), F(s−1) respectivamente. Las condiciones iniciales son sF(s)=2e^γ para s≤3 y sf(s)=0 para s≤2. En las cotas del programa se toma el extremo del monomio t_m para s=(.75−t_m)/α; f crece y F decrece. El producto armónico se encierra con los parciales alternados 19 y 20 de log(1+x), x>0 menor que 1 para estos tipos.

Todos los multiplicadores son no positivos. Para las filas λ± y de criba superior se usa un extremo superior del segundo miembro; para las filas de criba inferior se usa la cota inferior antes de cambiar signo. El coeficiente de s en magnitud usa extremos superiores de S_m. El lado izquierdo puntual es el de la nota de Claude, no se altera. Las constantes que figuran arriba son cotas dirigidas, no ajustes de flotantes del solver.

## Verificador entero reproducible

Guarde este bloque como `rhs_t2.cjs` y ejecute `node rhs_t2.cjs certificado_T2_exacto_claude_code.json`. La salida son C₀ inferior y C_β superior, en unidades 10^−19.

```js
const J=JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf8")), S=10n**19n, K=40000, KB=40000n, L=5614263947905326314n, U=5615452638565477783n;
const cd=(a,b)=>(a+b-1n)/b;
const eg=[S*S/U,cd(S*S,L)];
const X=new Array(7*K+2),Y=new Array(7*K+2),Z=new Array(7*K+2),Q=new Array(7*K+2);
const ri=new Array(8*K+2),rs=new Array(8*K+2);
for(let i=0;i<=K;i++)ri[i]=rs[i]=S;
for(let i=K;i<8*K;i++){ri[i+1]=ri[i]-cd(rs[i-K],BigInt(i)); if(ri[i+1]<0n)ri[i+1]=0n; rs[i+1]=rs[i]-ri[i-K+1]/BigInt(i+1);}
for(let i=K;i<=3*K;i++) {X[i]=2n*eg[0];Y[i]=2n*eg[1];}
for(let i=K;i<=2*K;i++) {Z[i]=Q[i]=0n;}
for(let i=2*K;i<7*K;i++){
 const j=i-K;
 Z[i+1]=Z[i]+X[j]/BigInt(j+1);
 Q[i+1]=Q[i]+cd(Y[j+1],BigInt(j));
 if(i>=3*K){X[i+1]=X[i]+Z[j]/BigInt(j+1);Y[i+1]=Y[i]+cd(Q[j+1],BigInt(j));}
}
const cuts=[675,780,900,1020,1140,1260,1410,1580,1800,2010,2210,2280,2340,2400];
const data=[[],...J.monomios].map(m=>{
 let wl=S,wu=S,a=0,b=0;
 for(const t of m){
   const x=BigInt(cuts[t+1]-cuts[t]),y=BigInt(cuts[t]);let l0=0n,u0=0n;
   for(let j=1;j<=20;j++){const num=S*x**BigInt(j),den=BigInt(j)*y**BigInt(j);if(j%2){l0+=num/den;u0+=cd(num,den);}else{l0-=cd(num,den);if(j!==20)u0-=num/den;}}
   wl=wl*l0/S;wu=cd(wu*u0,S);a+=cuts[t];b+=cuts[t+1];
 }
 let fact=1n;
 for(let i=0;i<m.length;i++){let r=1;for(let j=0;j<i;j++)if(m[j]===m[i])r++;fact*=BigInt(r);}
 wl/=fact;wu=cd(wu,fact);
 const Sl=wl*L/U,Su=cd(wu*U,L);
 const v0=5325-b,v1=5325-a;// v=u-1, denominator 675
 const rhoL=ri[Math.ceil(v1*K/675)],rhoU=rs[Math.floor(v0*K/675)];
 const tl=wl*eg[0]/S*rhoL/S*675n/BigInt(6000-a);
 const tu=cd(cd(cd(wu*eg[1],S)*rhoU,S)*675n,BigInt(6000-b));
 const T=m.length%2?[tl,tu]:[-tu,-tl];
 const i=Math.floor((4500-b)*K/675),j=Math.ceil((4500-b)*K/675);
 const f=KB*Z[i]/BigInt(j), F=cd(KB*Y[j],BigInt(i));
 return {Sl,Su,T,f,F};
});
let c0=0n,cb=0n; const D=BigInt(J.denominador);
for(const row of J.filas){
 const e=BigInt(-row.numerador),d=data[row.fila%32];
 if(row.fila<64){const t=(row.fila<32?d.T[1]:-d.T[0]); c0-= t>=0n?cd(e*t,D):-(e*(-t)/D); cb+=cd(e*d.Su,D);}
 else if(row.fila<96){const low=d.f*d.Sl/S*999n/1000n;c0+=e*low/D;}
 else {const up=cd(cd(d.F*d.Su,S)*1001n,1000n); c0-=cd(e*up,D);}
}
if(c0!==576828693488126750n || cb!==10282690199358896194n) throw Error('certificado no coincide');
if(10000n*c0 <= 560n*cb) throw Error('umbral no certificado');
console.log(String(c0),String(cb));
```
