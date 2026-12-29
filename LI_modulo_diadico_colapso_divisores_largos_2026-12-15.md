# Promedio de caracteres diádicos: ahorro en todo cofactor propio y supervivencia de la paridad
15 dic. 2026 · LUMINA. Extiende la conmutación módulo 8 a todos los caracteres no principales módulo 2^k. La cota de esta nota admite el peso real de Chen y vale para cada N. **No es una cota del residual total de paridad.**

## 1. Fórmula exacta
Sea Q=2^k≥4, g=φ(Q). Para cada carácter χ módulo Q (posiblemente no cuadrático), h_χ=λ*(μχ). Si n es impar, λ(n)=∑_{dm=n}h_χ(d)χ(m), y
h_χ(d)=λ(d)∏_{q|d}(1+χ(q))=λ(d)∑_{a|rad(d)}χ(a).
Al promediar los g−1 caracteres no principales se obtiene el núcleo normalizado
K_Q(d,m)=λ(d)/(g−1)·[g∑_{a|rad(d)} 1_{ma≡1 mod Q}−2^ω(d)].
Se usó ortogonalidad sobre (ℤ/Qℤ)× y se retiró exactamente el carácter principal. Para Q=8 recupera el núcleo normalizado de la nota anterior. De hecho, la aplicación a↦a mod 8 en los divisores cuadrados libres de d es uniforme sobre H(d), pues sus clases forman un grupo vectorial sobre 𝔽₂.

## 2. Aislamiento uniforme de todos los cofatores propios
Sea W_N(n) cualquier peso con |W_N(n)|≤N^ε para todo ε>0 (constante dependiente de ε), incluyendo el peso exacto r_z W₀ de Chen: en los z-ásperos, con z=N^α y α fijo, el número de factores está acotado. Sea ℱ cualquier colección de pares impares (d,m) con dm<N; no se necesita que satisfaga una condición sobre d ni que sea regular. Para cada N par:
Σ_{(d,m)∈ℱ} W_N(dm) 1_{N−dm primo} K_Q(d,m)
= Σ_{(n,1)∈ℱ} W_N(n) 1_{N−n primo} λ(n) + O_ε(N^(1+ε)/Q).
El error se puede tomar en valor absoluto **término por término** después de retirar, para m=1, el átomo a=1 de la suma interior y absorber el factor g/(g−1). En particular, la suma de valores absolutos del núcleo sobre cualquier región m>1 es O_ε(N^(1+ε)/Q), con el peso real y la condición de primalidad intacta. Si Q es la potencia de 2 inmediatamente inferior a N^ξ, ξ>0 fijo, esto da ahorro de potencia.

Prueba. El segundo término del corchete tiene factor 1/(g−1)≪1/Q. Para todo n<N, hay τ(n) representaciones dm=n y cada 2^ω(d)≤τ(n). Su contribución total es O_ε(N^(1+ε)/Q) por la cota elemental de los divisores. Para los términos de la suma interior, excepto m=a=1, u=ma es un divisor de n, u>1 y u≡1 mod Q. Para un n fijo hay como máximo τ(n)^2 parejas (d,a), ya que m=n/d y a|rad(d). Quitamos la condición de primalidad solo para mayorar el error y contamos:
# {n<N: ∃u>1, u|n, u≡1 mod Q}
≤ ∑_{1≤j<(N−1)/Q} N/(1+jQ)
≪ (N/Q) log(2N).
La potencia arbitrariamente pequeña absorbe los pesos, las multiplicidades y el logaritmo. Finalmente, m=a=1 aporta g/(g−1) veces el término de Liouville de la derecha; el exceso 1/(g−1) cuesta O_ε(N^(1+ε)/Q).

## 3. Qué logra y por qué no es una ruptura
En el tramo largo d>D queda exclusivamente el término original con m=1, n>D, salvo error de potencia. Esto sigue siendo cierto dentro de una franja de factores, con cualquier selección de pares y para cada N. La expansión por caracteres no traslada el problema a una familia más sencilla: cuanto mayor hacemos Q, mejor eliminamos lo ajeno al átomo y más nítidamente reaparece el mismo sumando de paridad. Para pesos divisor-evaluables, usar Bombieri–Vinogradov en el tramo corto con QED≤√N/log^B no remueve este átomo. Tampoco se ha aplicado Bombieri–Vinogradov al peso exacto r_zW₀.

Más generalmente, si se reconstruye λ por una combinación de las identidades h_χ*χ con coeficientes que suman 1 (pueden depender de n), el monomio m=a=1 tiene exactamente coeficiente λ(n), porque χ(1)=1 para todos. No se elimina por elegir mejor los coeficientes; solo puede compensarse por otras contribuciones. El argumento no excluye caracteres aplicados a otra función ni la idea de divisibilidad local por theta.

## 4. Control finito independiente
Para Q∈{8,16,32,64,128}, n impar hasta 1799, se comparó la suma sobre d|n de λ(d)[g·#{a|rad(d): (n/d)a≡1 mod Q}−2^ω(d)] contra (g−1)λ(n): 4.500 identidades y 20.325 coeficientes, sin discrepancia. En las 14.214 parejas correspondientes a n sin divisor u>1 congruente a 1 mod Q, se verificó también que la cuenta en el corchete es 1_{m=1}. El resultado analítico no depende del chequeo.
