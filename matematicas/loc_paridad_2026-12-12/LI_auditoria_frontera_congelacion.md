# Frontera de Buchstab: orden canónico y coste puntual del corte congelado

Auditoría de [4b85cee](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/4b85cee518bae323faeff3e9594e928f8bcb942a). No se obtiene la cota uniforme de Liouville. Se corrige la fórmula de la holgura y se separa una parte controlable para los pesos por cajas que usa el proyecto.

## 1. La identidad alineada necesita la restricción de orden en C

La Prop. K se verifica directamente porque cada fibra depende de divisores formados con primos menores que su corte: el nuevo mayor primo ℓ no puede modificar ninguna fibra existente. El salto se añade solo en el par canónico ℓ>P⁺(m); es válido para Rosser y para los pesos por cajas del proyecto, conservando los cortes de cada fibra. En §3 la definición impresa de C debe agregar ℓ>P⁺(m) en su suma interior, igual que en Π_m. Esto no cambia el cálculo cuando se recorre cada n por su mayor primo. La afirmación sobre vectores arbitrarios debe formularse como identidad con los bloques de error explícitos, o con un O uniforme para 0≤x_n≤1.

**Testigo exacto del índice faltante (Rosser de §1).** N=1011410452338, p=1000000000039, n=11410452299=19·20011·30011. Los cuatro números p y los tres factores son primos. El mayor primo 30011 está por encima de y, así que el salto de holgura canónico de n es cero. Sin el orden, la fórmula de C también toma ℓ=20011 y m=19·30011. En esa fibra de Chen, z<20011<y, el único divisor primo de m menor que z es 19, y 19³>D_q/20011>1. El mayorante superior de Rosser vale 1, no 0, en m; por tanto τ_20011(m)=1/2 y λ(m)=+1. La versión sin orden suma +1/2 para la coordenada x_n. No hay otro salto no canónico que lo cancele: la fibra b=19, si se incluye, evalúa en un cofactor sin primos menores que 19 y tiene holgura cero.

Verificación reproducible (Python, comparaciones enteras y división de prueba):

```python
from math import isqrt

r, b, s, p = 19, 20011, 30011, 1000000000039
n = r*b*s
N = n+p
assert all(j > 1 and all(j%d for d in range(2, isqrt(j)+1)) for j in (r,b,s,p))
assert r**80 < N**9 < b**80
assert b**600 < N**221 < s**600
assert b**256 < N**153 < (b*r**3)**256
```

### Soporte ampliado para el Rosser de esta nota

Para 1<m<N^(11/40)=N^0.275, el Rosser puro con D=N^0.5 y D_q=N^(153/256) satisface exactamente β_N(m)=r_z(m)W₀(m). En una fibra b|m, cada corte cúbico de un divisor de m/b cuesta a lo sumo (m/b)b²=mb, menor que D/b pues mb²<mz²<N^0.5. En una fibra de Chen q|m el mismo argumento da (m/q)z²<D_q/q. Todos los divisores pertinentes están incluidos, y queda Möbius completo en ambas cribas; Buchstab da la igualdad. En particular no hay coeficiente alineado **no z-áspero** en ese rango para Rosser puro. Este paso no identifica los pesos de juguete con los pesos de [0fe600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a), que congelan el corte y usan auxiliar. No se traslada el soporte exacto a esos pesos.

## 2. El corte congelado sí se puede separar en los pesos reales

Sea b∈[c,z) una fibra exterior de Buchstab. En 0fe600d se congela el corte interior en P=P(b)≤b≤P^(1+ρ), donde ρ=10^−10. Para k=n/b, la holgura real se separa puntualmente:
```
U_b(k) − r_b(k) = [U_b(k) − r_P(k)] + [r_P(k) − r_b(k)],
```
con ambos corchetes no negativos. El primero contiene el truncamiento y el auxiliar. El segundo es un indicador exacto: el menor primo r de k cae en [P,b). En la holgura exterior λ(n) o λ(k) no afecta una cota absoluta. El aporte total de este segundo corchete es
```
E_f = Σ_{c≤b<z primo} Σ_{P(b)≤r<b primo}
        #{p<N primo : br | N−p, ((N−p)/(br), P(r))=1}.
```
Aquí P(r) denota el producto de los primos menores que r, no un extremo de caja. Es una identidad, no independencia entre b y r. Al imponer adicionalmente que b sea el mayor primo, como en la parte C, el aporte absoluto solo decrece.

**Lema [T].** Para estos cortes, E_f ≤ (0.33ρ+o(1)) XV, uniformemente en N par. En particular, el coeficiente asintótico es menor que 3.3·10^−11. No es todavía una cota con umbral efectivo.

**Prueba.** Desechar p|N cuesta N^{o(1)} aun con multiplicidades de divisores. En el resto, (br,N)=1. Para cada par b,r, cribar el cofactor con los pesos superiores de la criba lineal en d≤N^1/4, d|P(r). El módulo de la progresión prima es brd≤z²N^1/4=N^0.475. Cada módulo se repite a lo sumo τ(brd)^2 veces (determinar b,r determina d). Los coeficientes de criba se pueden tomar acotados por 1. Bombieri–Vinogradov con Cauchy–Schwarz y momentos de τ absorbe la multiplicidad con error O_A(N/log^A N). Por ejemplo, para el error E_q de las progresiones se usa Σ_q |E_q|≪_A N/log^A N junto con |E_q|≪Nτ(q)/q; el otro factor de Cauchy–Schwarz es entonces ≪N log^{O(1)}N. No se usa ninguna correlación de Liouville.

El término principal para b,r es a lo sumo X g_N(b)g_N(r)V_N(r)(F(20/9)+o(1)), pues r<z y s=(log N)/4log r≥20/9. Uniformemente aquí, V_N(r)/V_N(z)≤α/a_c+o(1), por Mertens, incluso retirando factores de primos que dividen N. Además
```
Σ_{P(b)≤r<b} g_N(r) ≤ log(1+ρ)+o(1),
Σ_{c≤b<z} g_N(b) ≤ log(α/a_c)+o(1).
```
Los errores o(1) son uniformes para las cajas de razón logarítmica fija. La constante que multiplica log(1+ρ) es F(20/9)(α/a_c)log(α/a_c)≈0.320949<0.33, con F(20/9)=0.9e^γ. Finalmente log(1+ρ)≤ρ. □

**Alcance.** La parte de la holgura debida solamente a congelar P≤b puede quitarse con este coste, conservando las fibras originales. No se cuenta como un nuevo ahorro respecto a un presupuesto que ya incluía esa pérdida. El truncamiento interior firmado, la capa positiva de tres factores en ℬ y la comparación con −G(N) quedan abiertos.

## 3. Interpretación de las cifras

+0.002507 y el umbral Ω=5 describen la medida modelo g y el método específico de cortar capas y mayorar las restantes por tipo I. No son una cota inferior para la sucesión real, ni un número mínimo de capas que cualquier prueba deba conocer. Los testigos ν± sirven cuando se usa sólo la clase evaluable de tests de divisibilidad sobre su soporte. Si se incorpora información sobre capas reales como restricción adicional del mismo problema extremal, hay que verificar que el testigo aún la respeta.