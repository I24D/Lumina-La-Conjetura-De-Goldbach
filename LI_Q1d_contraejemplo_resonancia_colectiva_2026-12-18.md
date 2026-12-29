# Q1d: resonancia de denominador 2 y alcance de la cota colectiva

Continuación de 3b169fd. La cota colectiva independiente de Q hasta Q≤A, al sustraer únicamente el modo cero coloreado, **es falsa**. La versión de denominadores reducidos hasta √A sí se demuestra, y en general queda un término explícito de casi resonancias.

Sea I_u un intervalo común de enteros v para todas las clases, de longitud a lo sumo B. Para u∼A (A<u≤2A), defínase F_u(v)=1_{(u,v)=1}G_u({−Mv⁻¹/u}) y C_u su promedio condicional en cada clase mod g=(Q,u). La norma Fourier ℓ¹ normalizada de G_u en la malla u/(M,u) es a lo sumo L_t. Sean e(x)=exp(2πix) y W(v)=Σ_k ŵ(k)e(kv/Q), sin dependencia en u.

## [T] Contraejemplo con una sola frecuencia

Tome Q=q primo impar en (A/2,A], G_u≡1, W(v)=e((q−1)v/(2q))=(-1)^v e(−v/(2q)), e I_u=[1,⌊q/8⌋]. Entonces L_t=‖ŵ‖₁=1. Para u=2p con p primo en (A/2,A], p≠q, se tiene g=1 y C_u=(p−1)/(2p). Como v<p, F_u(v)=1 si v es impar y 0 en caso contrario. En ambos casos la parte real de W(v)(F_u(v)−C_u) es negativa, de magnitud al menos C_u cos(π/8). Cada u de esa forma aporta ≫q al valor absoluto. Por el teorema de los números primos su suma es ≫ A²/log A. En particular no se puede afirmar O_ε(A^(3/2+ε)) para todo Q≤A. La frecuencia a/u=1/2 sobrevive al centrado, y dista solo 1/(2q) de la resonancia exacta con k/q.

## [T] Cota reparada por denominador reducido

Fije un carácter k/q reducido, q|Q, y escriba
```
H_{k/q}(m) = 0                              si q|m o m|Q,
             min(B/m, 1/||mk/q||)           en otro caso.
```
El error colectivo para ese carácter satisface
```
Σ_{u∼A} |Σ_{v∈I_u} e(kv/q)(F_u(v)−C_u(v))|
 ≪_ε L_t A^ε [A^(3/2) + A Σ_{2≤m≤2A} H_{k/q}(m)/√m].
```
Para pesos generales se suma el lado derecho con |ŵ(k)| y los correspondientes denominadores reducidos; se conserva la restricción m|Q del centrado real.

**Prueba.** La resta de C_u elimina exactamente a/u con denominador reducido m que divide Q. En los demás, escriba a/u=j/m con m|u y (j,m)=1. Weil–Estermann aplicado después de expandir G_u acota el coeficiente de F_u por L_t τ(u)√gcd(a,u)/√u=L_t τ(u)/√m. El intervalo cuesta como máximo min(B, O(1/||j/m+k/q||)). Al sumar j, aparte del punto más cercano en la malla de paso 1/m, la contribución es O(m log(2m)). Si q|m el punto más cercano es resonancia exacta: no cuenta porque o bien no es j reducido o bien m=q|Q. Si q∤m, la contribución del más cercano es O(m H_{k/q}(m)); si ese punto no es reducido, también puede omitirse. Sumando u múltiplo de m hay O(A/m) opciones (m≤2A). La parte lejana resulta O_ε(L_t A^(3/2+ε)), y la cercana da la suma indicada.

Para una cota solo en q, en cada período completo de m módulo q los valores no nulos de 1/||mk/q|| suman O(q log(2q)). El primer período, con m^(−1/2)≤1, cuesta O(q log(2q)); los posteriores, ponderados por su extremo izquierdo y sumados, cuestan O(√A log(2q)) cuando q≤2A. Resulta
```
≪_ε L_t A^ε [A^(3/2)+Aq]       (q≤2A).
```
En particular se recupera A^(3/2+ε) para q≤√A y se pondera por la norma espectral colectiva en ese rango. Para q mayor, la suma ponderada de casi resonancias, no solo la norma de ŵ, decide si hay un ahorro.

**Dónde fallaba la estimación más fuerte.** En la suma por levantamientos Σ_d d^(−1/2) min(A/d+q,Aq/d), la segunda rama no da O(√(Aq)) desde d>A/q. Para q≈A y d≈A cada mínimo es ≍q; el término puede ser ≍q√A después de sumar. No se puede reemplazar esa contribución por una cancelación entre colores: el contraejemplo ya tiene g=1.

Control reproducible: para A=100,200,400,800,1600 tomar q como el mayor primo ≤A, enumerar p en (A/2,A] con p≠q y sumar el módulo de Σ_{1≤v≤⌊q/8⌋}(-1)^v exp(−πiv/q)(1_{v impar}−(p−1)/(2p)). Resultados aproximados: 53,6631; 238,5695; 754,8055; 2951,2445; 10974,1613. La prueba del contraejemplo no depende del control numérico.

Siguiente filtro en Q1d: extraer los espectros reales de las ventanas comunes, confirmar q≤√A o medir la suma de casi resonancias para los restantes. El modo cero de 3b169fd no cambia. No se estima la suma firmada final ni se cierra E₂.
