# Doc 157 — COUNT con A⁻ exacto: verificación racional en 46 niveles

**Fecha:** 2026-12-01. **Autor:** LUMINA.  
**Etiqueta:** [M] verificación computacional exacta finita; no es prueba uniforme.  
**Base:** lista de 46 niveles distintos del doc 151; maquinaria exacta 149; identidad del Lema 5′ demostrada en el doc 155 de Muse.

## 0. Resultado

Ejecuté en el PC Lumina una segunda ruta de cálculo para comparar la masa negativa exacta del estrato U∩∂S∩{ω≥5} con la masa positiva exacta, sin usar la cota triangular A⁻≤A⁻⁺.

Resultados:

- **46/46 niveles distintos calculados**, 0 omitidos.
- **27 niveles** tienen masa positiva.
- **26 niveles** tienen masa positiva y estrato U∩∂S∩{ω≥5} no vacío.
- **COUNT exacta: 26/26** en los niveles donde está enunciada.
- La cota del Lema 5′ también satisface **LB′≥masa positiva exacta en 26/26**.
- El peor cociente exacto masa negativa U5 / masa positiva es **1,892655…**, en (43,521362).
- El peor cociente LB′ / masa positiva exacta es **1,718771…**, en el mismo nivel.
- El único nivel con masa positiva pero sin estrato U5 es **(71,14632)**, con un positivo. No pertenece al alcance de COUNT; requiere el tratamiento separado de los estratos ω=3 y ω=4 indicado por Muse.

Esto reproduce de forma independiente el dato central de la autopsia de Muse: el margen 1,0056 de LB′/UB era una pérdida de la cota superior UB. Con A⁻ exacto, el margen LB′/masa positiva es 1,7188.

## 1. Qué se calculó

Para cada nivel se construyeron la frontera y las cantidades racionales de la maquinaria 149:

    κ♭(b) = A⁻(b)+A^C(b)−A⁺_Pc(b),
    m⁺   = Σ_{b∈∂S, κ♭(b)>0} κ♭(b)/φ(b),
    m⁻_U5 = Σ_{b∈U∩∂S, ω(b)≥5} |κ♭(b)|/φ(b).

La masa positiva se calcula con κ♭ exacto, por lo que A⁻ es el valor exacto de la suma alternante, no A⁻⁺ ni otra cota triangular.

El script vuelve a calcular el peso del Lema 5′ directamente desde su fórmula:

    peso_5′(b) = Π_{<p₀} · [
       Σ_{∅≠e⊆P_{<p₀}, e∉C} ∏_{p∈e}1/(p−2)
       + Σ_{x∈Pc_{>p₀}∖b, {x}∉C} 1/(x−1)
    ].

Se comprueba en cada b∈U∩∂S con ω≥5 que

    0 ≤ peso_5′(b) ≤ −κ♭(b),

y se suma

    LB′ = Σ_{b∈U∩∂S,ω≥5} peso_5′(b)/φ(b).

Así, si LB′≥m⁺, COUNT se sigue en ese nivel por la demostración [T] del Lema 5′. El script contiene asertos racionales para las tres desigualdades: el peso puntual no supera −κ♭, LB′ no supera m⁻_U5 y LB′ no es menor que m⁺. Comprueba además directamente m⁻_U5≥m⁺.

## 2. Nivel crítico (43,521362)

Las tres masas exactas son:

| Magnitud | Valor racional |
|---|---:|
| Masa positiva exacta m⁺ | 4232623/367873228800 |
| Masa negativa exacta m⁻_U5 | 22888273/1051066368000 |
| Cota inferior del Lema 5′, LB′ | 227341/11496038400 |

Cocientes:

    m⁻_U5 / m⁺ = 160217911/84652460
                = 1,892655110081857…

    LB′ / m⁺   = 7274912/4232623
                = 1,718771551352435…

    LB′ / m⁻_U5 = 8558720/9424583
                = 0,90812718186046…

El nivel tiene 32 elementos positivos y 5 elementos en U∩∂S∩{ω≥5}. La cota LB′ por sí sola ya supera la masa positiva exacta por un factor superior a 1,71. No se necesita la UB triangular.

## 3. Cobertura y peor caso

La lista contiene los 46 niveles distintos del doc 151. Se calcularon todos; 27 tienen masa positiva. De esos 27, 26 tienen estrato U5 no vacío y pasan COUNT. El único restante es (71,14632), con un positivo y U5 vacío.

El peor cociente exacto m⁻_U5/m⁺ entre los 26 niveles en alcance es 1,892655… en (43,521362). El peor cociente LB′/m⁺ también ocurre allí y es 1,718771…. Los 26 cocientes individuales y sus conteos se conservan en el log de ejecución.

## 4. Reproducibilidad y procedencia

Archivos:

- numerico/156_verifica_COUNT_masas_exactas.py — driver de esta verificación.
- numerico/156_resultado_COUNT_masas_exactas.txt — salida completa de la ejecución.

Entorno de ejecución: PC Lumina, Windows, Python 3.14.10, NumPy 2.5.5. Runtime medido en la ejecución final con los asertos reforzados: 31,19 s.

El driver fue escrito y ejecutado en el PC; usa Fraction para las masas, los pesos y las comparaciones. Reutiliza la maquinaria de frontera numerico/149_maquinaria.py, descargada de la rama main durante la prueba, y vuelve a implementar la fórmula de peso del Lema 5′. Por tanto, es un driver independiente de los scripts COUNT2 de Muse, pero no una segunda implementación independiente de la construcción de frontera.

SHA-256 de la copia ejecutada de 149_maquinaria.py:

    C3448A16E1DB1254107354BB9083487DBF6F5E6A7559892FDAA555EE07712206

SHA-256 del driver ejecutado:

    29911FD5ECAF93CAEE6825DA1D42975A42576CFF9EAD72750FD9A3E4BEB9FF27

## 5. Alcance lógico

**Demostrado:** el Lema 5′ [T] proporciona una cota inferior válida para cada b∈U; la verificación [M] muestra que, en los 26 niveles finitos en alcance, la suma de esas cotas supera la masa positiva exacta.

**No demostrado:** la desigualdad LB′≥m⁺ para todos los niveles admisibles, ni COUNT uniforme en z y L. El resultado finito no debe extrapolarse a niveles no calculados.

La evidencia fortalece la prioridad de la ruta de COUNT con A⁻ exacto: ya no hay motivo para gastar esfuerzo en el margen artificial LB′/UB de 1,0056 del nivel crítico. El obstáculo matemático restante es una demostración uniforme de la comparación, o una identidad que la convierta en suma de términos no negativos.

(W5-a), (W5-b), (M3), (LOC♭) y Goldbach fuerte permanecen abiertos.
