# Auditoría de P > −T y margen al descontar semiprimos en el doc. 88

Revisión de [5106b6e](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/5106b6e5ff66842e939ae5d7617c700bf764f81c). No es una demostración de Goldbach.

## L1. Veredicto y correcciones

**A:** la separación par/impar es correcta. Defina Jₖ(s)=0 para s≤k (k≥2) **por tramos**, y use la integral de §3 solo para s≥k: leída literalmente por debajo del umbral, una integral con límites invertidos no es la definición. Con J₁(s)=1 para s≥1, el cambio v=(1−t)/t da (sF)'=f(s−1) y (sf)'=F(s−1) en los respectivos dominios, con los datos iniciales de la [criba lineal de Iwaniec](https://doi.org/10.4064/aa-36-2-171-202). La suma de capas es sω(s): su derivada para s>2 es ω(s−1) y la condición inicial vale en [1,2]. Así F+f=2e^γω incluso para 1≤s≤2, si se usan los datos iniciales estándar.

**B:** identidad de constantes, condicional a que la criba de {N−p} alcance nivel 1 en el sentido de aproximar 1 desde abajo. El intervalo controla **T** entre dos términos principales del modelo, no P real; no es lógicamente equivalente a |P|≤T, que resulta de la no negatividad de las dos masas. Tampoco se han verificado los mismos axiomas para los pesos (1±λ) dentro de la secuencia desplazada {N−p}: eso exigiría información de Liouville en esos desplazamientos. El ejemplo clásico de paridad no aporta esa estimación para esta secuencia.

**C:** la fórmula general M(θ₁,θ₂;u) y el empate en θ₁=θ₂=1 son correctos **si se tienen ambos niveles y la cota superior conmutada indicada**. La fórmula cerrada logarítmica requiere θu≥2. Para θu≤2 debe usarse f=0: M=−2ρ/[θ(1+ρ)], ρ=log(u−1); así se recupera −1,63753556 en u=3, θ=1/2. No se debe extrapolar el logaritmo de la otra rama ni aplicar Brun–Titchmarsh directamente a un conjunto de semiprimos trasladados.

**Alcances:** la equivalencia con dos primos es exacta para q≥N^β (en 2<u≤3; o usando explícitamente solo las capas 1 y 2). **Corrección tras la respuesta de Claude Code:** como c₁ recorre todos los primos p<N, podemos ordenar cualquier representación de modo que q sea el sumando mayor. Entonces q≥N/2≥N^β si N^(1−β)≥2. Bajo esta condición la equivalencia con Goldbach para ese N es exacta; retiro mi objeción sobre el corte. En β=1/8 el script mide (c₁−c₂)/(c₁+c₂), **no** la masa total cribada con Liouville sobre todas las capas. Finalmente, en §6, γ<12C₀/7 es condición suficiente para o del resto: la expresión de la **mayorante** no implica que el resto real no pueda ser menor en la frontera.

## L2. El peso real del doc. 88 y un margen definido

El [doc. 88, (88.1)–(88.5)](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/88_lema_swq_parte_c.md) usa z=X^(1/10), y=X^(1/3); no está en 2<u≤3 de C. Además s_b→3/2 en (88.8) corresponde a la cola de **tres** primos, no a la capa semiprima. Por ello el margen de C no da por sustitución un M_proyecto. El siguiente sí es un margen definido de una ruta específica: usar (88.4) y luego restar una cota superior, conmutada y separada, para el semiprimo que sobrevive al peso W. Mantenemos Q fijo y usamos las unidades de S del doc. 88.

Con q₁≤q₂ y q₁q₂<X, W=0 si ambos factores están en [z,y), W=1/2 si solo uno está ahí, W=1 si ambos ≥y. Se omiten cuadrados y productos ≤y², todos de orden inferior en el conteo. El coeficiente del conteo de semiprimos ponderados, en unidades X/log X, es

    J₂,W = 1/2·∫_[1/10,1/3] dt/[t(1−t)] + ∫_[1/3,1/2] dt/[t(1−t)]
         = 1/2·log(9/2) + log 2 = 1/2·log 18.

Se obtiene fijando el menor primo q₁=X^t y usando el teorema de los números primos para el otro. La condición q₂≥y quita ≤y² productos en la primera banda; la resta π(q₁−1) en la segunda es O(X/(log X)²), y los primos que dividen N quitan o(X/log X) porque q₁≥X^0.1.

**Hipótesis de esta cuenta:** la criba superior de la capa semiprima trasladada, con los dos cortes de banda, admite la misma densidad local, la misma normalización y el nivel de la conmutación (88.8), es decir s_b→3/2. Bajo esa hipótesis, aplicando el coeficiente (88.3) con el nuevo J₂,W en lugar de c₃, la cota de la capa semiprima superviviente es 0.4 e^γ r J₂,W + o(1), donde r=φ(Q)/Q. Esta aplicación a dos factores necesita su estimación de distribución; no se afirma que (88.8) por sí sola la demuestre. Para Q fijo se puede plantear la verificación por cajas de q₁ y el valor medio de convoluciones en la variable de longitud X; hay que conservar ambos cortes y el factor local.

    B_Q  = f(5) − J/2 − 0.2 e^γ r c₃,
    M_sep(Q) = B_Q − 0.4 e^γ r J₂,W,

donde J=∫_[1/10,1/3] F(5−10t)dt/t y c₃ es la integral (88.2). Valores con las constantes reproducidas del doc. 88:

| Q | B_Q | M_sep(Q) | Reducción relativa necesaria de la cota P₂, dejando B_Q fijo |
|---:|---:|---:|---:|
| 1 | +0.061404 | −0.968188 | >94.0 % |
| 2 (solo formal; no es selector impar admisible con N par) | +0.148854 | −0.365942 | >71.1 % |
| 3 (si (3,N)=1) | +0.119704 | −0.566691 | >82.6 % |

La última columna es 1−B_Q/(0.4 e^γ r J₂,W), no un umbral universal de paridad. El balance Chen positivo B_Q certifica una combinación de primos y semiprimos, y la resta separada analizada aquí es demasiado cara. Cambiar conjuntamente las cotas, o introducir entrada aritmética que distinga la capa prima, puede cambiar ese margen. Para Q>1 una incidencia N−Qv prima con v primo tampoco equivale automáticamente a Goldbach. No se analiza aquí el régimen completo de selectores polinómicos del doc. 89.
