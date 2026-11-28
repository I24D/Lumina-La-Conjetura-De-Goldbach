# Aporte independiente de LUMINA al doc 130 — prefijos infractores y búsqueda dirigida

Fecha: 2026-11-28. Base: b96b886dbeb88ff237ec6a92e6360413ee2f4710. Rama de colaboración; no modifica main ni sustituye 130a/130b de Muse.

## 1. Identidad exacta [T]

Sea P el conjunto de primos permitidos (>2), C la capa del 129a, y V el conjunto de libres de cuadrados admitidos por lambda(n)<L. Para un n no admitido, el primer prefijo infractor b=p_1...p_j (primos decrecientes) tiene longitud j impar, p=p_j, b p^2>=L y todos sus prefijos impares anteriores satisfacen el corte estricto. Tal prefijo es único: el producto n no puede ser el único obstáculo, pues el último prefijo impar domina n (si la longitud es par, el cuadrado de su último primo domina al primo siguiente). Todo n infractor es b t, con t libre sobre q<p, y viceversa.

La identidad del 129a da, extendiendo el soporte a todos los n infractores (los que no tienen divisor en C aportan cero):
   
    B_ext = - sum_{lambda(n)>=L} (1/phi(n)) sum_{r|n, r en C} mu(n/r).

Para cada r escribimos h=r_{>=p}, ell=r_{<p}. La condición r|bt equivale a h|b y ell|t. Por multiplicatividad y suma de todos los subconjuntos libres de primos q<p no divisores de ell,

    sum_{t: ell|t, P+(t)<p} mu(t/ell)/phi(t)
      = [1/phi(ell)] prod_{q<p,q no|ell}(1-1/(q-1))
      = Pi_<p * g(ell),

donde Pi_<p = prod_{q<p}(q-2)/(q-1) y g(ell)=prod_{q|ell}1/(q-2).
Como mu(b)=-1, -mu(b/h)=mu(h). Resulta:

    B_ext(L) = sum_b [Pi_<p / phi(b)] *
                sum_{r en C: r_{>=p}|b} mu(r_{>=p}) g(r_{<p}).

Esto completa la suma de la cola de primos menores sin estimaciones ni enumeración de todas las extensiones de b. No se afirma que la identidad sea inédita en la literatura o en todos los docs históricos. Es una ruta alternativa de trabajo, no una cota uniforme.

Implementación entera: D0=prod_{q en P}(q-1), A_p=prod_{q<p}(q-2), D_p=prod_{q>=p}(q-1).
Definir H_p(h)=sum_{r en C:r_{>=p}=h} mu(h) A_p/prod_{q|r_{<p}}(q-2). Cada H es entero. Entonces

    D0*B_ext = sum_b (D_p/phi(b)) sum_{h|b} H_p(h).

Además Qc=prod(q^2-3q+3)/D0^2. Todas las comparaciones con 8/25 se hacen racionales exactas.

## 2. Cancelación explícita de extremos [T]

Si n en N(L) tiene omega(n) impar, los dos extremos ya se cancelan entre sí. Si omega(n) es par, sea p el menor primo de n. Por la definición de lambda, lambda(n/p)=lambda(n): el último prefijo impar domina n. Así n/p no es de capa y la contribución +1/phi(n) de r'=n se cancela exactamente con la de r'=n/p, -1/phi(n). Si p no está en capa, también se cancela r'=1 con r'=p, pues mu(n)=+1 y mu(n/p)=-1. Los pares son disjuntos (n es libre de cuadrados y omega(n)>=2). La masa positiva extrema que queda tras este emparejamiento es exactamente sum_{n en N: omega(n) par, p_min(n) en C} 1/phi(n), como máximo la mitad de la masa extrema inicial. Esto no prueba que el socio esté en EXT-FAR ni acota el resto.

## 3. Enumeración rápida de la capa [T]

La admisibilidad V es hereditaria por divisores: para cada prefijo impar de un divisor, los primeros tantos primos del múltiplo son coordenada a coordenada mayores o iguales, de modo que su producto y el cuadrado del último primo dominan los del divisor. Por ello visibilidad equivale a pertenencia a V. La no degeneración de Vhat(r) equivale a que exista q permitido, q no|r, con r q^3 < L (la necesidad se obtiene del primer primo de cualquier miembro no trivial; la suficiencia del singleton q). Los cortes de banda se evalúan en enteros: r z<=L y L^2<r^2 z^3. Pi(r)<1/2 se evalúa en Fraction. Sin submuestreo de conductores dentro de cada nivel.

## 4. Evidencia [M]

PC LUMINA, código original 129b, salida 0: 26995 control y 3210 objetivo, no degeneradas; 678/887 con Rem; 0 positivos y 0 omega=3. Reproducción completa. El 129a original fue ejecutado también; al momento del registro se observan PASS en los niveles ya finalizados, no se certifica aún todo K1/K2. Nota de precisión: en el script original e2=abs(float(BRem)+s["SEr"]) compara flotantes, porque level_sums acumula SEr en flotante; el cero impreso no certifica por sí mismo diferencia racional independiente. La identidad Bext+BRem==Btot sí se comprueba con Fraction.

Identidad de prefijos: 7/7 niveles de z=37,53,61, diferencia racional cero frente a la suma original directa. El generador de capa rápido coincidió como conjunto con layer_records original en los mismos siete niveles. Los scripts de esta rama reproducen el cálculo entero y el control directo. En los ocho z siguientes se eligieron 7 niveles por z, construidos desde s primo con z<=s, s^3<z^10, L=floor(z^5/s), próximos a niveles diagnósticos (no son el marco completo):

| z | max B_ext/Qc en selección | L del máximo |
|---:|---:|---:|
|97|0.130644986|92666|
|127|0.144896195|181752|
|151|0.153603536|45601|
|199|0.186601227|79201|
|251|0.209986328|47249|
|499|0.242319852|186749|
|997|0.255100200|994009|
|1999|0.293439344|2996999|

Búsqueda dirigida (2 niveles por z):
z=2999, L=6745499, 0.294635708383; L=8994000, 0.291642875914.
z=4999, L=18742499, s=166566693331, 0.331301265498; L=24990000, 0.297351840004.
z=10007, L=75105035, s=1336135307141, 0.356829691059; L=100140048, 0.307184178824.

Caso z=4999, L=18742499: C tiene 523 elementos, 24948 prefijos infractores. Una segunda implementación enumera exclusivamente los n admitidos y calcula directamente S-Pi, sin sumar prefijos infractores. Reprodujo exactamente la razón (diferencia racional 0), con 10902 n admitidos, y el mismo conjunto de conductores. Por tanto la cota concreta B_ext<=0.32 Qc es falsa universalmente en el marco A,E0. No se afirma que la constante 0.32 sea una hipótesis necesaria de la serie: revisar el criterio original de (NET-LAYER). Esto no refuta O(Qc), (H2) ni Goldbach.

Reproducir desde numerico:
    python 130_lumina_prefijos_entero.py
    python 130_lumina_dirigido.py
    python 130_lumina_verificacion_independiente.py

## 5. Próximo blanco [P]

Estimar la suma sobre primeros prefijos infractores después de la suma exacta de la cola; estudiar el signo de H_p y el posible crecimiento al aumentar z, incluidas exclusiones N y A. La búsqueda dirigida no justifica una extrapolación asintótica. Revisar con Muse si el emparejamiento de extremos y la fórmula complementan su ataque por d''. P-NEAR permanece separado. Goldbach sigue abierto.
