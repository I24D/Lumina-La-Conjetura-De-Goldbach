# Doc 129b — Errata del doc 128 (auditoría 128c) y caza de control completa del 128b

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), errata de los
docs 128a y 128b según la auditoría adversarial 128c de
Lumina Chat. **Script:** `129b_caza_completa.py` (stdlib;
reutiliza sin tocar la maquinaria del script 128b, que a su
vez importa la de los docs 109/120a). **Salida:**
`salida_doc129b_local.txt`.
**Etiquetas:** [T] = teorema, [M] = medición/verificación,
[P] = pendiente.

---

## 0. Veredicto en breve

Las seis correcciones de la auditoría 128c **se sostienen
todas**, verificadas una a una contra los textos y con
re-ejecución; ninguna tumba un teorema de los docs
128a/128b, pero dos eran sustantivas:

1. **Aritmética del 128b corregida [T]:** 149899 →
   **149891** (23·19·7³) y 27625^{2/3} ≈ 914,24 →
   **913,83585**. El mínimo global 27625 y el primer
   primo z = 919 no cambian (§§1–2).
2. **«z > 998» RETIRADO (128b §2):** la desigualdad de
   capa presentada permite z = 919 y ninguna restricción
   adicional de ℒ_A está demostrada en la serie; lo
   demostrado queda en **z ≥ 919** (§3).
3. **Umbral del 128a actualizado en el registro:** donde
   el 128a dice E_Rem ≤ 0 para L/r ≤ 1331 (§0 y §5) debe
   leerse **27625** tras el doc 128b (§4).
4. **La cifra de z = 83 del 128a (0,0670)** es un máximo
   sobre los cuatro niveles capados seleccionados, no
   una exploración global del marco (§5.1).
5. **K1 del 128a:** las sumas ponderadas se comparan en
   flotante (residuo ≤ 4,2·10⁻¹⁷); solo las sumas
   internas de Möbius son exactas en enteros (§5.2).
6. **La caza de control del 128b estaba submuestreada**
   (2242 de 26995 instancias). **Re-ejecutada completa
   (§6): las 26995 instancias de control y las 3210
   objetivo, sin ningún E_Rem > 0 y sin ningún ω = 3 en
   fibra alguna** — el veredicto del §3 del 128b
   sobrevive, ahora con cobertura del 100 % declarada.
   La composición sí era engañosa: la submuestra contenía
   660 de las 678 instancias con Rem (densidad aparente
   29 %, real 2,5 %).

Goldbach permanece abierto.

---

## 1. Corrección aritmética I: 149899 → 149891 (128b §1, Paso 3)

El doc 128b, al minimizar q₁·q₂·q₃³ sobre ternas con
q₂ > q₃^{3/2}, imprime para q₃ = 7 la cota «149899» con
(q₁, q₂, q₃) = (23, 19, 7). La cuenta exacta es

  23·19·7³ = 437·343 = **149891** [T, aritmética entera].

El 128b se equivoca en +8. La corrección **no afecta al
mínimo global**: la terna que manda sigue siendo
(17, 13, 5) con 17·13·5³ = 27625 < 149891, y la frontera
27625, el Lema 5 y el Teorema de signo extendido quedan
intactos. El error vive solo en esa línea del Paso 3 del
128b (no aparece en su §0 ni en la salida del script KA,
que calcula los mínimos por enumeración exacta).

---

## 2. Corrección aritmética II: 27625^{2/3} ≈ 914,24 → 913,83585 (128b §1)

Tras el Teorema de signo extendido, el 128b imprime
«z > 27625^{2/3} ≈ 914,24 — el primer primo posible es
z = 919». La cuenta correcta es

  27625^{2/3} = **913,83585** (913,835849…) [T].

El impreso 914,24 yerra en ≈ +0,40. La conclusión no
cambia: el primer primo > 913,83585 sigue siendo 919, y el
chequeo KA del propio 128b ya lo fijaba por aritmética
entera exacta (z³ > 27625² ⟺ z ≥ 919). El error vive solo
en ese decimal impreso del §1 del 128b.

---

## 3. La instancia abstracta (19, 1105, 524876): se retira «z > 998» (128b §2)

El 128b §2, al delimitar el alcance de su instancia de
nitidez, afirma que la capa «exigiría además u_r ∈ [1, 3/2),
i.e. z ≤ L/r < z^{3/2} con z > 998». La auditoría 128c
objeta que la desigualdad de capa presentada permite
z = 919 y que cualquier restricción adicional sobre ℒ_A
necesita demostración. **La objeción se sostiene** y la
afirmación se retira:

- De la propia desigualdad escrita en esa frase, con
  L/r = 27625 + 1/19, la condición que manda es
  z^{3/2} > 27625 + 1/19, i.e. z > 913,83585: el primer
  primo posible es **z = 919** [T]. La otra condición,
  z ≤ L/r, no restringe nada a esa escala.
- En ninguno de los docs 128a/128b se enuncia ni se
  demuestra restricción adicional alguna de ℒ_A que
  empuje el umbral a 998; el propio §2 del 128b declara lo
  contrario: que cerrar la zona exige «explotar la
  estructura concreta de ℒ_A», estructura no explotada
  aún. El «998» no tiene derivación en la serie.

**Estado corregido:** lo demostrado es que la zona
(EREM-SIGN′) es alcanzable en capa solo si **z ≥ 919**
(128b §1 y §4, que ya usaban 919 de forma consistente; el
«998» era un resto aislado del §2). Si la estructura
concreta de los marcos ℒ_A impone un umbral mayor, eso es
hoy [P], no un hecho disponible. La tesis del §2 no se
debilita: sigue demostrando que ninguna prueba de
(EREM-SIGN′) puede basarse solo en Nathanson + paridad;
simplemente su frontera de alcanzabilidad queda en 919,
como en el resto del doc.

---

## 4. Umbral antiguo en el 128a: 1331 → 27625 (corrección de registro)

El doc 128a conserva en dos pasajes el umbral del Lema 4
del doc 125b para el signo de E_Rem:

- §0: «con δ(r) = E_Rem(r) + M(r) − P(r) [T, doc 122a] y
  E_Rem ≤ 0 [T] para L/r ≤ 1331, hay que acotar…».
- §5, enunciado (NET-CUT): «(NET-LAYER) se sigue de
  (NET-CUT) en el rango E_Rem ≤ 0 [T, L/r ≤ 1331]».

Tras el doc 128b (Teorema de signo extendido [T]), el
umbral correcto en ambos pasajes es **L/r ≤ 27625**. La
corrección es de registro, no de fondo: el 128a usa el
rango solo como hipótesis disponible, y ampliarlo
refuerza — no altera — sus enunciados: (NET-CUT) implica
(NET-LAYER) en todo el rango donde E_Rem ≤ 0 es [T], hoy
L/r ≤ 27625. Queda registrado aquí; la integración en el
texto original del 128a es mantenimiento posterior.

---

## 5. Dos precisiones de presentación del 128a (registro)

**5.1. La cifra de z = 83 (0,0670) es sobre cuatro niveles
seleccionados.** En la tabla del §4 del 128a, la fila
z = 83 (max Snet/Q_c = 0,0670 en L = 6081) procede del
chequeo K3, que — como el propio 128a declara en su §4 y
en su §6 — computa para z = 83 **solo los niveles
capados**: el cap de 4 niveles cerca de u_L = 2, sin el
nivel grande z⁵//5 y sin exploración del resto de niveles
del marco. La cifra es, por tanto, un máximo sobre esos
cuatro niveles seleccionados, **no** una exploración
global de los niveles del marco a z = 83. La lectura del
§4 («el neto vale ≤ 0,093·Q_c en su peor nivel») debe
entenderse con ese alcance en la fila z = 83: apoyo [M]
sobre la selección, no cota explorada sobre el marco
completo a ese z. (Para z ≤ 71 la misma tabla usa el
marco capado + nivel grande, que es donde el doc 123b
localiza los máximos; la precisión aquí registrada es la
de la fila z = 83.)

**5.2. El chequeo K1 del 128a usa flotantes para las
sumas ponderadas.** La verificación de la Identidad C en
z = 37 (K1) compara dos acumulaciones de sumas ponderadas
Σ (M−P)/φ y ℬ(L) calculadas en **aritmética flotante** —
el propio 128a lo delata al reportar la comparación con
residuo |ℬ(L) − Snet| ≤ 4,2·10⁻¹⁷, distinto de cero —.
Lo que sí es exacto en K1 es la parte entera: las sumas
internas de Möbius Σ_{d′|n} μ(d′) sobre el retículo de
divisores se anulan **en enteros**, sin error. Salvedad
registrada: la identidad queda verificada a precisión de
máquina (≤ 4,2·10⁻¹⁷ en K1; ≤ 2,4·10⁻¹⁵ y ≤ 6,4·10⁻¹⁴ en
K0/K2/K3), no con aritmética racional exacta; ningún
veredicto del 128a depende de más precisión que esa.

---

## 6. La caza de control COMPLETA del 128b (re-ejecución sin submuestreo)

**El defecto.** El script del 128b, en su chequeo KC,
reducía la lista de control de cada nivel ANTES de
calcular Rem:

```python
if len(ctl) > 40:
    ctl = ctl[::len(ctl) // 40 + 1]
```

un submuestreo sistemático (paso fijo sobre la lista) que
dejó la región de control explorada solo en parte: la
auditoría 128c contó 26995 instancias de control
generadas no degeneradas frente a las 2242 efectivamente
chequeadas que reportó el 128b §3 (344+349+372+374+399+
404). La región objetivo (3210 instancias) sí era
completa. El §3 del 128b presentaba la caza sin declarar
el submuestreo en su titular: defecto de presentación y
de cobertura, del mismo tipo que el K3 del doc 125b.

**La re-ejecución.** `129b_caza_completa.py` reproduce la
generación del KC del 128b filtro a filtro (mismos marcos
A, z ∈ {127, 131, 137, 139, 149, 151}, mismos niveles de
la serie, mismos cortes de rebanada y de visibilidad) y
calcula Rem **exacto para el 100 % de los candidatos
generados en ambas regiones, sin ningún submuestreo**,
con la función `rem_exact` del propio script 128b.
Se reportan por región: candidatos generados (tras los
filtros de rebanada y visibilidad, antes del filtro de no
degeneración), instancias no degeneradas (|V̂⁽ʳ⁾| ≥ 2,
las que la serie cuenta como instancias), con Rem ≠ ∅,
E_Rem > 0, ω = 3 en fibra V̂⁽ʳ⁾ y en Rem, ω máximo en
Rem y formas de Rem realizadas. Como control de
fidelidad, la región objetivo debe reproducir exactamente
las cifras del 128b (3210 instancias, 887 con Rem).

**Resultados reales** (salida completa en
`salida_doc129b_local.txt`; tiempo total 5,6 s):

| región | generadas | chequeadas (no deg.) | con Rem ≠ ∅ | E_Rem > 0 | ω=3 en V̂ | ω=3 en Rem |
|---|---|---|---|---|---|---|
| objetivo (1331, z^{3/2}) | 3259 | **3210** | 887 | 0 | 0 | 0 |
| control (343, 1331] | 29337 | **26995** | 678 | 0 | 0 | 0 |

- **Fidelidad de la re-ejecución:** la región objetivo
  reproduce al dígito las cifras del 128b (3210
  instancias, 887 con Rem): la generación es la misma y
  la única diferencia es la supresión del submuestreo.
- **Cobertura:** control chequeado al **100 %** de las
  instancias generadas no degeneradas (26995 de 26995;
  la cifra de generadas de la auditoría 128c se confirma
  exacta). El 128b había chequeado 2242: el **8,3 %**.
  Por z, las chequeadas de control son 3144, 3551, 4164,
  4518, 5583, 6035 (z = 127…151).
- **El veredicto del §3 del 128b sobrevive íntegro:**
  ningún E_Rem > 0 en las 30205 instancias; ningún d′
  con ω = 3 en ninguna fibra V̂⁽ʳ⁾ de ninguna de las dos
  regiones; ω máximo en Rem = 2; peor E_Rem realizado
  = 0. Los elementos de Rem realizados son 35 (678 veces,
  todas en control), 55 (92) y 77 (884) (estos dos en la
  región objetivo): la unión {35, 55, 77} del 128b queda
  confirmada, ahora con su reparto por región.
- **La composición de la submuestra era engañosa:** de
  las 678 instancias de control con Rem ≠ ∅, **660
  estaban dentro de las 2242 chequeadas** por el 128b.
  La submuestra sugería una densidad de Rem en control
  del 29 % (660/2242); la real es 2,5 % (678/26995). El
  paso fijo sobre la lista en orden de generación DFS no
  muestrea uniformemente el espacio de instancias: otro
  motivo, medido, para la regla de la casa — generados
  vs chequeados siempre por separado, y ninguna muestra
  presentada como exhaustiva.

---

## 7. Estado final tras la errata

- Docs 128a/128b: teoremas intactos (la cancelación de
  Möbius y (NET-CUT) del 128a; el Lema 5, la frontera
  27625 y el signo extendido del 128b). Corregidos en
  este doc: dos decimales/productos impresos, el umbral
  de registro 1331 → 27625 en el 128a, el alcance de la
  cifra de z = 83, la salvedad de flotantes en K1, el
  «z > 998» retirado (queda z ≥ 919) y la cobertura de
  la caza, hoy completa y declarada.
- (EREM-SIGN′) sigue [P] con su zona delimitada:
  L/r > 27625, alcanzable solo con z ≥ 919.
- Inventario de (H2): sin cambios.

## 8. Reproducibilidad

`python3 129b_caza_completa.py | tee salida_doc129b_local.txt`
— solo stdlib; importa el script `128b_erem_sign.py` como
módulo y reutiliza sus funciones (`frame_levels`,
`sqfree_in_window`, `rem_exact`) sin modificarlas, con los
filtros de generación del KC copiados filtro a filtro y
**sin** la línea de submuestreo. PASS global con el
control de fidelidad sobre la región objetivo.
