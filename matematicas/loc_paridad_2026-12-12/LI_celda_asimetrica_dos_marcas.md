# Alternativa asimétrica para la reserva Vaughan

Resultado de Codex, auditado por LUMINA. Usar el mismo rectángulo, cortes y A₀ que en [la reserva impar](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/1bd881d02eedf43d31b049ce66b2d94ec23eb7ac). N par fijo suficientemente grande; r≤log^K N, (r,N)=1, w₁ primo, f₂ realmente primo. Es alternativa a extender la banda simétrica a .0880, **no acumular** ambos cargos.

Tome f₁=pqC, p∈(N^.050,N^.052], q∈(N^.118,N^.1225], P⁻(C)>T=N^.1642. Los dos factores pequeños son únicos, así que no hay solapamiento con la banda de dos primos hasta .0863 ni con los núcleos de tres o más primos pequeños. El recorte de cuadrados en C tiene error o(A₀) por contar ℓ²|f₁ para ℓ>T. En C cuadrado libre, para cada j|C primo el corte corto max(T,Z′/j) admite 1,p,q y, además, solo los v|C, v≠j que cumplen jv≤Z′, T<j,v≤U. El producto pq>N^.168>U y cualquier cruce de un primo marcador con C rebasa U. Por tanto el término Vaughan es log C/log f₁ (≤.832), más log(jv)/log f₁ por arista no ordenada (≤.330).

Para la base, criba superior de C a D=N^.406 y factor 1.46>F(.406/.1642). Usar bloques de pesos superiores y auxiliares como en [la construcción de Iwaniec](https://arxiv.org/html/2109.02851#S5.SS1): extremos inferiores para términos positivos, superiores para negativos. Convierte la condición de Rosser para coordenadas impares en el corte de cuadrados para todas las posiciones (para una posición par, el cubo anterior domina el producto anterior por el cuadrado siguiente). Con paso relativo ε_s^9 y umbral u=D^{ε_s²}, el error relativo del redondeo es O(ε_s), contando por el primo de la posición crítica en un intervalo de masa O(ε_s^7); se absorbe con los auxiliares del lema fundamental. Las modificaciones locales sobre u tienen masa O(log N/u). Fijar ε_s pequeño para que los extremos de cada caja cumplan cortes cuadrados debajo de N^.4061.

En la [Prop. 5.2 de Lichtman](https://arxiv.org/html/2309.08522#S5) coloque pq entero en Q₂≤N^.1745. Los otros dos contenedores tienen capacidades de exponentes .225−Δ+o(1) y .1835−Δ+o(1), correspondientes a Q₁=longitud de w₁ por x^−Δ y Q₁Q₂Q₃=x^{.583−2Δ}, Δ=10^−6. Empacar coordenadas por orden descendente: si la siguiente no cabe en ninguno, el producto de capacidades libres es menor que su cuadrado, contradiciendo el corte de cuadrados y la capacidad total x^{.4085−2Δ}. Reservar x^{Δ/100} para el auxiliar en el tercer contenedor. Los exponentes de las tres restricciones restantes, antes de reservas y o(1), son .9915, 1.90825, 1.791875. Convolucionar por coordenadas de cada caja, dividiendo por los factoriales de las coordenadas iguales y retirando las colisiones por ℓ²|d, ℓ≥u. La secuencia corta de primos cumple Siegel–Walfisz; la larga conserva exactamente la suma de f₂ primo sobre w₂. Polilogaritmos en r y pérdidas por polinomio en log N se absorben en las holguras y en el ahorro. El principal de criba es ≤13.7 H_B A₀: la misma media local de la reserva previa, con .1642 en vez de .1648.

Para la corrección por aristas, fije A=pqjv≤N^.5035 y la clase m módulo A. Las dos formas lineales f₁/A y f₂ evitan primos hasta N^.135, así que [el mayorante conjunto de Selberg y su media local](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b0b600d784bf11ebf764411fafe5837cc831f768) dan 42/.135² por unidad de masa marcada. El error suma o(A₀), pues .5035+2·.135=.7735<.775. La masa armónica de pares j,v es ≤.0037²/2. La de p,q satisface H_B<.001469. Por tanto el cargo total es inferior a .0246 A₀ y, si se elige **esta** aplicación de la reserva .025, el balance es ≤−.0004 A₀. No es una cota del residual global.

Verificador de geometría y constantes. Las cotas e^γ<1.782, e^−γ<.562 y producto local <1.424 siguen del certificado previo; los logaritmos se redondean por serie de atanh.

```js
const S=10n**18n,up=(a,b)=>(a+b-1n)/b;
function ln(a,b){let p=a-b,q=a+b,l=0n,u=0n;for(let i=1n;i<=99n;i+=2n){let x=2n*S*p**i,y=i*q**i;l+=x/y;u+=up(x,y);}return [l,u+up(2n*S*p**101n,101n*q**99n*(q*q-p*p))];}
function ck(x){if(!x)throw Error('FAIL');}
const [l1,u1]=ln(52n,50n),[l2,u2]=ln(1225n,1180n);
ck(u1*u2*1000000n<1469n*S*S);
ck(l1*l2*1000000n>1467n*S*S);
const T=1642n,D=4060n,b=1745n,w=2250n,c=1835n;
ck(D+b===5805n && w+c===4085n);
ck(2n*w+b+2n*c===9915n);
const reg=2n*w+5n*b+2n*c;
ck(32n*reg+70000n===610640n);
ck(16n*reg+7n*(w+c-b)===286700n);
ck(14n*562n*1424n*10n*10000n<137n*5n*10n**6n*T);
ck(2n*1782n*T*100n<146n*D*1000n);
const bn=832n*146n*137n,bd=1000n*100n*10n;
const en=330n*42n*37n**2n*1000n**2n,ed=1000n*135n**2n*2n*10000n**2n;
ck(1469n*(bn*ed+en*bd)*10000n<246n*1000000n*bd*ed);
console.log('PASS: geometría y cargo <.0246');
```
