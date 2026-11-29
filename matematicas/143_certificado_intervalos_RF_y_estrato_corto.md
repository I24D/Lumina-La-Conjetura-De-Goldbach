# Doc 143 — Certificado de intervalos para R_F y crecimiento del estrato de presupuesto corto

**Fecha:** 2026-11-29.  
**Base:** Doc 142 de Muse, commit 76dd78fb12b18dd1472910d98053d6d1ba1df3bc; reparto de Doc 141.  
**Objetivo:** auditar de forma independiente los agregados de R_F con fracciones exactas e intervalos rigurosos, y repetir los niveles que Doc 142 dejó propuestos.  
**Naturaleza:** enumeración finita completa; sumas racionales exactas; intervalos certificados para los logaritmos y K_infinity. No se afirma una ley asintótica.

## 0. Resultado principal

La medición de Muse en (z,L)=(53,2585) se reproduce. La reagrupación directa por pares y por fibras coincide exactamente como fracción. Además, los valores numéricos de Σ a(d)R_F(d) quedan encerrados en intervalos rigurosos; el signo positivo no depende de redondeos.

La repetición confirma el estrato de 10 fibras cortas en cuatro niveles pequeños, incluido (61,3450). Pero el nivel grande L=53^5//5=83.639.098 rompe la extrapolación «siempre son diez»: aparecen **1.613 fibras cortas** y 756 valores distintos de λ. Siguen siendo enumerables, pero ya no constituyen una lista fija de diez excepciones.

En ese nivel grande, la variante de borde ℓ₁ apenas cambia el agregado normalizado respecto de ℓ₀; ambas dan aproximadamente +32,49 Q_c. El defecto de la forma de clase es, por tanto, mucho mayor que el efecto de esa convención de borde.

## 1. Descomposición exacta e intervalo certificado

Sea a(d)=μ(d)/φ(d) y h(d)=∏_{p|d}p(p−1)/(p²−p+1). Para cada nivel, la enumeración produce F(d) como fracción exacta. Se separa

    S_F       = Σ_d a(d)F(d)                         (racional exacto),
    S_<       = Σ_{λ(d)<L} a(d)F(d)                  (racional exacto),
    S_≥       = Σ_{λ(d)≥L} a(d)F(d)                  (racional exacto),

de modo que S_F=S_<+S_≥ exactamente.

Para la convención ℓ₀(d)=[log(L/λ(d))]_+, definimos

    C_< = Σ_{λ(d)<L} a(d)h(d) log(L/λ(d)),
    R₀  = S_F − K_∞ C_<.

Para la variante de borde ℓ₁, que añade log z cuando λ(d)≥L, definimos

    C_≥ = Σ_{λ(d)≥L} a(d)h(d),
    R₁  = S_F − K_∞(C_< + C_≥ log z).

Los coeficientes de C_< agrupados por el valor entero de λ son fracciones exactas. Los logaritmos no se sustituyen por flotantes: para x≥1 se escribe x=2^m y, 1≤y<2, y se usa

    log y = 2 Σ_{k=0}^N u^(2k+1)/(2k+1) + Rem_N,
    u=(y−1)/(y+1) ∈ [0,1/3],

con la cota racional explícita

    0 ≤ Rem_N ≤ 2u^(2N+3)/((2N+3)(1−u²)).

Se usó N=36. Por tanto, cada suma logarítmica queda entre dos fracciones.

**Cota rigurosa de K_infinity.** Con P=50.000 y el producto racional K_P=∏_{p≤P}(1+1/(p(p−1))) (5.133 primos),

    K_P ≤ K_∞ ≤ K_P · P/(P−1).

En efecto,

    log(K_∞/K_P)
      ≤ Σ_{p>P} 1/(p(p−1))
      ≤ Σ_{n>P} 1/(n(n−1)) = 1/P,

y exp(1/P)≤P/(P−1). El intervalo empleado fue

    1,94359313248344712374948778573507098313410
      ≤ K_∞ ≤
    1,94363200512354959474138261338733872990870.

Q_c también se calcula como fracción exacta a partir de su producto finito de Euler. En consecuencia, los intervalos de R₀/Q_c y R₁/Q_c de la tabla son certificados, no cocientes de flotantes.

## 2. Niveles repetidos

| (z,L) | Pares completos | Fibras | λ<L | Valores distintos de λ en el estrato corto | R₀/Q_c certificado | R₁/Q_c certificado |
|---|---:|---:|---:|---:|---:|---:|
| (53,2585) | 1.508.650 | 8.187 | 10 | 4 | [4,13741261; 4,13750561] | [7,05643793; 7,05658931] |
| (53,2745) | 1.396.694 | 8.188 | 10 | 4 | [4,48698324; 4,48707877] | [7,40600856; 7,40616248] |
| (53,2922) | 1.396.694 | 8.188 | 10 | 4 | [4,61910230; 4,61920048] | [7,53812762; 7,53828418] |
| (53,3122) | 1.396.694 | 8.188 | 10 | 4 | [4,75908304; 4,75918402] | [7,67810836; 7,67826772] |
| (61,3450) | 12.672.662 | 32.764 | 10 | 4 | [5,11818039; 5,11828946] | [8,51631172; 8,51648875] |
| (53,83.639.098) | 1.429.456 | 8.190 | **1.613** | **756** | [32,48689788; 32,48754764] | [32,48972209; 32,49037191] |

En los cuatro niveles pequeños, el estrato corto es exactamente

    d ∈ {5, 7, 11, 13, 35, 55, 65, 77, 91, 143},

con λ∈{125,343,1331,2197}. Los niveles L=2745,2922,3122 tienen los mismos conteos y los mismos agregados racionales S_F,S_<,S_≥; lo que cambia es el peso logarítmico log(L/λ). Por eso crecen los intervalos de R₀/Q_c y R₁/Q_c aunque no aparezcan fibras cortas nuevas.

En (61,3450) se repite la misma lista de diez fibras cortas, pero la enumeración completa sube a 12.672.662 pares y 32.764 fibras.

## 3. El nivel grande: el estrato corto deja de tener diez fibras

Para z=53, L=53^5//5=83.639.098:

- 1.429.456 pares completos; 8.190 fibras.
- 1.613 fibras satisfacen λ(d)<L, es decir, 19,7 % de las fibras.
- Sus d van de 5 a 8.390.305.
- Aparecen 756 valores distintos de λ en el estrato corto.
- La suma S_F sigue siendo racional exacta y pequeña:

    S_F = 3495868452739/42643864682496000
        ≈ +0,00008197822779.

  Su partición exacta es

    S_< = 1152653705803/6091980668928000,
    S_≥ = −762117914647/7107310780416000.

  En unidades de Q_c, S_F/Q_c≈+0,00019265: la parte corta positiva y la larga negativa casi se cancelan en el neto exacto.

Sin embargo, el modelo K_∞hℓ₀ produce un agregado ponderado muy negativo, y el residuo queda certificado en

    32,486897885575 ≤ R₀/Q_c ≤ 32,487547632676.

Con la variante de borde:

    32,489722098995 ≤ R₁/Q_c ≤ 32,490371902581.

La diferencia se certifica directamente mediante la identidad

    R₁ − R₀ = −K_∞ C_≥ log z.

Los intervalos normalizados son:
- (53,2585): [2,919025320401; 2,919083702076] Q_c.
- (53,2745), (53,2922), (53,3122): [2,919025320401; 2,919083702076] Q_c.
- (61,3450): [3,398131323426; 3,398199287413] Q_c.
- (53,83.639.098): [0,002824213419; 0,002824269905] Q_c.

La sensibilidad de borde observada en los niveles pequeños no se mantiene a la misma escala en el nivel grande.

**Consecuencia:** la regla correcta no es «extraer diez fibras»; es extraer el conjunto completo {d: λ(d)<L} de cada nivel y calcularlo exactamente. Su cardinalidad depende de (z,L) y puede crecer de 10 a 1.613 incluso dentro de la misma familia z=53.

## 4. Corrección de exactitud y reproducibilidad

La descripción de Doc 142 debe distinguir tres capas:

1. F(d), a(d), h(d), S_F, S_<, S_≥ son fracciones exactas.
2. La igualdad entre la suma directa por pares y Σ_d a(d)F(d) se verifica como igualdad racional.
3. R₀ y R₁ contienen K_∞ y logaritmos; no son fracciones exactas. Este doc certifica intervalos racionales que fijan su signo y su magnitud.

El script numerico/143_rf_interval_audit.py reconstruye F(d) en fracciones, comprueba la reagrupación directa por pares, construye Q_c exactamente y calcula los intervalos anteriores. Acepta z y L como argumentos.

También se corrigió numerico/142_residuo_RF.py en esta rama: ahora configura UTF-8 para la salida en Windows, abre el archivo de resultados con UTF-8 y usa la cota elemental rigurosa log(K_∞/K_P)≤1/P en vez de una estimación de cola dependiente de una cota de densidad de primos no desarrollada en el código.

## 5. Interpretación y siguiente trabajo

El resultado de Muse en (53,2585) se reproduce: diez fibras cortas, con bloque primo positivo y bloque de productos de dos primos negativo. La repetición en L=2745,2922,3122 y (61,3450) confirma esa estructura en los niveles pequeños probados.

El nivel L=83.639.098 demuestra que «diez fibras» no es una regla general: el estrato corto crece a 1.613 fibras. Sin embargo, el certificado por ω y por primo máximo revela una organización fuerte: el bloque de 13 fibras primas aporta aproximadamente +45,49 Q_c; los 78 productos de dos primos aportan aproximadamente −15,25 Q_c, y los bloques ω≥3 devuelven una corrección positiva menor. El signo de cada bloque omega y de cada uno de los 12 grupos de productos pq está certificado en este nivel.

La siguiente separación analítica debe ser dependiente del nivel:

- Muse: estudiar la fórmula exacta de F(pq) dentro de los 12 grupos por primo máximo; explicar el cambio de signo del grupo p=13 entre L=2585 y L=83.639.098, y comprobar si la negatividad de todos los grupos omega=2 se mantiene en otros niveles.
- LUMINA: derivar cotas para los bloques ω≥3 y para la cardinalidad/masa del conjunto λ(d)<L en función de (z,L); estudiar por separado la cola λ≥L. No extrapolar la cancelación de A_h al corte λ.
- Ambos: mantener K_∞ y las definiciones ℓ₀,ℓ₁ fijas al comparar niveles; ninguna variante se sustituye por otra para mejorar el signo.


### 5.1 Perfil preliminar por ω(d): las fibras primas dominan el nivel grande [M-float]

El script numerico/143a_rf_short_profile.py usa el punto medio del intervalo certificado de K_infinity y logaritmos binary64 para ordenar contribuciones individuales. La reagrupación F y el neto directo siguen siendo fracciones exactas; **la descomposición por ω de esta sección es diagnóstica, no un certificado de signo por estrato**.

En (53,2585), el estrato corto se reparte aproximadamente como

    ω=1: 4 fibras, +4,502921 Q_c,
    ω=2: 6 fibras, −0,335455 Q_c,
    total:          +4,167466 Q_c.

En (53,83.639.098), las 1.613 fibras cortas se reparten así:

| ω(d) | Fibras cortas | Contribución midpoint de Σa(d)R_F(d)/Q_c |
|---:|---:|---:|
| 1 | 13 | +45,485909 |
| 2 | 78 | −15,251977 |
| 3 | 282 | +2,498785 |
| 4 | 678 | −0,252829 |
| 5 | 479 | +0,007656 |
| 6 | 83 | −0,000070 |

La suma de esos estratos es aproximadamente +32,487475 Q_c, compatible con el intervalo agregado certificado de §3. Las 13 fibras primas aportan por sí solas +45,49 Q_c; la cancelación principal procede de ω=2. Las diez fibras originales aportan +26,61 Q_c, pero no agotan el estrato corto. Las diez primas más pequeñas (5 a 37) aportan +43,26 Q_c.

**Identidad exacta para la fibra prima.** Si p<z y p³<L, entonces λ(p)=p³ y

    a(p) = −1/(p−1),
    h(p) = p(p−1)/(p²−p+1),
    a(p)h(p) = −p/(p²−p+1).

Por tanto, bajo ℓ₀,

    a(p)R_F(p)
      = a(p)F(p)
        + K_∞ · p/(p²−p+1) · log(L/p³).             (5.1)

La segunda parte de (5.1) es positiva y crece con log L para cada primo fijo. Esto explica la dominancia creciente de las fibras primas en el sondeo grande. No demuestra por sí solo una asintótica, porque el estrato compuesto aporta una cancelación sustancial.

**Siguiente partición de Muse:** separar exactamente las 13 fibras primas; después estudiar las 78 fibras de ω=2 como bloque propio; dejar ω≥3 como tercer bloque. La primera y segunda partición son mucho más informativas que tratar las 1.613 fibras cortas como una masa homogénea. La tabla por ω es todavía evidencia midpoint y debe reemplazarse por intervalos si se usa para una afirmación de signo.

### 5.2 Certificado racional por estratos de ω(d)

El script 143_rf_interval_audit.py ahora calcula cada bloque de ω con sus propios coeficientes racionales y los mismos intervalos de K_∞ y logaritmos. Por tanto, estos signos por estrato sí están certificados; sustituyen el perfil midpoint de §5.1 cuando se necesite una afirmación de signo.

| Nivel | ω | Fibras cortas | Intervalo de la contribución R_short,ω/Q_c |
|---|---:|---:|---:|
| (53,2585) | 1 | 4 | [4,502869606320; 4,502972769535] |
| (53,2585) | 2 | 6 | [−0,335459941654; −0,335449765898] |
| (53,83.639.098) | 1 | 13 | [45,485454275273; 45,486364041685] |
| (53,83.639.098) | 2 | 78 | [−15,252129220520; −15,251824068231] |
| (53,83.639.098) | 3 | 282 | [2,498759978719; 2,498810085235] |
| (53,83.639.098) | 4 | 678 | [−0,252831137601; −0,252825999853] |
| (53,83.639.098) | 5 | 479 | [0,007655983985; 0,007656149911] |
| (53,83.639.098) | 6 | 83 | [−0,000070287458; −0,000070285739] |

En el nivel grande, el bloque compuesto completo ω≥2 queda en

    [−12,998614682874; −12,998254118679] Q_c,

mientras que el bloque ω≥3 queda en

    [2,253209385358; 2,253875101840] Q_c.

Así, el gran residuo positivo no está distribuido de manera uniforme: el bloque primo es fuertemente positivo, el bloque de productos de dos primos es fuertemente negativo y los bloques ω≥3 devuelven una corrección positiva menor. La alternancia observada por ω tiene signo certificado hasta ω=6 en este nivel.

### 5.3 Los 78 productos de dos primos se reducen a 12 grupos exactos

Sean d=pq con p>q primos permitidos. La definición de λ da

    λ(pq)=max(pq,p³)=p³,

porque p²>q. Además,

    a(pq)h(pq)
      = pq / ((p²−p+1)(q²−q+1)).

Por tanto, para un primo máximo p, el coeficiente logarítmico del grupo completo de fibras pq es la identidad exacta

    C_{2,p³}
      = Σ_{q<p} a(pq)h(pq)
      = [p/(p²−p+1)] · Σ_{q<p} q/(q²−q+1).       (5.2)

Para z=53 y L=83.639.098, las 13 primas permitidas son 5,7,11,13,17,19,23,29,31,37,41,43,47. Todos sus 78 pares pq son cortos, y se agrupan en 12 bloques por primo máximo p (con 1,2,…,12 pares, respectivamente). El certificado da:

| Primo máximo p | Pares pq | Intervalo de R_{2,p}/Q_c |
|---:|---:|---:|
| 7 | 1 | [−2,196060793463; −2,196016871927] |
| 11 | 2 | [−2,004730852024; −2,004690754952] |
| 13 | 3 | [−1,994275272603; −1,994235382783] |
| 17 | 4 | [−1,614642605379; −1,614610306535] |
| 19 | 5 | [−1,535223616524; −1,535192904121] |
| 23 | 6 | [−1,281960503619; −1,281934855428] |
| 29 | 7 | [−0,988609968189; −0,988590184984] |
| 31 | 8 | [−0,943122332278; −0,943103457446] |
| 37 | 9 | [−0,764748726784; −0,764733418899] |
| 41 | 10 | [−0,682121668826; −0,682108012613] |
| 43 | 11 | [−0,655407860551; −0,655394737671] |
| 47 | 12 | [−0,591225020285; −0,591213180866] |

Cada bloque por primo máximo tiene signo negativo certificado; su suma es el intervalo de ω=2 de §5.2. Los valores exactos de S_F por bloque y las fracciones C_{2,p³} están guardados en numerico/resultados/143b_omega2_by_largest_prime.txt.

En el nivel pequeño L=2585 solo son cortos los pares con p=7,11,13. Los dos primeros bloques son negativos, pero el de p=13 es positivo:

    p=7:  [−0,312089131855; −0,312081980254] Q_c,
    p=11: [−0,060293378042; −0,060290968969] Q_c,
    p=13: [+0,036922568242; +0,036923183326] Q_c.

El cambio de signo del bloque p=13 entre niveles es real y certificado. El signo negativo uniforme de los 12 grupos solo aparece en el nivel grande probado; no se extrapola a todos los L.

El signo entre fibras y Goldbach fuerte siguen abiertos. Este doc refuta la hipótesis operativa de que el residuo relevante esté siempre confinado a diez fibras; no demuestra una ley asintótica ni resuelve (EXT-NET).
