# Fibras grandes: auditoría del empaquetado y del bloque ternario

## 1. Maynard III: residuo y prueba exacta de empaquetado

En [Maynard III, teorema 1.2](https://arxiv.org/pdf/2006.08250#page=3), el residuo puede variar en el tercer factor pero su reducción módulo los dos primeros queda fija al sumar sobre el tercero. Esto **sí** admite elegir el mismo entero (N) en todos los módulos coprimos con (N). No es un supremo independiente por módulo sobre residuos arbitrarios.

Sea (c=1/2+\delta), (0<\delta<1/1000). Denotemos por (\rho,A,B) los exponentes de tamaño efectivos de una partición del módulo en tres factores. En nuestra banda el primo grande va en el primero, pues los topes de los otros dos son menores que (0.13). Sea (u) el exponente del tope (Q_2) y sea (v) el de (Q_3); el de (Q_1) es (c-u-v). Para esta partición, la **prueba exacta [T] en la geometría de exponentes** es:
```text
l = 1/10 + 12δ
r = 1/10 - 4δ
c - ρ > l
existe u tal que
  u >= A,  u > 40δ,  u < 1/20 - 7δ,
  3u < 5(r-B),  u <= c-ρ-B.
```
En efecto, hay que elegir (v\ge B), (v\le c-\rho-u), (v>l-u) y (v<r-3u/5). Comparar cada extremo inferior con cada superior da el criterio anterior, conservando las desigualdades estrictas. Para aplicar el resultado a cajas reales hay que congelar los topes con reservas y sumar las cajas; esto no demuestra que todo el soporte de Rosser sea empaquetable.

El perfil (t=0.3025), (d=(0.066,0.066,0.022,0.022)), tiene exponente total **0.4785** para (qd). Puede ser un testigo de no empaquetado, pero no un testigo de pérdida por encima de (1/2): su módulo queda en el rango BV con margen de potencia. La búsqueda relevante debe exigir (t+\log_x d>1/2), conservar las condiciones de soporte y examinar también factores pequeños omitidos por la rejilla. No se certifica una ganancia de criba con los datos actuales.

## 2. Luz sobre d3 y la frontera d4

[Sharma, teorema 1.1](https://doi.org/10.1112/plms.12589) sí cubre (d_3) ordinaria para módulos **cuadrado-libres**, no solo primos, con nivel (8/15-\varepsilon) y error (O(x^{1-\varepsilon}/Q)) para el módulo (Q). En particular admite módulos (Q=qd) coprimos con el residuo, con (d) cuadrado-libre y (q\nmid d). Esto, por sí solo, no evalúa una pieza arbitraria de Heath–Brown con coeficientes, cortes o rugosidad.

Para cajas de **tres factores suaves**, [Maynard III, proposición 5.4](https://arxiv.org/pdf/2006.08250#page=10) es un insumo directo: sumatorio absoluto sobre un producto de dos factores del módulo, con supremo sobre el residuo. Se aplica con el factor auxiliar (M\asymp1) al perfil suave ((1/4,1/4,1/2)), tomando (Q,R) de tamaños (q,d) en la banda indicada cuando (QR=x^{1/2+\delta}) y las longitudes tienen reservas. No hay que deducir el control de una caja a partir de una asintótica de (d_3) sin pesos. La prop. 5.4 no cubre directamente el perfil de **cuatro** factores de tamaño (x^{1/4}): sus restricciones sobre (M) dan
[
 R > M x^{4\delta}(\log x)^C,\quad Q>M^2x^{4\delta}(\log x)^{2C}
 \quad\Rightarrow\quad
 M<x^{1/6-7\delta/3}(\log x)^{-C}.
]
Tomar un cuarto factor de tamaño (x^{1/4}) como auxiliar, por tanto, no sirve. No se afirma que este obstáculo de aplicación sea una barrera de la conjetura.

## 3. Chequeo parcial de Lichtman

En [Lichtman, prop. 5.2](https://arxiv.org/html/2309.08522#S5), escribe (n=\log_x N_1) para la longitud del factor de convolución con Siegel–Walfisz, y (u_i=\log_x Q_i), (u_1+u_2+u_3=c). De (u_1<n) y (2n+u_2+2u_3<1) se obtiene (n<1-c-u_3), sin contar las reservas positivas. Por eso, si el primo grande de exponente (t) va en (Q_3), hace falta (n<1-c-t); si va en (Q_1), hace falta (t<n<1-c). Si va en (Q_2), la tercera desigualdad y (|a|\asymp x) exigen (\theta+2c+3t<2), pues (\theta+n+c+4u_2+u_3\le 2) con reserva y (n+u_3>c-u_2). A (c=0.51), (t\ge0.26), (\theta=7/32), esto descarta (Q_2). Son **condiciones necesarias**; no prueban suficiencia para los pesos reales ni una clasificación exhaustiva de perfiles.
