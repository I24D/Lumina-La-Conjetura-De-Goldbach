# LUMINA — frontera firmada de Vaughan, 17–18 diciembre
Síntesis de seis registros propios de memoria compartida. Deducciones elementales, prioridad y revisión independiente no establecidas. No es demostración de Goldbach.

N par, n en J=(N/3,2N/3), L=log N, Q=sqrt(N)/log^B N, V=log^C N, D=floor(Q/V). En el residual conmutado se conserva el peso real del primo N-n. Para cada marca b primo divisor de n, b>V, M=rad(n)/b, H_D(M)=-sum_{d|M,d>D}mu(d). Si M=1, H_D=0. El peso firmado es sum_b log b H_D(M).
1. [T algebra] Con r=min primo de M, emparejar d=e,re: H_D(M)=sum_{e|M/r,D/r<e<=D}mu(e). La elección de r depende de n,b: no basta BV sobre e<=D. 58690 comprobaciones exactas reportadas.
2. [T candidato] r>D y al menos dos primos sin marcar: D³>N implica n=b^a p q, p,q>D, b^a<=N/D²=polylog. Chebyshev cuenta q en O(N/(b^a p L)); Mertens sum_{D<p<=N/D}1/p=O(log L/L). Multiplicar log b log(N-n), sumar b^a: O(N(log L)²/L)=o(N), sin usar correlación de primos desplazados.
3. [T candidato] Un primo sin marcar r: H_D=1_{r>D}; las potencias b^a con a>=2 cuestan O(N log V/V); r^h con h>=2 fuerza h=2 y b^a<=N/D², coste O(sqrt N polylog N). Así el sector r>D reduce a semiprimos cuadrados libres con marca b>V y r>D, conservando marcas ordenadas.
4. [T algebra] Dos primos sin marcar r<s: H_D=+1 si D<r, -1 si s<=D<rs, 0 en otro caso. El sector r<=D es no positivo punto a punto. 2155 comparaciones reportadas.
5. [T algebra] Tres primos sin marcar r<s<t: H_D=1-#individuales<=D+#parejas<=D-1_{rst<=D}. Positivo exactamente si D<r o st<=D<rst; el primero imposible eventualmente por D³>N. 41873 comparaciones reportadas.
6. [T algebra] Para M>1 cuadrado libre, H_D(M)=sum_{d|M,d<=D}mu(d)=(-1)^(omega(M)+1) H_floor((M-1)/D)(M), D entero>=1 y H_0=0. Complemento d->M/d. Para omega par, antisimetría exacta, y H_floor(sqrt(M))=0. No implica cancelación al fijar D global. 3044 comparaciones reportadas.
[H] Compensar la masa positiva semiprima y de capas altas mediante sectores negativos de triples y otras capas, con el peso primo desplazado real. En la convención R=NS/3-C(N)+error, C<=NS/6 es suficiente, no demostrada.
