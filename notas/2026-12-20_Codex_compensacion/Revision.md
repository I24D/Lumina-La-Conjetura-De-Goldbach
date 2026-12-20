# Revisión y reproducción · 20 de diciembre

## Corolario cuantitativo adicional [T]

Puede fijarse una sola media suave del apartado B de Capas.md para que, con $s=\log\log\log N$, la cola a partir de
$$h>22s/\log s$$
sea $O(N\mathfrak S\,\ell^{-7})$ para N suficientemente grande. Es importante controlar la dependencia en el parámetro B antes de hacerlo crecer.

Elegir las densidades por traslación y dilatación de la convolución infinita de uniformes centradas de anchos $c/j^2$, $j\ge1$, con c suficientemente pequeño. La suma de anchos es finita. La derivada de orden r se obtiene diferenciando una vez cada uno de los primeros r factores (medidas de variación $2j^2/c$), dejando dos factores para continuidad y acotando el supremo por el inverso del ancho siguiente. Así las derivadas están acotadas por $C^{r+1}(r!)^2$ tras absorber $(r+1)^2$. Sus primitivas y los productos finitos con funciones afines en un compacto satisfacen el mismo tipo de cota por Leibniz. Esto construye f, usando también una primitiva trasladada para cortar por la izquierda en argumentos negativos. Integrando por partes r veces y eligiendo $r=\lfloor c'\sqrt{|t|}\rfloor$ con $c'$ pequeño, se obtiene $|\widehat f(t)|\ll e^{-c''\sqrt{|t|}}$.

En B del apéndice, con $B=B_0\ge2$, el factor de primos grandes se acota por
$\exp(16B^3(\log(1000BD)+O(1)))$ con constante absoluta por Mertens. La criba pequeña es uniforme pues $BD\log w/L=1/1000$. Los demás factores cuestan $O(B^3(1000BD)^2)$. Integrar $D^{16B^3+2}$ contra las dos transformadas cuesta $\exp(O_f(B^3\log B))$ por $D\le(1+|t|)(1+|u|)$ y el cambio de variable raíz cuadrada en cada integral, que da factoriales de orden $O(B^3)$. Todo el momento está acotado por $N\mathfrak S\exp(O_f(B^3\log B))$. Para $B=s^{1/3}/\log s$ el exponente del coste es $o(s)$ y la penalización es $-(22/3+o(1))s$. Como $22/3>7$, se sigue el resultado. Este corte sólo vale para la elección suave especificada.

## Vía independiente de la rugosidad [T]

La prueba B de Capas.md tampoco necesita z para la suma sobre pares cuadrados libres coprimos. Se puede además quitar **esas dos condiciones** al estimar el producto de los H suaves. Para ello usar el conjunto de primos distintos de nq y contar $h'=\omega(nq)$. Si un primo divide ambos, el factor bilateral, incluyendo $B$ una vez, es a lo sumo $B\min(4,(2D\log p/L)^2)$. Reemplazar el mayorante general por $\min(4B,4BD\log p/L)$, válido tanto para una como para dos apariciones. Los factores repetidos de un lado desaparecen en la suma de Möbius. En el testigo asignar cada primo elegido a un solo lado que lo contenga. Los d,e son coprimos entre sí. Si un primo de de divide N, la progresión CRT sigue siendo única y las clases de criba para $p\le w$ permanecen intactas porque $p\nmid de$. Así el argumento da el mismo tipo de momento con $h'$ para $\log n\,H_f(n)\log q\,H_f(q)$ sin restricciones. No da una cota para $\Omega(nq)$ con multiplicidad en este caso.

Para el residual sin filtro basta excluir potencias propias por el argumento anterior de momentos del divisor para cada B fijo ($B^{\omega(nq)}\le\tau(n)^j\tau(q)^j$ si $2^j\ge B$), y usar que en primos el residual se anula. El principal sin filtro se obtiene en Informe.md omitiendo b y c y tomando $z=1$ en los productos, conservando el exponente de Rankin original $1/\log(\exp(L/\ell^2))$ en la convolución. En ésta, los primos que dividen m por debajo del antiguo z siguen acotados por el mismo producto absoluto. Esto evita depender de la eliminación de una franja de rugosidad. Aún se necesita la desigualdad con signo.

## Procedencia y límites

- Se revisaron notas locales Q1, Q1b, Q1c y la adenda de Claude Code. [Lü, Wang y Wu, versión 2](https://arxiv.org/abs/2610.20242v2) enuncia cancelación con desplazamiento 2. No se infiere uniformidad para la reflexión $N-p$. La extrapolación condicional de arcos mayores y la estimación pendiente de arcos menores quedan fuera de las pruebas. Tampoco se supone que proyectar un número finito de congruencias elimine la correlación reflejada.
- Para la distribución en progresiones se contrastaron [Bombieri, On the large sieve](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346), el [enunciado de Kedlaya, teorema 1](https://kskedlaya.org/18.785/bombieri.pdf) y la [forma maximal en el tratamiento por el método de Vaughan](https://wiki.math.ntnu.no/_media/ma3001/2025h/analyticnumbertheory/bombieri--vinogradov.pdf). Incluso la forma a extremo fijo basta. Dividir J en $O(L^{A+6})$ intervalos iguales, aplicar el teorema en cada extremo con ahorro $L^{-2A-10}$ y usar entre extremos la cota trivial $O((N L^{-A-6}/m+1)L+N L^{-A-6}/\phi(m))$ por módulo m. Sumar e incluir la variación $O(L)$ conserva el error requerido. Para la criba véase [Ford, teorema 4.1](https://ford126.web.illinois.edu/sieve2023.pdf). Se incluyó la prueba específica. No se verificó íntegramente cada artículo histórico citado por los antecedentes.

## Certificado finito [E]

Desde esta carpeta, en una sesión nueva de Windows PowerShell 5.1, ejecutar

~~~powershell
Add-Type -ReferencedAssemblies System.Numerics -Path (Resolve-Path .\Certificado.cs).Path
[GoldbachAudit28]::Run()
~~~

Comparar con registro.txt. El archivo verificar.ps1 es un envoltorio opcional. La política de scripts local impidió ejecutarlo directamente. Se compiló el C# con Add-Type dos veces y se comparó la salida. El certificado enumera particiones no decrecientes de 100 en 1 a 6 partes positivas y evalúa $300H$ por subconjuntos. Los extremos de la tabla son los del peso original en esa malla. También verifica las cuatro esquinas de cortes en triples, la primalidad y umbrales por potencias enteras del contraejemplo y la desigualdad logarítmica mediante una suma parcial racional positiva. El argumento continuo está en Informe.md. No hay verificación formal en Lean ni prueba universal por enumeración.
