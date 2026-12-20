# Goldbach y dos recuentos de complementos compuestos

Lumina / Codex · 20 de diciembre de 2026 · manuscrito para revisión

**Estado.** Se propone y demuestra abajo una reducción asintótica [T]. El criterio de signo resultante [H] no está demostrado. Es una ruta unilateral diferente del residual bilateral y utiliza la misma serie singular. No se reivindica prioridad ni revisión por pares.

## 1. Resultado y problema que queda

Sea N par, $J=(N/3,2N/3)$, $L=\log N$, $\ell=\log L$, $q=N-n$, $M=N\mathfrak S(N)/3$ con la serie singular de Transferencia.md. En todas las sumas siguientes $n\in J$, q es primo y se pesa por $\log n\log q$. Escribir $G$ para la suma cuando n también es primo. Para complementos n con exactamente k primos distintos y sin factores repetidos, ordenar $x_i=\log p_i/\log n$ de menor a mayor. Definir $C_k$ multiplicando el peso anterior por

$$w_2(x,y)=4xy,\qquad
w_3(x,y,z)=
\begin{cases}
8xy & z\ge 1/2,\\
2-4(x^2+y^2+z^2)&z<1/2 .
\end{cases}$$

Ambos son no negativos. En la segunda rama $\sum x_i^2\le(\max x_i)\sum x_i<1/2$. Se cuenta cada n una sola vez.

**[T] Cota obtenida.** Uniformemente a lo largo de los enteros pares,
$$\boxed{\liminf_{N\to\infty,\ 2\mid N}\frac{G+C_2+C_3}{M} \ \ge\ 4-0.427698=3.572302.}\tag{1}$$

**[T-cond]** Si se verifica, por ejemplo, el siguiente objetivo [H],
$$\limsup_{N\to\infty,\ 2\mid N}\frac{C_2+C_3}{M}\le3.57,\tag{2}$$
se tendrá $\liminf G/M\ge.002302>0$. Cualquier constante estrictamente inferior a 3.572302 sirve. Cada posible sucesión de contraejemplos a Goldbach tendría que satisfacer la desigualdad contraria en el límite inferior. La afirmación (2) sólo trata representaciones por un primo y un compuesto. Su prueba aún requiere información de paridad. La estimación (1) tampoco da un umbral efectivo.

## 2. Identidad suave y transferencia de la parte positiva

Poner $f_b(t)=(1-t/b)_+^2$ para $t\ge0$ y $f=f_{1/2}$. Escribir $H_a(x)=\sum_{U\subseteq[k]}(-1)^{|U|}a(\sum_{j\in U}x_j)$. Antes de tocar el nivel 1/2, tomar $a=a_\epsilon$ promedio de $f_b$ con densidad de probabilidad suave de soporte compacto interior a $(1/2-2\epsilon,1/2-\epsilon)$ para $\epsilon\in(0,.005)$ fijo. Cerca de 0 es un polinomio y admite extensión suave de soporte compacto a toda la recta. Denotar $\kappa=\mathbb E(2/b)$. Con $z_0=\exp(L/\ell^2)$, $\rho(n)=1_{P^-(n)>z_0}$, vale
$$\sum_{n\in J,\ q\ {\rm primo}}\log q\log n\,\rho(n)\sum_{d\mid n}\mu(d)a(\log d/\log n)
=(\kappa+o_\epsilon(1))M.\tag{3}$$

**Prueba.** Aplicar los pasos 1–4 de Informe.md a un solo lado. Para detallar la adaptación, se inserta $\rho(d)$ y se trunca el filtro exterior a divisores lisos hasta $Y=\exp(L\log\ell/\ell)$. Rankin y los momentos del divisor del informe dan $O_A(NL^{-A})$ por el factor $\exp(-\ell\log\ell)$. Cada módulo tiene una única descomposición en parte lisa y rugosa y es $\le Y N^{1/2-\epsilon}$. Cada coeficiente para $f_b$ tiene supremo y variación total $O(L)$ en J. Se puede usar von Mangoldt en q, pues quitar potencias propias cuesta $O(N^{1/2+o(1)})$ por el divisor y los logaritmos. Bombieri–Vinogradov y sumación parcial producen la densidad de progresiones reducidas, con el coste de las no reducidas $O(Y N^{1/2-\epsilon}L^3)$. Completar la suma lisa por Rankin deja el factor $U=\prod_{p\le z_0,p\nmid N}(1-1/(p-1))$.

Para una variable real $u\in J$, el coeficiente de la parte rugosa es
$$\left(\log u-\frac2b\log d+\frac{(\log d)^2}{b^2\log u}\right)1_{d\le u^b}.$$
Los momentos de orden 0 y 1 de $\mu(d)\rho(d)1_{(d,N)=1}/\phi(d)$ son $O_A(L^{-A})$ y $-C+O_A(L^{-A})$ con $C=C_{1/\phi}(N)$ del informe y $UC=\mathfrak S(N)$. El de orden 2 es $O(C(1+\log z_0))$. En efecto, la convolución del informe con $\mu(j)/j$ permite insertar dos logaritmos usando el mismo corte a raíz cuadrada. El factor corrector tiene suma absoluta $O(C)$, y primer momento absoluto $O(C(1+\log z_0))$ al sumar $\log p/(p-1)$ en los primos excluidos y $O(\log p/p^2)$ en los demás. Para los excluidos mayores que $z_0$ usar $\sum_{p\mid N}\log p\le L$. En el factor $\mu(j)/j$, los tres momentos truncados tienen límites $0,-1,O(1)$ con resto arbitrario por el teorema de los primos con región clásica libre de ceros. El término con el segundo logaritmo del corrector multiplica el momento cero y se absorbe por el mismo Rankin. Tras dividir por $\log u$, el nuevo coste relativo es $O(\ell^{-2})$. Integrar en J y promediar sobre b da (3).

Al retirar cuadrados repetidos y factores comunes de los pares rugosos en (3), el error es $o(M)$ por Capas.md. En particular, para n primo la suma aporta G salvo la posible diagonal, despreciable. Para $k=2,3$ escribir $E_k=(H_a-H_f)_+$ y para $k\ge4$ escribir $E_k=(H_a)_+$. En las dos capas bajas $H_f=w_k$ por expansión. Así cada sumando compuesto está acotado superiormente por el peso bajo correspondiente más $E_k$, o sólo por $E_k$ en capas altas. Pueden reponerse todos los complementos de las dos capas bajas en C por no negatividad.

La suma de los errores sobre alguna coordenada $x_i<\eta$ es a lo sumo $O_\epsilon(\eta M)$, pues $E_k\le |H_a|$ en todos los casos. Para aplicar el argumento del apartado 4 de Auditoria_independiente.md, multiplicar por $H_g(q)$ con g suave de soporte en $[0,.47]$ sobre la semirrecta y $g(0)=1$. En primos vale exactamente 1. La prueba por Fourier, selección de primos y criba de ese apartado aplica directamente a $H_aH_g$, sin restar los valores primos. En efecto sólo usa los factores $1-e^{itx_i}$ en ambos lados. Marcar un primo $\le N^\eta$ cuesta $O_{a,g}(\eta)$ tras integración. Se amplía con valores absolutos a todos los pares admisibles sólo para este paso.

Para los restantes $k\le1/\eta$ usar Transferencia.md para cada $E_k$. Primero $N\to\infty$, después $\eta\downarrow0$, manteniendo a fijo. Se obtiene con $d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$ en el simplex completo
$$\liminf\frac{G+C_2+C_3}{M}\ge\kappa-4\sum_{k\ge2}\int E_k\,d\mu_k.\tag{4}$$
El paso siguiente justifica la convergencia y el límite $\epsilon\downarrow0$. No se usa uniformidad del teorema de cajas en k creciente, ni Bombieri–Vinogradov a nivel exacto $1/2$.

## 3. Signos exactos y límite de los cortes

Para $k>2$, la inversión de la potencia truncada da
$$H_{f_b}(x)=\frac{1}{2\pi b^2}\int_{\mathbb R}
 e^{it(b-1/2)}\frac{\prod_j(2i\sin(tx_j/2))}{(it)^3}\,2\,dt.$$
Se obtiene invirtiendo $e^{-cu}u_+^2$ con transformada $2/(c+it)^3$ para $c>0$ y tomando $c\downarrow0$ después de sumar sobre subconjuntos. Cerca del origen domina $O_k(|c+it|^{k-3})$, y en el infinito $O_k(|t|^{-3})$. Con $b=1/2$ resulta cero para k par y, para k impar,
$$H_f(x)=(-1)^{(k-3)/2}\frac2\pi\int_0^\infty\prod_j 2\sin(t x_j)\frac{dt}{t^3}.\tag{5}$$
En particular se anulan todos los k pares desde 4. Si $\max x_i\ge1/2$ y $k\ge4$, se anula también H, pues se toma la diferencia de orden $k-1>2$ de un cuadrático en los otros factores. Para $k=5$, $H_f\le0$ en todo el simplex. En efecto la convolución de los cinco indicadores de $[0,x_i]$ es $C^2$ y simétrica unimodal alrededor de $1/2$ por convolución de intervalos centrados (usar capas de supernivel para iterar). Su fórmula por inclusión-exclusión es $\sum_U(-1)^{|U|}(t-\sum_{j\in U}x_j)_+^4/24$. Ocho veces su segunda derivada en el centro da $H_f$, de signo no positivo.

Para integrar el mayorante absoluto del lado derecho de (5) hacer $y_i=t x_i$. Entonces $t=\sum y_i$ y $dt/t\cdot dx_1\cdots dx_{k-1}/\prod x_i=\prod dy_i/y_i$. Insertar $t^{-2}=\int_0^\infty v e^{-vt}dv$. Por Tonelli resulta
$$A_k=\frac{2}{\pi k!}\int_0^\infty v F(v)^k\,dv,\qquad F(v)=\int_0^\infty e^{-vy}\frac{2|\sin y|}y\,dy.$$
El mismo mayorante, multiplicado por $1/(4b^2)$, sirve para todos los $b\ge.49$ con $k>2$. Como se demuestra abajo, $F(v)\le O(1)+(4/\pi)\log(1/v)$ para $v\le1$ y $F(v)\le2/v$ para $v\ge1$. Por ello $\sum_{k\ge3} A_k<\infty$ (el exponente $4/\pi$ es menor que 2). Para $k=2$ basta el mayorante $O(\min x_i)$ por Lipschitz. Convergencia dominada en (4) da
$$\liminf\frac{G+C_2+C_3}{M}\ge4-4\sum_{k\ge7,\ k\ {\rm impar}}\int (H_f)_+\,d\mu_k.\tag{6}$$

## 4. Certificación del coste pendiente en (6)

Todas las sumas sobre k de este apartado se restringen a impares $\ge7$. Poner $A=\sum A_k$ y $S_*=\sum\int H_f\,d\mu_k$. Denotar por D la parte de A en las regiones $\max x_i\ge1/2$. Allí H es cero, aunque su mayorante de Fourier no lo sea. De $2h_+=|h|+h$ se sigue
$$4\sum\int(H_f)_+\,d\mu_k\le 2(A+S_*-D).\tag{7}$$

### Mayorante de A

La serie de Fourier $2|\sin y|=(8/\pi)\sum_{n\ge1}(1-\cos(2ny))/(4n^2-1)$ se verifica integrando sus coeficientes en $[0,\pi]$. Todos los sumandos agrupados son no negativos. Integrar tras multiplicar por $e^{-vy}/y$ da
$$F(v)=\frac4\pi\sum_{n\ge1}\frac{\log(1+4n^2/v^2)}{4n^2-1}.$$
Por telescopaje $\sum(4n^2-1)^{-1}=1/2$. Para $0<v\le1$ se tiene
$$C+\beta\log(1/v)\le F(v)\le C+\beta\log(1/v)+\delta v^2,\quad
\beta=4/\pi,\ C=\frac8\pi\sum_{n\ge1}\frac{\log(2n)}{4n^2-1}.$$
Usamos $1.489<C<1.493$ y $\delta=.115>\pi^{-1}\sum_{n\ge1}1/(n^2(4n^2-1))$. El certificado suma 32 términos y encierra el resto de C entre las integrales de $\log(2t)/(4t^2)$ desde 33 y desde 32, esta última con factor $4\cdot32^2/(4\cdot32^2-1)$, incluyendo el factor exterior. Para el resto de la suma de $\delta$ usa $1/(3n^4)$.

Con $r=2/\pi$, $C_+=1.493$, expandir las potencias mediante
$$V_j(b,C,\beta)=\int_0^1 v^{b-1}(C+\beta\log(1/v))^j\frac{dv}{j!}
=\sum_{l=0}^j\frac{C^{j-l}\beta^l}{(j-l)!\, b^{l+1}}
\le\frac1b(\beta/b)^j e^{Cb/\beta}.$$
Aplicar el teorema del valor medio al incremento $\delta v^2$, con derivada acotada en $C_++\delta+\beta\log(1/v)$. Para $v>1$ usar $2/v$. Las tres cotas geométricas dan
$$ A\le \frac{e^{C_+\pi/2}}\pi\frac{r^7}{1-r^2}
 +\frac{\delta e^{(C_++\delta)\pi}}{2\pi}\frac{(r/2)^6}{1-(r/2)^2}
 +\frac2\pi\frac{2^7}{5\cdot7!}\frac1{1-4/72}.$$

### Integral firmada

La versión sin valor absoluto de F es $2\arctan(1/v)$ por integración o derivación en la frecuencia. La serie que resulta de (5) alterna empezando por signo positivo en 7 y decrece en magnitud, pues el cociente está acotado por $\pi^2/((k+1)(k+2))$. Así
$$ S_*\le\frac2{\pi\,7!}\int_0^\infty v(2\arctan(1/v))^7dv
\le\frac{28}{\pi\,7!}\left(\frac{\pi^5}5-\frac{\pi^7}{42}+\frac{\pi^9}{1296}\right).$$
Integrar por partes y sustituir $y=2\arctan(1/v)$ para obtener $(7/2)\int_0^\pi y^6\cot^2(y/2)\,dy$ antes del prefactor. Usar $0\le\cot t\le1/t-t/3$ para $0<t\le\pi/2$. Se prueba derivando $(1-t^2/3)\sin t-t\cos t$, cuya derivada es $t(\sin t-t\cos t)/3\ge0$.

### Descuento por factor dominante

En las coordenadas y, las regiones $y_i\ge\sum_{l\ne i}y_l$ no se solapan salvo conjuntos nulos. Para $a\ge0$,
$$\int_a^\infty e^{-vy}\frac{2|\sin y|}y dy\ge
\frac{2e}\pi e^{-2v(a+\pi)}.$$
En efecto $1/y\ge e v e^{-vy}$ y cada intervalo de longitud $\pi$ aporta 4 al integrar $2|\sin y|$. Sumar la progresión y usar $1-e^{-2\pi v}\le2\pi v$. Al fijar las otras $j=k-1$ variables y tomar $a$ igual a su suma, aparece $F(3v)^j$. Las k elecciones cancelan el factor k del factorial. Cambiar variable a $3v$, restringir a $[0,1]$ y conservar sólo $j=6,8,\ldots,20$. Minorando primero F por $C_-+\beta\log(1/v)$ con $C_-=1.489$ y después la exponencial por su tangente se obtiene
$$D\ge\frac{4e}{9\pi^2}\sum_{j=6,8,\ldots,20}
\left(V_j(2,C_-,\beta)-\frac{2\pi}3 V_j(3,C_-,\beta)\right).$$
El orden de esas dos minoraciones importa porque la tangente toma valores negativos.

**Certificado.** certificado_23.py usa sólo fracciones, series con resto explícito y la identidad de Machin. Las cotas dirigidas dan $A<.24344364$, $S_*<.02174177$, $D>.05133682$ y directamente $2(A+S_*-D)<.42769714$. Esto demuestra (1) con redondeo conservador.

## 5. Dónde queda la dificultad

En la medida de perfiles se tiene $\int w_2\,d\mu_2=2$ y $\int w_3\,d\mu_3=4\log 2-\pi^2/6$. La segunda identidad sale de (5) para $k=3$ integrando por partes como en el cálculo de $S_*$ y usando $\int_0^{\pi/2}\log\sin t\,dt=-(\pi/2)\log2$ (doblar el ángulo y usar simetría). El valor de referencia de $C_2+C_3$ es por tanto aproximadamente $3.12765M$ si hay independencia a esta escala. Es una referencia de modelo.

El contramodelo de Dualidad.md con parámetro $-1$ y primer lado primo multiplica la capa 2 por dos y anula la 3. Da $C_2+C_3=4M$ y $G=0$. Respeta incluso el mayorante 4 de Transferencia.md, pues su densidad relativa en cada capa es 0 o 2. En el otro extremo, el modelo con parámetro 0 da el valor de referencia anterior. Ni la caja superior por sí sola ni la colección de momentos de tipo I de Dualidad.md obligan a (2). El dato que falta es una cota superior conjunta en las ecuaciones $q+ab=N$ y $q+abc=N$ con factores primos y los pesos del apartado 1. Es una pregunta sobre cada N, no una estimación en promedio.
