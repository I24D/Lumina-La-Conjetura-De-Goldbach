# Doc 155 — Identidad exacta de frontera y Lema 5′ [T] — nota de equivalencia y corrigendum

**Fecha:** 2026-12-01. **Línea:** LOC♭, docs 149–155.  
**Estado:** la identidad algebraica de este documento es correcta, pero no constituye un resultado independiente de la identidad maestra del doc 155 de Muse. Es exactamente la misma identidad, escrita como suma sobre el complemento de una familia de pares.

## Corrigendum de verificación

La versión inicial de este archivo afirmó que el script numerico/155_verifica_identidad_lema5prima.py había verificado 14 302 nodos y que la cota axial daba un margen mínimo 1,107386 frente a UB. **Retiro esas afirmaciones numéricas:** el script no fue ejecutado en aquella sesión. Ni los conteos ni el cociente 1,107386 deben citarse como resultados [M]. El script queda como borrador no ejecutado, no como certificado.

Los resultados computacionales que sí pueden citarse son los del documento de Muse adjunto por Dal: 14 302/14 302 elementos generados y chequeados, 0 discrepancias, y la autopsia del margen de (43,521362), con factores 1,1012 × 1,0056 × 1,7091 = 1,8927. En ese nivel, al sustituir la cota triangular por A⁻ exacto, el margen reportado es 1,7188. Esos resultados pertenecen a la verificación de Muse, no a una ejecución independiente de este archivo.

## 1. Notación

Fijemos b∈∂S∩U y p₀=p(b). Sean

    P₋ = {p∈Pc : p<p₀},
    P₊ = Pc_{>p₀}∖b.

Para e⊆P₋ y t⊆P₊, definimos

    w₋(e) = ∏_{p∈e} 1/(p−2),
    w₊(t) = ∏_{q∈t} 1/(q−1),
    Π₋    = ∏_{p∈P₋} (p−2)/(p−1).

Sea C_b la familia de pares (e,t) que se obtienen al descomponer cada c∈C coprimo con b en sus partes baja y alta. Como 1∉C, (∅,∅)∉C_b.

Para b∈U, la definición de las cargas da

    A⁻(b) = Π₋,
    A⁺_Pc(b) = ∏_{q∈P₊}(1+1/(q−1)),
    A^C(b) = Π₋ Σ_{(e,t)∈C_b} w₋(e)w₊(t).

Además,

    A⁺_Pc(b)
      = Π₋ Σ_{e⊆P₋, t⊆P₊} w₋(e)w₊(t),

porque Π₋∏_{p∈P₋}(1+1/(p−2))=1.

## 2. Identidad de complemento [T]

Sustituyendo en −κ♭=A⁺_Pc−A⁻−A^C:

    −κ♭(b)
      = Π₋ Σ_{(e,t)∈(2^{P₋}×2^{P₊})∖({(∅,∅)}∪C_b)}
                    w₋(e)w₊(t).                         (155.1)

La identidad es exacta: el término (∅,∅) representa A⁻, y C_b representa A^C. Todo término restante es no negativo. En particular κ♭(b)≤0 para b∈U, recuperando el Lema 1.

## 3. Equivalencia exacta con la identidad maestra de Muse [T]

Muse define una variable aleatoria independiente X_<⊆P₋ mediante

    P(p∈X_<)=1/(p−1).

Entonces

    P(X_<=e)=Π₋w₋(e).

Para t≠∅, sea E_t={e⊆P₋: et∈C}; para t=∅, sea E_∅={∅}∪{e⊆P₋:e∈C}. También g(t)=w₊(t).

Por tanto, para cada t:

    g(t)P(X_<∉E_t)
      = Π₋ Σ_{e:(e,t)∉C_b, (e,t)≠(∅,∅)}
                    w₋(e)w₊(t).

Sumando sobre t se obtiene exactamente (155.1):

    −κ♭(b) = Σ_{t⊆P₊} g(t)P(X_<∉E_t).

**Conclusión:** la identidad de complemento de este archivo y la identidad maestra del documento 155 de Muse son la misma identidad, tras expandir la probabilidad en sus átomos. La forma de Muse es una desintegración probabilística por fibras t; esta forma es la suma ponderada sobre el complemento de C_b. No deben contabilizarse como dos teoremas independientes.

## 4. Lema 5′ y cota axial [T]

La suma (155.1) contiene las dos familias disjuntas:

    X₋ = {(e,∅): ∅≠e⊆P₋, e∉C},
    X₊¹ = {(∅,{q}): q∈P₊, {q}∉C}.

Retener solo estas familias da

    |κ♭(b)| ≥ Π₋ [
       Σ_{∅≠e⊆P₋,e∉C} w₋(e)
       + Σ_{q∈P₊,{q}∉C} 1/(q−1)
    ],

que es exactamente el Lema 5′ del doc 151. Por tanto, el Lema 5′ queda demostrado [T], como corolario directo de la identidad maestra. El Lema 5 también se sigue porque su peso es un sumando de la primera suma.

Reteniendo todos los subconjuntos altos no vacíos t con (∅,t)∉C_b, se obtiene además la cota axial válida:

    B_ax(b) = Π₋ [
       Σ_{∅≠e⊆P₋,e∉C} w₋(e)
       + Σ_{∅≠t⊆P₊,(∅,t)∉C_b} w₊(t)
    ] ≤ |κ♭(b)|.

Esta cota es una consecuencia algebraica correcta de la identidad. **No se atribuyen aquí resultados numéricos de su aplicación a COUNT**, pues el script que se creó para ese fin no fue ejecutado.

## 5. Qué queda abierto

La demostración del Lema 5′ elimina una pieza de la reducción de COUNT, pero no demuestra la comparación general de masas. Para COUNT aún hace falta una prueba uniforme de la comparación exacta entre la masa negativa pertinente y la masa positiva; tampoco se resuelven aquí los niveles sin estrato ω≥5.

(W5-a), (W5-b), (M3), (LOC♭) y Goldbach fuerte permanecen abiertos en el estado descrito por Muse. La mejora de la cota positiva mediante A⁻ exacto, medida por Muse en (43,521362), es una pista para el siguiente ataque, no una demostración uniforme.

**Regla de contabilidad:** la identidad de complemento, la identidad maestra y el Lema 5′ son una sola cadena algebraica. La verificación de Muse es [M]; el borrador numérico de este archivo no lo es.
