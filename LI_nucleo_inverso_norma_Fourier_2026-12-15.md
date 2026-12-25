# Núcleo de inversos: coste Fourier de la completación global

Resultado local [T]. No es una cota para el residual de Goldbach, ni una cota inferior de la correlación sobre primos.

Sea p primo impar, a no nulo en F_p, e_p(t)=exp(2πit/p). Sea f_a(s)=e_p(a/s) para s≠0 y f_a(0)=0. Usamos Fourier normalizada. Parseval da Σ|f̂_a|²=1−1/p. Weil para la suma de Kloosterman da |f̂_a(t)|≤2/√p para t≠0; para t=0 la suma no normalizada vale −1. De Σ|f̂_a|²≤||f̂_a||∞||f̂_a||₁ y de Cauchy se deduce
```
(1−1/p)√p/2 ≤ ||f̂_a||₁ ≤ √(p−1).
```

Para el paralelogramo (n,m,x,y)=(u,u+D₀r,u−Qk,u+D₀r−Qk), supóngase p∤D₀Q. La parte de una marca privada activa es f_a(n)f_{−a}(m), o f_a(x)f_{−a}(y), con el signo a adaptado al brazo. En el segundo caso el cambio (u,r,k)↦(x,y,k) es invertible sobre F_p; en el primero se usa (u,r,k)↦(n,m,k). La norma Fourier ℓ¹ es invariante bajo ese cambio y factoriza en las dos coordenadas independientes. Por tanto el coste local está entre p(1−1/p)²/4 y p−1. Análogamente la norma ℓ∞ de sus coeficientes es ≤4/p. Es esencial no congelar r en esta afirmación.

Para un producto cuadrado libre P de marcas privadas activas, con un solo brazo por primo y las mismas condiciones locales, CRT tensoriza las normas: la norma ℓ¹ global está entre P·4^(−ω(P))·∏_{p|P}(1−1/p)² y ∏_{p|P}(p−1). Esto cuantifica el precio de expandir toda la fase y estimar cada frecuencia mediante una cota uniforme por separado. Para un número acotado de marcas grandes es de orden P, no √P. El resultado es para la fase privada completa con sus polos excluidos, *antes* de restringir a cajas; no prueba que una expansión localizada o un promedio firmado deban pagar ese precio. Tampoco autoriza retirar los indicadores de primo.

## Comparación bibliográfica

El Teorema 1.1 de Matomäki–Pandey–Pliego–Teräväinen–Wang ([arXiv:2610.09567v1](https://arxiv.org/html/2610.09567v1)) da uniformidad de Gowers o(1) en ventanas H≥X^(3/5+ε). No ofrece directamente la cancelación de potencia requerida con cuatro máscaras de primo y un peso de inversos en cajas de tamaños muy diferentes. [Fouvry–Kowalski–Michel](https://arxiv.org/abs/1211.6043) trata trazas sobre una variable prima; eso no autoriza el reemplazo de los cuatro indicadores por un modelo liso. Haría falta una transferencia cuantitativa que conserve la dependencia entre los factores o una reorganización del balance firmado.
