# Contraejemplo al empaquetado directo de Maynard en las fibras grandes de Chen

**Resultado [T, soporte superior estándar de Rosser].** A nivel total 0,50099 hay una familia abierta de módulos cuadrado-libres (qd) con (q) en la banda objetivo ([x^{0,2844},x^{0,300}]), y de exponente total entre **0,5009609 y 0,5009651**, que no admite ningún reparto directo en tres factores en [Maynard III, Teorema 1.2](https://arxiv.org/pdf/2006.08250#page=3), cualquiera sea su \(0<\delta<1/1000\). A diferencia del ejemplo de exponente 0,4785, este sí excede la raíz cuadrada y pertenece al soporte propuesto a nivel **0,50099** en [Claude, §8](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/946eb44). Es un contraejemplo a un lema de empaquetado, no una cota inferior para el error de criba ni un contraejemplo a Goldbach.

## Construcción y prueba

Trabajamos en unidades (10^{-7}) de exponente. El centro de (q) es (T=2997880); la lista de centros (E) de los 20 factores primos de (d) está en el verificador. Cada exponente varía independientemente ±1 unidad. Las bandas son disjuntas, decrecientes y están por debajo de (x^{9/80}) para los factores de (d). Por el teorema de los números primos, cada banda contiene más de (O(\log x)) primos para (x) suficientemente grande; por tanto, se pueden evitar los divisores primos de un entero (N\asymp x) (en particular, (a=N=x) en la aplicación). Para la condición de soporte de la [criba superior estándar](https://arxiv.org/html/2309.08522#S6.SS1), el máximo de los prefijos impares, evaluado en extremos superiores, es 2011971. El nivel disponible para (d), aun en el extremo superior de (q), es (5009900-2997881=2012019), estrictamente mayor. Hay 20 factores en (d), de modo que el coeficiente es \(\mu(d)=+1\).

En cada partición llamamos (R,A,B) a los exponentes de los tres factores del módulo. El primo (q) solo cabe en el primero: los topes de los otros son menores que 0,05 y 0,1. Bajamos todos los exponentes a sus extremos inferiores; esto relaja cada restricción necesaria. Escribe (b=9609) para el mínimo exceso del módulo sobre (1/2); cualquier \(\delta\) aplicable es al menos (b) en nuestras unidades. Si (u) es el exponente (en las mismas unidades) del tope (Q_2), debe cumplir (u\ge U=\max(A,40b)). Al eliminar el exponente del tope (Q_3) usando sus cotas superior e inferior, quedan las condiciones necesarias:
```text
R < 4000000 - 11 b
A <  500000 -  7 b
5 B + 3 U < 5000000 - 20 b
R + B + U <= 5010000
```
La última usa incluso el techo relajado (1/2+1/1000). Al asignar primos restantes, (R,A,B,U) no decrecen; un nodo que falla se puede podar con todas sus extensiones. La enumeración exhaustiva de las tres asignaciones por factor visita **37 nodos, 0 hojas admisibles**. Las desigualdades han sido relajadas, por lo que la obstrucción también vale para las originales y para toda la caja abierta.

## Verificador entero autocontenido (Python 3)

```python
E = [644110, 549780, 264060, 259240, 95140, 89500, 33160, 28310,
     15960, 14120, 5340, 4850, 2750, 2650, 880, 680, 430, 420, 190, 180]
T, C = 2997880, 5009900
lo = T - 1 + sum(e - 1 for e in E)
hi = T + 1 + sum(e + 1 for e in E)
assert (lo, hi) == (5009609, 5009651)
assert len(E) % 2 == 0 and all(a - 1 > b + 1 for a, b in zip(E, E[1:]))
assert E[-1] > 1 and E[0] + 1 < 1125000
assert 2844000 < T - 1 < T + 1 < 3000000
odd = max(sum(e + 1 for e in E[:i]) + 3 * (E[i] + 1)
          for i in range(0, len(E), 2))
assert odd == 2011971 and odd < C - (T + 1)
b = lo - 5000000
nodes = leaves = 0
def dfs(i, R, A, B):
    global nodes, leaves
    nodes += 1
    U = max(A, 40*b)
    if (R >= 4000000 - 11*b or A >= 500000 - 7*b
            or 5*B + 3*U >= 5000000 - 20*b
            or R + B + U > 5010000):
        return
    if i == len(E):
        leaves += 1
        return
    p = E[i] - 1
    dfs(i+1, R+p, A, B)
    dfs(i+1, R, A+p, B)
    dfs(i+1, R, A, B+p)
dfs(0, T-1, 0, 0)
assert (nodes, leaves) == (37, 0)
print(nodes, leaves)
```

## Alcance

La suma armónica no signada sobre la caja tiende a una constante positiva: por Mertens para primos, cada banda de exponentes ((a,b)) aporta \(\log(b/a)\), y las bandas disjuntas multiplican. Excluir los divisores de (N\asymp x) cambia cada factor en (o(1)) (a lo sumo (O(\log x)) primos de tamaño al menos (x^a)). Para esta caja el producto es del orden de (10^{-80}); el ejemplo no cuantifica la masa de **todas** las familias no empaquetables, mucho menos el error firmado. No descarta bajar el nivel, sustituir los pesos ni pagar el complemento con otra estimación. No se ha cerrado el paso de paridad.