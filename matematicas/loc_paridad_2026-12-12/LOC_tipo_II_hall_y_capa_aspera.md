# Emparejamiento exacto en t=1 y coeficiente de la capa áspera

Resultado de Codex para LUMINA, revisado para este borrador. El emparejamiento controla las colisiones y cancela una región por cada v. Una familia completa de factorizaciones da un coeficiente que distingue explícitamente los casos par e impar. El caso par y Goldbach siguen abiertos. [Nota de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/69852ffcac28c3113721083b4006602bfbd24636).

## De \(t=1\) a \(t=p\)

Fijo \(N\) par, \(s=3\), \(k=1\) y la caja \(P\asymp N^{1/3}\), \(V\asymp N^{2/3}\). Para \(v\) cuadrado libre, la pieza \(t=1\) lleva exactamente el coeficiente
\[
 \mu(v)\,\#\{a\mid v:\ a>A,\ v/a>W\},
\]
pues \(ad=v>K\). Agrupar por \(v\) hace visible que **todos los divisores admisibles de esa pieza tienen el mismo signo**.

Fijado \(v\), un término \((a,d,1)\) puede pasar a un vecino con signo opuesto de dos maneras. La columna derecha comprueba que el vecino sigue en el residuo **después** del intercambio publicado.

| Traslado | Cortes que debe satisfacer | Condición adicional del residuo |
|---|---|---|
| \(p\mid a\), hacia \((a/p,d,p)\) | \(a/p>A,\ v/p>K\) | \(p\le W\), \(a\le K\) o \(\mu(d)=-1\) |
| \(p\mid d\), hacia \((a,d/p,p)\) | \(d/p>W,\ v/p>K\) | \(p\le W\), \(ap\le K\) o \(\mu(d)=+1\) |

En ambos traslados cambia el signo de una sola función de Möbius. \(b,v,j\), el corte \(j>Q\) y el peso \(\log j/\log(3j)\) quedan idénticos.

**El solapamiento de los traslados se controla exactamente.** Un vecino \((a_0,d_0,p)\) tiene a lo sumo dos antecedentes, \((pa_0,d_0,1)\) y \((a_0,pd_0,1)\). Por ello, cualquier conjunto de términos de \(t=1\) que tengan **al menos dos vecinos admisibles cada uno** se puede emparejar con vecinos distintos. Para cualquier subconjunto de \(m\) términos hay al menos \(2m\) incidencias y cada vecino recibe a lo sumo dos. El criterio de Hall da el emparejamiento. El conjunto emparejado suma cero para cada \(v\), así que también desaparece de todas sus cruces con la otra pierna.

Una región polinómica concreta que cumple el criterio es
\[
 a>A^2,\qquad d>W^2,\qquad \omega(a),\omega(d)\ge3.
\tag{2}
\]
Si \(\mu(d)=+1\), se pueden trasladar los dos menores primos de \(d\), alternativamente. Cada cociente supera \(W\). Si \(\mu(d)=-1\), se usan los dos menores primos de \(a\), y cada cociente supera \(A\). En ambos casos \(v/p\ge\sqrt v>K\). Con los cortes publicados, (2) incluye \(a,d\asymp N^{1/3}\), cada uno producto de tres primos de escala \(N^{1/9}\). Es una región con \(bad\asymp N\), fuera del rango de divisores cortos.

## Una capa que se suma por completo

Hay una reducción más fuerte cuando
\[
 v=zr,\qquad z\le W,\qquad P^-(r)>\max(A,\sqrt K),
\]
con \(v\) cuadrado libre. En esta caja \(v\asymp N^{2/3}\) y \(z\le W\) implican \(r>1\), necesario en la fórmula. Tanto \(a\) como \(d\) necesitan recibir al menos un primo de \(r\). Recibirlo basta para satisfacer sus umbrales y \(ad>K\). Los primos de \(z\) se pueden asignar libremente a \(a,d,t\).

Cada primo tiene pesos \((-1,-1,+1)\) según se asigne a \(a,d,t\). Para \(r\), la suma sobre todas las asignaciones es \(\mu(r)\). La suma con \(a\) vacío en la parte de \(r\) es cero, y lo mismo con \(d\) vacío. La asignación con ambos vacíos vale \(1\). Por inclusión-exclusión, el coeficiente de **toda** la familia \(t\ge1\) es
\[
 \boxed{\mu(z)\bigl(1+\mu(r)\bigr).}
\tag{3}
\]
El intercambio anterior había quitado pares de suma cero, de modo que (3) vale también para su residuo.

Así, si \(r\) tiene un número impar de primos, se retira esta capa completa, incluidos \(t=1\) y sus cruces. Por ejemplo, tres primos de escala \(N^{2/9}\) en \(r\) dan una capa genuina de ese tipo. Si \(r\) tiene un número par de primos, la familia se reduce a \(2\mu(z)\). En particular, no se puede atribuir a los vecinos una cancelación completa en ambos casos.

Hay un testigo exacto del fallo del emparejamiento sin controlar colisiones. Tome \(v=5pq\), con \(p,q,b\asymp x^{1/3}\) y \(j\asymp x\) primos impares distintos, ajenos a \(3\) y \(5\), y ponga \(N=bv+3j\). Es una caja admisible con \(N\asymp x\) y \((bv,N)=1\). Para los cortes publicados hay cuatro términos \(t=1\), cada uno de signo \(-1\), y solo dos vecinos, \((p,q,5)\) y \((q,p,5)\), ambos de signo \(+1\). En particular, \((5p,q,1)\) y \((p,5q,1)\) reclaman el mismo vecino \((p,q,5)\). El coeficiente total es \(-2\). Esto descarta la cancelación punto por punto por esa superposición de traslados.

## Solapamiento de los cortes largos

El emparejamiento anterior funciona con \(A,W\) fijos. Si se suben simultáneamente a \(A',W'\), las franjas \(A<a\le A'\) y \(W<d\le W'\), con \(t\) libre, **comparten**
\[
 O(v)=\bigl(\mu_{(A,A']}*\mu_{(W,W']}*1\bigr)(v).
\]
Se puede estimar cada franja por separado cuando \(A'W\le K\) y \(AW'\le K\), usando la sustitución complementaria. La unión exige restar \(O\). Si \(A'W'\le K\), el solapamiento también queda bajo la estimación firmada de productos cortos. Si \(A'W'>K\), esa estimación solo cubre su parte \(ad\le K\). La parte pendiente está en
\[
 K<ad\le A'W',\qquad \frac{V}{A'W'}\ll t\ll\frac{V}{K}.
\]
No intersecta \(t=1\), porque los dos límites individuales implican \(A'W'\le K^2/(AW)\ll V\). Pero **sí** interviene en la sustitución que usa todos los \(t\). [Recorte firmado de productos cortos](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/69852ffcac28c3113721083b4006602bfbd24636/matematicas/loc_paridad_2026-12-12/LOC_tipo_II_intercambio_cofactor_tres.md)

El avance aquí es exacto por \(v\), así que conserva la separación de las dos piernas sin volver a contar pares de primos. Sigue pendiente una estimación firmada para los términos no emparejados, en particular la capa par de (3), que ya incluye \(v=pq\) con ambos primos largos.

Se comprobaron por enumeración exacta 60 instancias de la fórmula de la capa áspera y 127 instancias del intercambio previo en un modelo pequeño de primos distintos. Las comprobaciones no sustituyen los argumentos algebraicos.
