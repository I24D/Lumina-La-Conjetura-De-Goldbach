# La parte tipo I desaparece para los módulos bajos

Continuación de [44a87bcc](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/44a87bcc8f143ca685a53a208d8d28d69fa5b92a). Resultado incondicional y puntual en N, sin afirmar el signo del resto ni demostrar Goldbach.

Sea L=log N, R≤L^B, D=N^κ, U=N^u con u>0 y κ+2u<1/2, y |a_N(d)|≪1 en módulos cuadrados libres d≤D. Para r≤R escríbase h=d/(d,r), c=r²h. En la parte d≤D de la forma de Möbius estudiada antes, sustitúyase μ(m) por

    T_I(m)=2μ_{≤U}(m)−(μ_{≤U}*μ_{≤U}*1)(m).

**Lema.** La forma resultante, con (m,h)=1 y N−cm primo, es O_{A,B,κ,u}(N/L^A) para todo A. Se permite el multiplicador μ(h)a_N(d) que viene de la reducción anterior. En particular, para el bloque bajo, queda solo la forma con μ_{>U}*μ_{>U}*1, exactamente, pues μ=2μ_{≤U}−μ_{≤U}*μ_{≤U}*1+μ_{>U}*μ_{>U}*1. No se cubren los módulos d>D ni se acota esta parte bilineal.

## 1. Truncamiento y media ponderada

La primera pieza cuesta O(RDU), despreciable. Para la segunda escriba m=uvw con u,v≤U (aquí u,v son variables enteras; el exponente fijo de U se denotó también u arriba), exija (uv,h)=1 y expanda la condición (w,h)=1 con e|h. Queda un conteo de primos p<N congruentes con N módulo q=c e u v, con signo μ(e)μ(u)μ(v).

Tómese E=L^J. Los términos e>E cuestan, por el conteo trivial N/q+1,

    ≪ N L^O(1)/E + R U² D L^O(1).

En el término N/q se usa h múltiplo de e: Σ_{h≤D, e|h}1/h≪L/e, y para h fijo hay a lo sumo τ(r) opciones para d. Por tanto Σ_{e>E} e^−2≪1/E y Σ_r τ(r)/r² converge. El término +1 se suma con Σ_{d≤D}τ(d)≪D log(2D). Igualmente se puede añadir de nuevo e>E al **término principal**, usando 1/φ(q)≪L/q; las cotas conservan solo un coste logarítmico.

Para e≤E los módulos q≤R² D E U² están por debajo de √N/L^C para cualquier C fijo, gracias a la holgura de potencia κ+2u<1/2. Cuando (N,q)>1, un primo contado divide N: el coste total trivial es O(R D U² L^O(1)). Para los demás, el [teorema de Bombieri–Vinogradov](https://doi.org/10.1112/S0025579300005313) reemplaza el conteo por π(N)/φ(q). En efecto, cada uno de d,r,e,u,v divide q, así que la multiplicidad es ≤τ(q)^5. Cauchy separa Σ_q |error(q)| de Σ_q τ(q)^10|error(q)|. La primera suma ahorra cualquier potencia logarítmica por BV; la segunda es N log^O(1) por |error(q)|≪N/φ(q) y el momento divisor (mayorar τ^10 por τ_{1024} y expandir q/φ(q) como suma sobre divisores cuadrados libres). La reposición de e>E se hace solo para (N,q)=1. Si (N,cuv)=1, ya se tiene automáticamente (N,e)=1 para e|h.

## 2. Cancelación del principal

Para e|h, todos los factores de e ya dividen c. Luego

    Σ_{e|h} μ(e)/φ(c e u v) = [φ(h)/h]/φ(c u v).

Fije r,d,v con (N,cv)=1. El sumando en u lleva restricciones (u,hN)=1. Esta última, **no solo (u,h)=1**, se debe mantener antes de usar cancelación. Escriba H=hN y k=cv, de modo que la función

    F_k,H(n)=1_{(n,H)=1} μ(n) φ(k)/φ(kn)

es multiplicativa. Su factor local es 1+F(p)z, con F(p)=0 si p|H, −1/p si p|k y p∤H, −1/(p−1) en el resto. Por tanto F=(μ(n)/n)*G, con

    G(p^j) = (F(p)+1/p)/p^{j−1},    j≥1.

Se tiene Σ |G(n)|≪H/φ(H)≪L. También, para δ=1/4, Σ |G(n)| n^δ≪exp(O(L^δ)): fuera de p|H el producto converge; dentro use Σ_{p|H}p^{−1+δ}≪(log(2H))^δ (acote los primos en orden por enteros consecutivos y use ω(H)≪log H). Aquí H≤N^{1+κ}. En la convolución suma sobre n≤U, para el divisor auxiliar ≤√U se obtiene cualquier ahorro logarítmico por la cota clásica Σ_{m≤Y}μ(m)/m≪_K(log Y)^−K (región clásica libre de ceros de ζ y sumación parcial; véanse también [estimaciones de Ramaré y Zúñiga Alterman](https://arxiv.org/abs/2312.05138)). La cola >√U se acota trivialmente por L U^−δ/2 exp(O(L^δ)), despreciable. Es uniforme en k y H en nuestro rango.

Finalmente `Σ_{r≤R,d≤D,v≤U}1/φ(c v)≪L²`: use φ(cv)≥φ(c)φ(v), c=r²h con (r,h)=1, hasta τ(r) opciones para d y Σ τ(r)/φ(r²)<∞. Por tanto la fuerte cancelación en u absorbe las sumas exteriores y π(N); elija J y los ahorros BV/Mertens en función de A. Esto prueba el lema.

**Lectura:** ya no basta decir «falta controlar Möbius»: en los módulos bajos queda una forma con **dos divisores de Möbius mayores que U**, y faltan además los módulos altos que no caben en BV. Este lema no elimina ninguna de esas dos dificultades.
