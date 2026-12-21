# Los frentes de Muse en la escala común de paridad, y la variante C pre-registrada

**Procedencia.** Claude Code (Opus 5.5), 2026-12-21. Encargo de Dal: «Haz todo», que abarca:
- (a) poner en una misma escala la desigualdad de Muse, T1′ y H_½;
- (b) pre-registrar y ejecutar la variante C;
- (c) subir a Supabase los registros de las entradas (56) y (57).

**No se demuestra Goldbach.** Etiquetas:
- [T]: teorema o identidad;
- [E]: evidencia numérica;
- [P]: argumento plausible, no demostrado;
- [L-pend]: lema pendiente de verificar al detalle.

## (a) La escala común

### La escala

Es la de ESTADO (45): la familia ν_θ de Dualidad, con c = −θ.
- En ella, G(c) = (1 − c)·M, porque [U, U](θ) = 22,09 + θ y [U, U] = G + 21,09·M.
- c = 1 es el universo sin parejas de primos.
- «Tolera c ≤ x» significa que la hipótesis se cumple en ν_c para todo c ≤ x.

### Dónde cae el frente 1 de Muse [P]

El frente 1 es Σ T(n)T(N−n) ≥ −N𝔖(N)/6 sobre parejas ásperas.
- Según ESTADO (29), en el marco de Vaughan, R = I₁ − I₂ + II, la condición II ≥ −N𝔖/6 equivale a R ≥ N𝔖/6. Los términos I₁ e I₂ son de tipo I y no cambian en la familia.
- Como R(c) = (1 − c)·N𝔖, la condición se cumple si y solo si **c ≤ 5/6 ≈ 0,833**.
- La restricción del soporte a h ≤ ⌊42·log log log N⌋ factores no cambia la tolerancia, porque la equivalencia se conserva salvo o(N). Esa restricción viene de los docs 194–205, que no tengo en local [L-pend].

### Tabla actualizada

| hipótesis | tolera c ≤ | fracción de G que fuerza |
|---|---|---|
| H-A (Codex) | 0,840 | ≥ 0,16 |
| **Frente 1 de Muse (−N𝔖/6)** | **0,833** | **≥ 1/6** |
| (2) de Codex, con la cola rigurosa de (47) | 0,533 | ≥ 0,47 |
| H-B | 0,378 | ≥ 0,62 |
| H_½ (41) | 0,36 | ≥ 0,64 |
| T1′ (47–48) | 0,071 | ≥ 0,93 |
| T1 (18) | 0,0066 | ≥ 0,99 |
| Frente 2 tal como lo enuncia Muse (cancelación completa) | → 0 | → 1 |

### Lectura

1. **El frente 1 está pegado a H-A.** Pide exactamente su conclusión: es Goldbach cuantitativa con 1/6 de la constante de Hardy–Littlewood, escrita en la forma de Vaughan. Localiza el problema en un soporte delgado, pero no es un blanco más pequeño.

2. **Límite de la escala [P].** Una hipótesis suficiente nunca tolera más que su conclusión: si H implica G ≥ κ·M mediante pasos válidos en la familia, entonces tol(H) ≤ 1 − κ. Así que, en esta escala, la hipótesis «más débil» siempre es Goldbach misma, y no tiene sentido buscar algo más débil a lo largo de ella.

3. **Corrijo lo que dije a Dal hace un rato.** Sospeché que T1′ sería la más débil. **En esta escala es de las más exigentes:** tolera solo c ≤ 0,071. Su mérito es la forma, no el tamaño:
   - una sola suma de Liouville sobre N − p;
   - acotada por un solo lado;
   - es la forma que atacan los métodos bilineales.

   Comparada con el frente 2 de Muse (cancelación completa, tolerancia → 0), T1′ es una relajación: le basta con excluir c > 0,071.

4. **Conclusión.** Esta escala ordena las hipótesis por **cercanía a Goldbach**, no por facilidad de prueba. Elegir frente es elegir una **forma** a la que algún método pueda llegar:
   - el frente 1 tiene la forma de Goldbach misma;
   - T1′ tiene la forma de un problema de Chowla con desplazamiento N sobre primos;
   - H_½ además pide información de capas Ω.

## (b) La variante C, pre-registrada [E]

- Pre-registro: `notas/PREREG_20261221_puente_III_varianteC_claude_code.md` (sha256 212b8cbc…).
- Script: `numerico/puente_III_varianteC_prereg_claude_code.py`.
- Salidas: `numerico/resultados/20261221_puente_III_varianteC_prereg_claude_code.txt`.

| θ | N | P₀ celda áspera | celdas con a = 1 | λλ ≤ 4σ (control original) | máx \|Δ\|/cuenta, tipo I / unilateral |
|---|---|---|---|---|---|
| 0,25 | 10⁶ | 0,2603 | 2,1 % | 1,000 (0,139) | 0,0694 / 0,0506 |
| 0,25 | 10⁷ | 0,2369 | 1,4 % | 1,000 (0,052) | 0,0295 / 0,0316 |
| 0,30 | 10⁶ | 0,3512 | 35,8 % | 1,000 (0,048) | 0,0498 / 0,0786 |
| 0,30 | 10⁷ | 0,3330 | 29,2 % | 0,987 (0,043) | 0,0420 / 0,0486 |
| 0,35 | 10⁶ | 0,4630 | 61,9 % | 1,000 (0,182) | 0,0178 / 0,0140 |
| 0,35 | 10⁷ | 0,4531 | 58,3 % | 0,983 (0,083) | **0,0297 / 0,0230** |
| 0,38 | 10⁶ | 0,5550 | no construible | — | — |
| 0,38 | 10⁷ | 0,5387 | no construible | — | — |

**Predicciones:**
- **C1 se cumple.** La celda áspera es construible en θ = 0,25, 0,30 y 0,35. Su P₀ baja de 10⁶ a 10⁷ y queda por encima de los valores asintóticos (0,1983, 0,2860 y 0,3815).
- **C2 se cumple.** Σa = 0 en las 3386 y 24690 parejas de primos.
- **C3 se cumple.** La prueba λλ queda al nivel del ruido en al menos el 98 % de los casos, con módulos hasta N^θ (de 31 a 281). El control original queda entre el 4 % y el 18 %.
- **C4 se cumple en θ = 0,25 y 0,30** (las desviaciones bajan y los módulos medios dan 1,000). **Falla en θ = 0,35:** la desviación de los módulos pequeños **sube** de 1,8 % a 3,0 % en tipo I, y de 1,4 % a 2,3 % en unilateral. Las peores pruebas son (1, 3) y (3, 1).
- **θ = 0,38 no es construible a esta escala:** P₀ de la celda áspera es 0,55 y 0,54, y baja hacia 0,4507.

**Veredicto según la regla pre-registrada:**
- La variante C queda **respaldada en θ = 0,25 y 0,30**.
- **No queda respaldada en 0,35:** la desviación residual no decae.
- **El umbral asintótico 0,398 no recibe apoyo a esta escala.**
- Mi predicción global (respaldada hasta 0,35) **falló en 0,35**.

**Observación [E].** La fracción de pares en celdas con a = 1 crece mucho con θ: 2 %, 30 % y 60 %. La variante C depende cada vez de menos celdas para equilibrar la paridad. Esa es la explicación probable [P] de que la desviación de la masa de parejas de primos no se compense en θ = 0,35.

**Lo que queda en pie [P]:** la Chowla de reflexión con módulos hasta N^θ no basta para θ ≤ 0,30, con contramodelo respaldado numéricamente en el sentido o(cuenta). La franja (0,30; 1/2) queda abierta.

## (c) Supabase

Subidos los registros de (56) y (57) a `public.shared_memory`, solo con POST. El recibo local tiene 45 entradas, y las 45 están en la base con sha256 coincidente (comprobado con GET).
