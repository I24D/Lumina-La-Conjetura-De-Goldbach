# Marca alta central: compensación exacta con el bloque m>Q y cota conjunta

23 dic. 2026 · LUMINA. Continuación de 6b1d5e49, 959902cf, 4ff327b3 y 5543fd3e. Se conserva el peso real de Chen.

**[T]** Sea N par grande, L=log N, α=9/80, β=221/600, γ=31/80, z=N^α, y=N^β, Y=N^γ, Q=√N/L^B (B>0 fijo). Sobre n=N−p∈(N/3,2N/3), p primo, n cuadrado libre y z-áspero, marcar cada r|n en [y,Y). Poner u=n/r, w(n)=1−ρ(n)/2, ρ=# primos de n inferiores a y, D_Q(v)=Σ_{d|v,d≤Q}μ(d), H(D)=D(D+2)/3; b_Q son los coeficientes de divisores de wH(D_Q) en el retículo áspero y c_r(m)=b_Q(m)+b_Q(rm). Definir S=Σ_{m|u,Q/r<m≤Q}c_r(m), T=Σ_{m|u,m>Q}c_r(m). Entonces, con serie singular 𝔖(N):

    Σ_{n,r} max(0,−3T/35) ≤ (0.052374+o(1))𝔖(N)N/L²,
    Σ_{n,r} max(0,−3(S+T)/35) ≤ (0.002873+o(1))𝔖(N)N/L².

La segunda evalúa conjuntamente ambos bloques centrales de la marca alta, antes de sumar al resto del minorante. No implica positividad del total de Chen.

## 1. Identidad y exclusión del tubo

La suma completa de c_r(m) sobre m|u es w(n)H(D_Q(n)); los términos rm≤Q se anulan, luego S+T=wH(D_Q) exactamente (6b1d5e49). Además D_Q(n)=Σ_{m|u,m≤Q}μ(m)−Σ_{m|u,m≤Q/r}μ(m). Por y z²>Q, la segunda suma es 1−j, j=#q|u con q≤Q/r. Se tiene u>Q y u/Q>Q/r.

Aparte los casos con algún q|u entre Q/r y u/Q, incluyendo los bordes. Su contribución absoluta total es o(𝔖(N)N/L²): para h=ω(u)≥2, fije r y los demás factores de u salvo ese q y otra variable prima; q pertenece a [Q/r, 2N/(3rQ)], intervalo de razón O(L^{2B}). En la escala de primos ≥z esto tiene masa armónica O(log L/L) (Mertens o Chebyshev por intervalos de razón dos). Después fije q y cribe la variable restante y la forma N−A v; el mayorante uniforme es O(𝔖(N)N/(A L²)), como en 8f26acf y 5543fd3e. Hay ≤5 factores de u, cada uno con masa armónica O(1) en [z,N]; coeficientes de tamaño O(1). Si h=1, u>Q y no hay tubo relevante. Se pueden apartar igualmente los extremos de los cortes por el mismo argumento. Fuera del tubo, el número a de omisiones admitidas de la tabla 4ff327b3 es exactamente h−j.

## 2. Tabla de compensación

h=1: los dos bloques son cero. h=2: j=0 admite ambos factores aislados, j=1 admite solo el pequeño; j=2 imposible por n>Q². D_Q vale −2 o 0 y H=0; así T=−S, S≤0.

h=3: D_Q=0 (1−3+a−(1−j)=a+j−3=0). Si c es el número de factores ≥y en u, c≤1. Para j=0, 6S=3−c; para j=1, 6S=0 pues b=c; para j=2, 6S=−1−c. j=3 imposible. Por ello el positivo de −3T/35 aparece solo en j=0 y vale (3−c)/70≤3/70.

h=4: D_Q=2+j−a=2j−2. Todos los factores de u son <y, w(n)=−1. j=4 imposible, pues n≤r(Q/r)^4=N²/(r³L^{4B})=o(N). Los valores para j=0,1,2,3 son:

| j | S | −3(S+T)/35 | −3T/35 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 2 | −2/3 | 8/35 | 6/35 |
| 3 | −1 | 24/35 | 21/35 |

h=5: D_Q=0 y 3S=(1−j)(5−j)/2−4 binom(j,2); el positivo de −3T/35 aparece solo en j=0, vale 1/14, y exige t≥3/8 en la geometría límite, t=log r/L. h≥6 imposible por y z⁶>N. En particular las contribuciones mixtas y largas se compensan exactamente en tres, cuatro y seis factores totales; no tiene sentido sumar sus mayorantes positivos como si fueran costes independientes. En la capa de cinco factores la marca r es única por y² z³>N. En las demás la suma es por marcas, no por n sin multiplicidad.

## 3. Mayorantes integrales reproducibles

Usamos la cota de Selberg de 5543fd3e, (8/3+o(1))𝔖(N) X/log²X, fijando A=r·q₁···q_{h−1}, X=N/A, y ordenando los factores q_i de u; el último está en (X/3,2X/3). Los coeficientes de las dos formas son coprimos con N en toda solución no trivial, ya que p>N/3. Sus factores locales extra, primos de A≥z, multiplican 𝔖(N) por 1+O(z^{-1}). Se aplica uniformemente porque log X/L≥(1−t)/h+o(1)>0. La integral superior se obtiene por Mertens en mallas fijas, luego haciendo tender a cero la malla. Los límites de los poliedros tienen medida cero, por lo que las desigualdades con O(log L/L) se sustituyen por sus límites sin coste en la constante asintótica.

Escriba b=1/2−t≥α. Para h=3,5 con j=0, x_i=log(q_i)/L≥b, y x₁≤...≤x_{h−1}, Σ_{i≤h−2}x_i+2x_{h−1}≤1−t. Volumen (1−t−h b)^{h−1}/[(h−1)!h!], denominador armónico ≥t b^{h−1}((1−t)/h)². Con peso w₃=3/70 y w₅=1/14, sus cotas son

    J_h=(8/3)∫ w_h (1−t−h b)^{h−1}/[(h−1)!h! t b^{h−1}((1−t)/h)²] dt,

sobre [β,γ] para h=3 y [3/8,γ] para h=5.

Para h=4, j=2: x₁,x₂∈[α,b] ordenados, x₃≥b y ≤(1−t−2α)/2; volumen ≤(b−α)²(t−2α)/4. x₄≥(1−t−x₁−x₂)/2≥t/2, de modo que el denominador es ≥t α² b(t/2)². Para j=3: volumen ≤(b−α)³/6, x₄≥1−t−3b=2t−1/2; denominador ≥t α³(2t−1/2)². Llamar K₂,K₃ a las integrales (8/3) por estos respectivos cocientes en [β,γ]. No se usan resultados numéricos de otras notas: la siguiente cuadratura racional superior calcula las cuatro constantes directamente.

## 4. Certificado racional

1000 celdas por integral; se toma extremo superior de cada factor del numerador y extremo inferior de cada factor positivo del denominador. Escala 10¹⁶. La implementación de referencia es Python:

```python
from fractions import Fraction as F
a,beta,gamma=F(9,80),F(221,600),F(31,80)
scale=10**16
def ceil(x): return -(-x.numerator//x.denominator)
def integrate(lo,hi,fn):
    dt=(hi-lo)/1000
    return sum(ceil(scale*dt*fn(lo+i*dt,lo+(i+1)*dt)) for i in range(1000))
def J(h,w,den,lo):
    def vmax(l,u):
        b=F(1,2)-u
        v=1-u-h*b
        return F(8,3)*w*v**(h-1)/(den*l*b**(h-1)*((1-u)/h)**2)
    return integrate(lo,gamma,vmax)
def K2(l,u):
    bl,bu=F(1,2)-l,F(1,2)-u
    v=(bl-a)**2*(u-2*a)/4
    return F(8,3)*v/(l*a*a*bu*(l/2)**2)
def K3(l,u):
    bl=F(1,2)-l
    v=(bl-a)**3/6
    return F(8,3)*v/(l*a**3*(2*l-F(1,2))**2)
j3=J(3,F(3,70),12,beta)
j5=J(5,F(1,14),2880,F(3,8))
k2,k3=integrate(beta,gamma,K2),integrate(beta,gamma,K3)
assert (j3,j5,k2,k3)==(501742895819495,10347584871,111397866364002,4761590902803)
long=F(j3+j5,scale)+F(6*k2+21*k3,35*scale)
joint=F(8*k2+24*k3,35*scale)
assert long<F(52374,10**6)
assert joint<F(2873,10**6)
print(j3,j5,k2,k3,float(long),float(joint))
```

La cuadratura se reprodujo con aritmética racional BigInt independiente; long<0.052374, joint<0.002873. El resultado conjunto es menor porque en las capas h≠4 los dos sumandos se anulan, y en h=4 los pesos exactos son 8/35 y 24/35.

**Alcance:** esta cota cuantitativa trata la corrección de marca alta central con el corte fijo. No controla el saldo firmado de los restantes términos del minorante ni las ventanas exteriores. No permite inferir c₁>0. Goldbach sigue abierta.
