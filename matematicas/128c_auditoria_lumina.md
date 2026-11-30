# Doc 128c — Auditoría adversarial de LUMINA a los docs 128, 128a y 128b

**Fecha:** 2026-11-28  
**Base auditada:** commit `a09620711050740b3fa10f29c3b89b64bf767f4c` (rama `main`).  
**Alcance:** revisión algebraica de las identidades, revisión estática de los scripts y salidas versionadas, y reproducción independiente del conteo de candidatos de KC. No se afirma una nueva ejecución completa de los DFS de 128b ni de la maquinaria pesada de 128a.

## 0. Veredicto ejecutivo

1. **Identidad C: CONFIRMADA como identidad algebraica exacta**, bajo las definiciones de `Out(r)`, `capa`, `lambda` y `Vhat` de la línea. La reindexación `n = r d'`, la factorización de `phi` y la suma completa de Möbius son correctas.
2. **La interpretación de `B(L)` como una frontera delgada NO está demostrada.** La fórmula obtenida es el complemento completo de los divisores retenidos, no una localización en una vecindad de los umbrales. Contiene divisores extremos `r=1` y `r=n` para todo `n` de la suma exterior. También contiene la contribución completa de `Rem` en los conductores de capa. La identidad cambia la representación, pero aún no reduce cuantitativamente el problema.
3. **Lema 5 y el signo `E_Rem <= 0` hasta `L/r <= 27625`: CONFIRMADOS**, condicionados a los Lemas 1–2 y a las definiciones heredadas del doc 125b. La minimización que produce 27625 es correcta y el testigo abstracto prueba la nitidez del sistema de desigualdades considerado, no la existencia de un contraejemplo en un marco real.
4. **La caza KC está descrita de forma demasiado amplia:** el control se submuestrea en el propio script. Los 2242 controles reportados no son el universo completo. La región objetivo de 3210 instancias sí se recorre completa en los 60 niveles seleccionados.
5. Hay erratas numéricas y referencias desactualizadas que deben corregirse antes de congelar el doc 128.

**Balance:** el doc 128 descubre una identidad de Möbius válida y extiende un teorema de signo importante. No demuestra todavía `NET-CUT`, `P-NEAR), ni la concentración de `B(L)` en una frontera delgada. Goldbach permanece abierto.

---

## 1. Auditoría de Identidad C

### 1.1 Derivación: correcta

Sea `C_L` la familia de conductores de capa del nivel `L`. Por Identidad A,

```
M(r) - P(r) = - sum_{d' in Out(r)} mu(d')/phi(d').
```

Para cada par coprimo `(r,d')=1`, ambos libres de cuadrados, se define `n=r d'`. Entonces:

- `n` es libre de cuadrados;
- `phi(n)=phi(r)phi(d')`;
- `mu(n/r)=mu(d')`;
- la condición `d' in Out(r)` se expresa por las dos condiciones simultáneas
  `lambda(n) >= L` y `r lambda(n/r) >= L`.

Por tanto,

```
Snet(L) = sum_{r in C_L} (M(r)-P(r))/phi(r)
        = - sum_{n sqfree, lambda(n)>=L} 1/phi(n)
            sum_{r|n, r in C_L, r lambda(n/r)>=L} mu(n/r).
```

Como `lambda(n)>=L>1`, necesariamente `n>1`, y

```
sum_{r|n} mu(n/r) = sum_{d'|n} mu(d') = 0.
```

Restar la suma retenida de la suma completa da exactamente

```
Snet(L) = B(L)
        = sum_{n sqfree, lambda(n)>=L} 1/phi(n)
            sum_{r|n, r notin C_L OR r lambda(n/r)<L} mu(n/r).
```

El signo de la fórmula de frontera es correcto. La factorización de `phi` también es correcta porque la parametrización conserva `(r,d')=1`.

### 1.2 La grieta: «complemento» no significa «frontera delgada»

La identidad anterior describe el complemento de la región retenida en el retículo de divisores. No demuestra que los divisores excluidos estén cerca de los dos umbrales.

Hay un testigo estructural inmediato: para todo `n` de la suma exterior,

- `r=1` pertenece al complemento porque `1 notin C_L`; su término es `mu(n)/phi(n)`;
- `r=n` también pertenece al complemento: `lambda(n)>=L` implica que `n` no es visible en `V^+(L)), así que `n notin C_L`; su término es `mu(1)/phi(n)=1/phi(n)`.

Estos son divisores extremos, no conductores «junto a la frontera» de la capa. Además, para `r in C_L`, la condición `r lambda(n/r)<L` junto con `lambda(n)>=L` es precisamente la situación `d' in Rem(r)`. Por ello, `B(L)` incluye toda la contribución de `Rem`:

```
B_Rem(L) = sum_{r in C_L} 1/phi(r)
              sum_{d' in Rem(r)} mu(d')/phi(d')
          = - sum_{r in C_L} E_Rem(r)/phi(r).
```

Así, una descomposición exacta es

```
B(L) = B_outside(L) - sum_{r in C_L} E_Rem(r)/phi(r),
```

donde `B_outside` agrupa todos los divisores `r notin C_L` de los `n` con `lambda(n)>=L`. Ese término abarca el complemento entero fuera de la capa; no hay en el doc una prueba de que sea delgado, pequeño o localizable cerca de un umbral.

**Conclusión adversarial:** la cancelación de Möbius del retículo completo sí es estructural. Pero la afirmación «el residuo vive en dos conjuntos delgados próximos a los cortes» no se sigue de Identidad C. El residuo exacto es un complemento global, con términos fuera de capa y con la masa completa de `Rem`. La frase «frontera» solo es segura en sentido combinatorio de complemento de una región; no en el sentido analítico de una frontera fina.

### 1.3 Qué falta para que Identidad C cambie la dificultad del problema

Hace falta al menos uno de estos resultados, ninguno demostrado en 128:

1. **Localización:** demostrar que, tras agrupar por `n`, los términos del complemento fuera de capa se cancelan salvo una vecindad cuantificada de `r lambda(n/r)=L` y de los bordes de `C_L`.
2. **Cota directa:** acotar `B_outside(L)` uniformemente por `Q_c(L)`, conservando el signo y la dependencia en `L`.
3. **Agrupación adicional:** una identidad que cancele explícitamente los divisores extremos y el resto de los divisores no pertenecientes a la capa, sin reintroducir el valor absoluto que ya falló en la ruta anterior.

Hasta obtener uno de esos pasos, `NET-CUT` sigue siendo el nuevo nombre de la cota pendiente, no una cota demostrada.

### 1.4 Reproducibilidad de K1 y alcance de las mediciones

El K1 de `128a_signo_mp.py` verifica Identidad C en `z=37` y cuatro niveles. Las sumas internas de Möbius se calculan como enteros y la suma completa vale exactamente cero. Sin embargo, las sumas ponderadas por `1/phi(n)` y la comparación final `B(L)-Snet` se evalúan con `float`/ `math.fsum`, no con `Fraction`. La demostración algebraica es exacta; el chequeo numérico final no es una verificación racional exacta. Conviene que el script use `Fraction` o aritmética entera con denominador común si se desea que el PASS computacional sea exacto de extremo a extremo.

Las mediciones K2/K3 son mediciones de niveles seleccionados, no una prueba uniforme:

- K2 selecciona cuatro niveles próximos a `u_L=2` y añade `L=z^5//5` como nivel de estrés. Ese nivel adicional corresponde formalmente a dividir por 5, no a uno de los primos `s>=z` que generan los niveles muestreados.
- K3 en `z=83` llama a `sweep(..., big=False)`: solo usa los cuatro niveles capados y omite `L=z^5//5`. Por tanto, `0.0670 Q_c` es el máximo entre esos cuatro niveles, no un máximo demostrado sobre todos los niveles del marco ni sobre el nivel adicional.
- Los datos siguen siendo [M]. No prueban `NET-CUT` ni una constante uniforme.

---

## 2. Auditoría de Lema 5 y de `E_Rem`

### 2.1 Lema 5: correcto

Para `d'=q1 q2 q3` con `q1>q2>q3>=5` y `d' in Rem(r)`:

1. Por los Lemas 1–2 heredados, la posición impar que falla contiene un número `j` par y no nulo de primos de `d'`. Como `omega(d')=3`, queda `j=2`.
2. Los dos primos de `d'` en el prefijo son necesariamente `q1,q2`. Si `R*|r` es el producto de los primos de `r` en ese prefijo, entonces `P_m=q1 q2 R*` y `p_m<=q2`.
3. El fallo da `p_m^2 q1 q2 R* >= L`; la condición de Nathanson en la posición 3 da `L > r q1 q2 q3^3`.
4. Cancelando `q1 q2 R*), con `r=R* r'` y `r'>=1`, resulta `p_m^2 > r' q3^3 >= q3^3`. Como `p_m<=q2`, se obtiene `q2^2>q3^3), es decir `q2>q3^(3/2)`.

No he encontrado una inversión de desigualdad ni una cancelación ilegítima en esta prueba, dadas las hipótesis heredadas.

### 2.2 Umbral 27625: correcto y globalmente mínimo

- Si `q3=5`, entonces `q2>=13`, `q1>=17`, y `q1 q2 q3^3>=17*13*125=27625`.
- Si `q3=7`, entonces `q2>=19`, `q1>=23`, y el producto es `23*19*343=149891`.
- Si `q3>=11`, se tiene `q1>q2>q3^(3/2)`, por lo que el producto es mayor que `q3^6>=11^6=1771561`.

Por tanto, todo elemento de `Rem` con `omega(d')=3` requiere estrictamente `L/r>27625`.

Para `omega(d')>=5`, la condición en la posición 5 da `L/r>q5^2 Q5>=2127125`. Con `omega(d')=1` excluido por el Lema 1, para `L/r<=27625` solo pueden quedar elementos de `omega` par. En ellos `mu(d')=+1), y cada contribución a `E_Rem=-sum_Rem mu(d')/phi(d')` es no positiva. El teorema `E_Rem(r)<=0` hasta 27625 queda demostrado bajo esas hipótesis.

### 2.3 Nitidez del método: alcance correcto

El ejemplo abstracto `(r,d',L)=(19,1105,524876)` satisface las desigualdades listadas y produce `L/r=27625+1/19`, con contribución aislada `+1/768`. Es un testigo válido de que **ese sistema abstracto de desigualdades** no puede dar una frontera mayor. No es un contraejemplo en `ℒ_A` ni una refutación de `E_Rem<=0) para marcos reales. La distinción del doc es correcta.

La condición `q2>q3^(3/2)` es necesaria para que `omega(d')=3` aparezca en `Rem`; por sí sola no es suficiente. La caracterización necesaria y suficiente sigue siendo la conjunción de los predicados completos de pertenencia a `Vhat` y fallo en `V^+(L)`. Conviene evitar llamar «criterio iff» a la desigualdad del Lema 5.

### 2.4 Erratas aritméticas y de alcance

Corregir en 128b:

- `23*19*7^3 = 149891`, no `149899`.
- `27625^(2/3) = 913.835849...`, no aproximadamente `914.24`. El primer primo que satisface `z^3>27625^2` sigue siendo `919`; ese veredicto no cambia.
- En §2 se afirma que la condición de capa para el testigo abstracto exigiría `z>998`. De las desigualdades de capa impresas, `z <= L/r < z^(3/2)`, se deduce solamente `z>913.835849...`; `z=919` satisface esa condición numérica para `L/r=27625+1/19`. Si se pretende excluir el testigo de marcos reales por una restricción adicional de `ℒ_A`, esa restricción debe enunciarse y demostrarse aparte. No se debe atribuir el umbral 998 a la condición de capa mostrada.

---

## 3. Auditoría de KC: el control está submuestreado

En `128b_erem_sign.py`, el bloque KC contiene:

```python
if len(ctl) > 40:
    ctl = ctl[::len(ctl) // 40 + 1]
```

La reducción se aplica **antes** de ejecutar `rem_exact`. Por ello, los conteos de control de la salida son muestras deterministas por salto, no una enumeración completa.

Reproduje de forma independiente la generación de candidatos con `allowed_primes`, `frame_levels`, `in_Vplus` y los mismos intervalos. La condición `len(Vhat)>=2` equivale a que exista un primo permitido `p∤r` con `r p^3<L` (si existe cualquier `d'>1` en `Vhat`, su mayor primo `q1` ya cumple esa condición y el singleton `q1` también pertenece). Los conteos son:

| z | Objetivo no degenerado, recorrido completo | Control no degenerado antes del muestreo | Control no degenerado enviado a `rem_exact` |
|---:|---:|---:|---:|
| 127 | 127 | 3144 | 344 |
| 131 | 238 | 3551 | 349 |
| 137 | 425 | 4164 | 372 |
| 139 | 512 | 4518 | 374 |
| 149 | 887 | 5583 | 399 |
| 151 | 1021 | 6035 | 404 |
| **Total** | **3210** | **26995** | **2242** |

Antes del filtro de no degeneración, el control contiene 29 337 candidatos; el control muestreado contiene 2 375 candidatos, de los cuales 2 242 son no degenerados. Así, los `5452` de la síntesis son `3210` objetivos completos + `2242` controles muestreados. Los `660` controles con `Rem != vacío` también pertenecen solo a la muestra.

**Corrección requerida:** describir KC como búsqueda exhaustiva en el objetivo de los 60 niveles seleccionados y como muestra de control; no presentar 5452 como total exhaustivo de ambas regiones. Esta corrección no cambia el teorema de signo: el control `L/r<=1331` ya estaba cubierto, y para `z<=151` el objetivo satisface `L/r<151^(3/2)<27625`, por lo que el nuevo teorema también cubre toda la región objetivo medida. La caza no añade evidencia independiente al signo en esas ventanas.

---

## 4. Inconsistencias entre los documentos

1. `128a_signo_mp.md` §5 todavía dice que `NET-LAYER` se sigue de `NET-CUT` solo para `L/r<=1331` y mantiene el nombre `EREM-SIGN`. La síntesis 128 ya actualiza correctamente el rango a `27625` y el residuo a `EREM-SIGN'`. Actualizar 128a para que ambos documentos concuerden.
2. La afirmación de 128a de que `B(L)` es una suma sobre conjuntos delgados cerca de los cortes debe rebajarse a [P] o acompañarse de un lema de localización. La identidad C no proporciona esa localización.
3. El máximo `0.0670` de z=83 debe rotularse «máximo en los cuatro niveles capados examinados», no máximo global del marco.

---

## 5. Próximos pasos matemáticos recomendados

1. **No atacar todavía `B(L)` por conteo de una frontera supuestamente delgada.** Primero demostrar la localización, o cambiar explícitamente el objeto a la suma global del complemento.
2. Separar y estudiar
   `B_outside(L)` y `-sum_{r in capa} E_Rem(r)/phi(r)`.
   El segundo término tiene signo no negativo hasta 27625; el primero debe compensarlo para que el neto sea pequeño. Esta descomposición hace visible dónde se requiere cancelación adicional.
3. Para el residuo `L/r>27625`, la instancia abstracta identifica la estructura mínima `1105=5*13*17), pero no dice que aparezca en `ℒ_A`. El siguiente paso útil es explotar las restricciones concretas de `ℒ_A` en lugar de seguir afinando las mismas desigualdades de Nathanson.
4. Mantener `P-NEAR` separado: la identidad C no lo acota. Su doble suma sobre `omega(d')` par sigue siendo un frente pendiente.

## 6. Estado final de la auditoría

- **[T] Confirmado:** Identidades A, B y C como igualdades algebraicas.
- **[T] Confirmado:** Lema 5, umbral 27625 y `E_Rem<=0` en `L/r<=27625`, bajo las hipótesis heredadas.
- **[T] Confirmado con alcance limitado:** testigo abstracto que prueba la nitidez del sistema de desigualdades, no de los marcos reales.
- **[P] No demostrado:** que `B(L)` esté soportada o concentrada en una frontera delgada; `NET-CUT); `P-NEAR); `EREM-SIGN'` en `L/r>27625`.
- **[M] Corregir presentación:** KC control submuestreado; z=83 medido solo en cuatro niveles capados; K1 ponderado con aritmética flotante.

**Conclusión:** la Identidad C se sostiene, pero la afirmación fuerte de que el cuello de botella se convirtió en una frontera delgada no. El avance real es una reindexación exacta y un teorema de signo ampliado. La dificultad cuantitativa sigue presente en el complemento global del retículo de divisores.
