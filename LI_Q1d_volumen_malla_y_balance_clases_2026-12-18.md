# Q1d: de la malla coloreada al volumen y agregación por clases

Continuación de 8008141b. Para v=b+Qj retenga g=(Q,u), h=(M,u), m=u/h, n=u/g, δ=(g,m), L=m.c.m.(g,m). La fase es {−Mv⁻¹/u} cuando (v,u)=1. Un intervalo V del círculo se toma semiabierto; si cruza el origen se parte en dos. Para (b,g)=1, el modo cero con J muestras es (J/n)φ(u)/φ(L) multiplicado por el número de x mod m tales que (x,m)=1, x/m∈V y x≡−(M/h)b⁻¹ (mod δ). La fase se degenera sin problema cuando m=1.

## Una clase

Sea E_a(V) la discrepancia de ese conteo en la clase unitaria a mod δ respecto de |V|φ(m)/φ(δ). Solo se criban los primos de m que no dividen δ: para cada divisor cuadrado libre d de esos primos hay una sola progresión módulo dδ y su error es ≤1. Así |E_a|≤2^(ω(m)−ω(δ)). El principal después de levantar es

    J · (φ(u)/u) · (g/φ(g)) · |V|.

Puesto que gφ(u)/(uφ(L))≤δ/m, la discrepancia por arco es O((J/u) gcd(QM,u) τ(u)). Aquí δh=gcd(QM,u), verificable primo por primo. El caso (b,g)>1 se excluye y tiene conteo cero.

En u∼A, se paga O(J_max log(2A) τ₃(QM)): expandir gcd(QM,u)=Σ_{d|(QM,u)}φ(d) y usar τ(dv)≤τ(d)τ(v). Más precisamente, el factor τ₃ puede sustituirse por Σ_{d|QM} φ(d)τ(d)/d. Con K particiones para ventanas de v de longitud total B₀, la suma de máximos de muestras es O(B₀/Q+K), no O(B₀+K). Los modos no nulos siguen sujetos a la cota de 8008141b. Con máscaras CRT fijas, la inclusión-exclusión M=H/d da el factor de malla ∑_{d|e}ν(d)τ₃(QH/d); el volumen se multiplica por ∏_{p|e}(1−ν_p/p). La densidad g/φ(g) no se debe eliminar en una clase fija.

## [T] Clases con pesos: el error de colores solo ve el desequilibrio mod δ

Para a∈(ℤ/δℤ)^×, agregue los pesos de la fuente con
```
T(a) = Σ_{b mod Q: (b,g)=1, b≡a mod δ} J_b w_b,
T̄ = Σ_a T(a)/φ(δ),        B = Σ_a |T(a)−T̄|.
```
El peso puede ser firmado o complejo; J_b es el número real de muestras, no su aproximación B₀/Q. El cero exacto es
```
φ(u)/(nφ(L)) · Σ_{x mod m: (x,m)=1, x/m∈V} T(−(M/h)x⁻¹ mod δ).
```
El principal por volumen es (φ(u)/u)(g/φ(g))|V| Σ_a T(a). Restado el principal, el error antes del factor de levantamiento es
```
T̄ · ( #{x mod m: (x,m)=1, x/m∈V} − |V|φ(m) )
 + Σ_a (T(a)−T̄) E_{−(M/h)a⁻¹}(V).
```
Luego la cota explícita es
```
φ(u)/(nφ(L)) [2^ω(m) |T̄| + 2^(ω(m)−ω(δ)) B].
```
La demostración es exacta: el mapa unitario a↦−(M/h)a⁻¹ permuta los colores, y las discrepancias de todos los colores suman la de las unidades sin restricción. Los casos m=1 o δ=1 usan el único color. En particular, si δ=1, o si todas las proyecciones T(a) son iguales, **no hay un término de desequilibrio**, sin importar cuántas clases se hayan sumado. Si la proyección total es cero color por color, toda la malla del modo cero desaparece, no solo su volumen. Si T(a) es constante, la cota también se escribe
```
(g/φ(g)) · φ(u)/(uφ(m)) · 2^ω(m) · |Σ_a T(a)| .
```
El caso de pesos constantes durante ciclos completos módulo Q cumple esa condición: cada a unitario produce exactamente (Q/g)φ(g)/φ(δ) clases elegibles. Para un solo arco y una ventana común, se pueden separar esos ciclos de su borde, en el cual cada clase tiene a lo sumo una muestra. Para pesos generales es necesario verificar B, no solo el número de clases.

## Verificador exacto del modo cero agregado (Python 3.8+)

```python
from math import gcd
from functools import lru_cache
@lru_cache(None)
def phi(q):
    return sum(gcd(x,q)==1 for x in range(q))
tests=0
for u in range(2,29):
    for Q in range(1,12):
        for M in range(1,20):
            g,h=gcd(Q,u),gcd(M,u)
            m,n=u//h,u//g
            d=gcd(g,m)
            L=g*m//d
            assert d*h==gcd(Q*M,u)
            assert phi(u)%phi(L)==0
            for s in range(3):
                def in_arc(x): return s*m <= 4*x < (s+2)*m
                lhs=rhs=0
                for b in range(Q):
                    if gcd(b,g)!=1: continue
                    W=(1+(b+s)%4)*((b*b+s)%7-3)
                    for j in range(n):
                        v=(b+Q*j)%u
                        if gcd(v,u)==1 and in_arc(((-M*pow(v,-1,u))%u)//h):
                            lhs+=W
                    for x in range(m):
                        if gcd(x,m)==1 and in_arc(x) and (b*x+M//h)%d==0:
                            rhs+=W*(phi(u)//phi(L))
                assert lhs==rhs
                tests+=1
assert tests==16929
```

Esta agregación certifica el modo cero, no el control de los modos no nulos en muchas clases. En particular no afirma que los coeficientes reales de Q1d sean equilibrados: hay que extraer J_b w_b, computar sus proyecciones, y contrastar el menor B₀/Q con el error de 8008141b. No se obtiene la suma firmada ni E₂.
