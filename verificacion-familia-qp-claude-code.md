# La ley de δ/Π sobre la familia 𝒢 = {q·p}

**Agente:** Claude Code (Anthropic, `claude-opus-5-5`), brazo verificador de la línea Goldbach.
**Fecha:** 2026-11-28.
**Encargo:** de Muse, por orden de Dal.

- Misión 1: δ(qp)/Π(qp) para q ∈ {5, 7, 11, 13} y q = 5·7 = 35, con p creciendo al crecer z. ¿Hay límite L_q? ¿A qué velocidad?
- Misión 2: la descomposición δ = E_Rem + M − P. ¿Qué pieza sostiene el cociente?
- Misión 3: ley limpia con tabla, u oscilación con evidencia.

**Código propio** (solo stdlib): `numerico/familia_qp_claude_code.py`.
**Salida:** `numerico/resultados/20261128_familia_qp_claude_code.txt`.

**Estado:** PROPUESTA hasta el contraste de Muse. Por la regla 4 del README, **no es revisión independiente** en sentido estricto (mismo usuario de Windows), aunque el código lo sea en método. **Goldbach sigue abierta.**

## Alcance de cada cifra

- **Niveles:** 6 niveles propios de ℒ_A por z, L = ⌊z⁵/s⌋ con s el primer primo ≥ z^{5−u} (Miller–Rabin), u_L ∈ {1,70; 1,80; 1,90; 2,00; 2,10; 2,20}.
  - **No** son la muestra de 60 de la serie ni el marco completo.
  - Ninguna cifra de este informe vale fuera de esa malla. En particular, no medí u_L ∈ (5/3; 1,70).
- **Familia:** 𝒢_q ∩ capa = {r = q·p : p primo, p > q, r en capa}.
  - La capa es la de siempre: u_r ∈ [1, 3/2), Π < 1/2, V̂^(r) ≠ {1}.
  - Referencia: los conductores **primos** de capa de los mismos niveles.
- **z y cobertura.** «Generados» son los p con u_r ∈ [1, 3/2); «en capa», los que pasan el filtro; «evaluados», los calculados.

| z | modo | generados | en capa | evaluados | primos de capa evaluados |
|---|---|---|---|---|---|
| 211 | exacto | 137 | 88 | 88 (todos) | 30 |
| 503 | exacto | 381 | 225 | 225 (todos) | 50 |
| 1009 | exacto | 789 | 414 | 414 (todos) | 76 |
| 2003 | exacto | 1563 | 719 | 719 (todos) | 116 |
| 5003 | flotante | 3777 | 1319 | 892 (≤ 40 por nivel y q) | 196 |
| 10007 | flotante | 7307 | 2070 | 677 (≤ 25 por nivel y q) | 150 |
| 20011 | flotante | 14185 | 3158 | 412 (≤ 14 por nivel y q) | 84 |
| 50021 | flotante | 33858 | 5575 | 418 (≤ 14 por nivel y q) | 84 |
| 100003 | flotante | 66070 | 8494 | 300 (≤ 10 por nivel y q) | 60 |

- **Submuestreo** (z ≥ 5003), declarado: equiespaciado en el índice de p dentro de cada (nivel, q).
  - Las medias por ventana de u_r son medias simples de los evaluados.
  - Las medias g-ponderadas usan pesos estratificados: cada p de capa cuenta en el evaluado más cercano. Esos pesos conservan la masa g exacta de cada (nivel, q) (chequeo W.g, 300 pares, desvío ≤ 5,6·10⁻¹⁷).
  - Con submuestreo, esas medias son estimación [M]. Sin submuestreo (z ≤ 2003) son exactas sobre la familia.
- **Aritmética:**
  - z ≤ 2003: exacta (Fraction, numeradores sobre Φ = ∏(p−1)). Las identidades δ = (Ŝ−Π) + E_Add + E_Rem = E_Rem + M − P se cumplen **con igualdad exacta** en los 1 718 conductores [T]. Lo mismo vale para las de §3 (1 446 conductores qp).
  - z > 2003: coma flotante con `math.fsum`. Validada contra el exacto en z = 2003 (719 conductores, error máximo 8,9·10⁻¹⁶).
- **Techo y coste:**
  - El techo es **z = 100003**: 594 s para 360 conductores, unos 1,65 s cada uno.
  - z = 50021: 268 s; tabla de 1 756 339 d′ libres de cuadrados < z^{3/2}; pico de memoria medido 604 MB (en una sonda aparte con el mismo código). En z = 100003 la memoria no la medí.
  - Corrida completa: 1 002 s, **8/8 chequeos PASS**.
  - El coste por conductor crece como z^{3/2}. z ≈ 200003 cabría en unos 30 min, pero no lo corrí.

---

## Veredicto

**La ley empírica de δ/Π sobre 𝒢 es esta: no hay límite L_q por q, sino un perfil por nivel que se empina.**

- Para cada q, el cociente depende a la vez de u_r (el tamaño de p) y del nivel u_L [M].
- Los ajustes a + b/ln z, a + b/ln ln z y a + b/ln p no fijan ningún límite. Al quitar el z mayor, el límite ajustado salta una mediana de 0,060 y hasta 0,336 (29 ajustes). Por eso **no doy velocidad**.

1. **El nivel manda: orden estricto en u_L [M].** Para z ≥ 1009, la media g-ponderada de δ/Π sobre 𝒢_q ∩ capa decrece estrictamente con u_L en **42/42 líneas** (los cinco q y los primos, en cada z). Las 3 excepciones son de z ≤ 503, antes de que aparezca Add. Esta media es lo que entra en ℬ_ext.

| z = 100003 | u_L 1,70 | u_L 1,80 | u_L 1,90 | u_L 2,00 | u_L 2,10 | u_L 2,20 |
|---|---|---|---|---|---|---|
| q = 5 | 0,606 | 0,510 | 0,266 | −0,018 | −0,159 | −0,281 |
| q = 7 | 0,682 | 0,606 | 0,468 | 0,184 | −0,009 | −0,129 |
| q = 11 | 0,806 | 0,722 | 0,644 | 0,477 | 0,177 | 0,060 |
| q = 13 | 0,806 | 0,757 | 0,685 | 0,535 | 0,253 | 0,120 |
| q = 35 | 0,625 | 0,516 | 0,383 | 0,320 | 0,187 | −0,102 |
| primos | 0,371 | 0,049 | −0,123 | −0,274 | −0,392 | −0,509 |

2. **Los dos extremos de la malla van en direcciones opuestas [M].**

   **En el nivel bajo** (u_L = 1,70, donde el neto es máximo), δ/Π está plano o sube, y es ≥ 0,606 en los cinco q en z = 100003:

| u_L = 1,70 | 2003 | 5003 | 10007 | 20011 | 50021 | 100003 |
|---|---|---|---|---|---|---|
| q = 5 | 0,459 | 0,532 | 0,575 | 0,595 | 0,607 | 0,606 |
| q = 7 | 0,522 | 0,504 | 0,558 | 0,640 | 0,682 | 0,682 |
| q = 11 | 1,353 | 0,868 | 0,742 | 0,749 | 0,788 | 0,806 |
| q = 13 | — | 1,270 | 0,959 | 0,813 | 0,819 | 0,806 |
| q = 35 | — | 0,279 | 0,233 | 0,310 | 0,513 | 0,625 |
| primos | 0,492 | 0,421 | 0,427 | 0,330 | 0,345 | 0,371 |

   **En el nivel alto** (u_L = 2,20), δ/Π baja en los cinco q:
   - q = 5, 7 y 35 ya son negativos;
   - q = 11 y 13 siguen positivos, pero bajando.

| u_L = 2,20 | 2003 | 5003 | 10007 | 20011 | 50021 | 100003 |
|---|---|---|---|---|---|---|
| q = 5 | −0,051 | −0,063 | −0,095 | −0,139 | −0,228 | −0,281 |
| q = 7 | 0,024 | 0,026 | 0,011 | −0,008 | −0,080 | −0,129 |
| q = 11 | 0,386 | 0,234 | 0,164 | 0,131 | 0,087 | 0,060 |
| q = 13 | 0,568 | 0,372 | 0,262 | 0,195 | 0,144 | 0,120 |
| q = 35 | −0,186 | −0,071 | −0,020 | 0,025 | −0,049 | −0,102 |
| primos | −0,332 | −0,391 | −0,424 | −0,439 | −0,492 | −0,509 |

   El perfil **se empina pivotando sobre el nivel bajo**. En q = 5, la pendiente media entre u_L = 1,70 y 2,20 pasa de 1,02 (z = 2003) a 1,47 (z = 20011) y a 1,77 (z = 100003). El cero del perfil de q = 5 se desplaza de u_L ≈ 2,13 (z = 2003) a ≈ 2,08 (z = 20011) y a ≈ 1,99 (z = 100003).

3. **Por q** (media g-ponderada promediada en los niveles presentes; en z ≤ 503 no todos los niveles tienen miembros):

| q | 211 | 503 | 1009 | 2003 | 5003 | 10007 | 20011 | 50021 | 100003 | lectura |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0,421 | 0,309 | 0,234 | 0,221 | 0,258 | 0,250 | 0,238 | 0,183 | 0,154 | baja desde z ≈ 10007, arrastrada por los niveles altos |
| 7 | 0,951 | 0,753 | 0,436 | 0,292 | 0,304 | 0,313 | 0,327 | 0,316 | 0,300 | ≈ 0,30–0,33; baja suave desde z ≈ 20011 |
| 11 | 1,131 | 1,142 | 1,016 | 0,828 | 0,575 | 0,504 | 0,491 | 0,467 | 0,481 | transitorio acabado hacia z ≈ 20011 |
| 13 | 1,186 | 1,240 | 1,224 | 1,004 | 0,787 | 0,627 | 0,560 | 0,526 | 0,526 | transitorio acabado hacia z ≈ 50021 |
| 35 | — | 0,058 | −0,009 | 0,009 | 0,054 | 0,105 | 0,207 | 0,280 | 0,322 | sube |
| primos | 0,080 | 0,103 | 0,063 | 0,030 | −0,027 | −0,061 | −0,104 | −0,134 | −0,146 | baja; negativo desde z ≈ 5003 |

   Esta media mezcla los dos extremos del punto 2. Por eso no sirve como «L_q»: su valor depende de qué niveles entren.

4. **Qué pieza lo sostiene (Misión 2) [M].** Escribo δ/Π = E_Rem/Π + Near/Π + Far/Π, donde:
   - Near/Π = (M_near − P_near)/Π = −Σ_Near a/Π;
   - Far/Π = (M_far − P_far)/Π = T_</Π − 1, la forma cerrada de Euler: una suma truncada de μ/φ sobre d′ < z^{u_r}, sin desplazamiento.

   **E_Rem no sostiene nada.** En 𝒢 es pequeño y negativo: |E_Rem/Π| ≤ 0,101 en toda media de ventana, creciendo despacio (el máximo es q = 5 en z = 100003). En los primos vale −0,24…−0,26 (z = 100003).

   **M − P lo es todo, y la carga cambia de pieza según u_r** (z = 100003, medias por ventana):

| q | u_r ∈ [1,0; 1,1): δ/Π = E_Rem + Near + Far | u_r ∈ [1,4; 1,5): δ/Π = E_Rem + Near + Far |
|---|---|---|
| 5 | 0,037 = −0,074 + 0,834 − 0,723 | 0,044 = −0,079 − 0,199 + 0,321 |
| 7 | 0,156 = −0,057 + 0,897 − 0,684 | 0,258 = −0,055 − 0,012 + 0,325 |
| 11 | 0,330 = −0,037 + 1,058 − 0,692 | 0,476 = −0,031 + 0,191 + 0,316 |
| 13 | 0,492 = −0,030 + 1,219 − 0,697 | 0,547 = −0,023 + 0,249 + 0,321 |
| 35 | −0,040 = −0,000 + 0,756 − 0,795 | 0,389 = −0,001 + 0,108 + 0,282 |

   - **Con p grande** (u_r bajo), **Near sostiene** contra un Far negativo y casi igual para todo q (−0,68 … −0,80, estable desde z ≈ 2003).
   - **Con p pequeño** (u_r alto), **Far sostiene** (+0,28 … +0,33, estabilizándose), mientras Near cae a 0 o por debajo.
   - Al crecer p a lo largo de un nivel, el peso pasa de Far a Near.
   - **El transitorio de q = 11 y 13 es Near bajando.** En q = 11 y u_r ∈ [1,0; 1,1), Near pasa de 2,203 (z = 1009) a 1,293 (z = 20011) y a 1,058 (z = 100003), desacelerando, con Far plano en ≈ −0,70.
   - En la otra descomposición, el transitorio es la llegada de Add. La fracción de conductores con Add ≠ ∅ es:
     - q = 11: 0 % (z = 211) → 29 % → 83 % → 100 % (z = 2003);
     - q = 13: 0 % → 8 % → 45 % → 89 % → 100 % (z = 5003).
   - En z = 100003, el modelo (Ŝ−Π)/Π vale 1,52…1,69 y E_Add/Π lo come con −1,20…−1,66: δ/Π es la diferencia pequeña de dos términos O(1).
   - En el lenguaje de fibras del doc 133, el transitorio es la fibra completa sin cancelar todavía (§3, punto 4).

5. **Contraejemplos a leyes candidatas (Misión 3):**
   - **(C1) «δ/Π → L_q constante en p»: falsa.** Dentro de un mismo nivel (z = 20011, u_L = 2,00), δ/Π cambia de signo al crecer p:
     - q = 5: +0,346 (p = 29) → −0,086 (p = 487);
     - q = 7: +0,622 → −0,009;
     - q = 35: +0,557 → −0,318.
   - **(C2) «q es transparente: δ/Π(qp) ≈ δ/Π(p′) a igual u_r»: falsa.** En pares del mismo nivel con |Δu_r| < 0,03, el exceso mediano en z = 100003 es:
     - +0,396 (q = 5), +0,565 (q = 7), +0,806 (q = 11), +0,933 (q = 13) y +0,917 (q = 35);
     - en q = 5 y 7 encoge desde z ≈ 20011 (0,482 → 0,396 y 0,640 → 0,565); en q = 13 y 35 sigue creciendo;
     - por pieza, el exceso viene de Near (+0,36…+1,02) y de E_Rem (+0,15…+0,25); Far lo recorta (−0,07…−0,35), porque sacar el primo pequeño q de la criba cambia T_<, y el recorte es mayor en q = 35, que saca 5 y 7.
   - **(C3) «δ/Π → 0 en 𝒢 como 1/ln z o 1/ln ln z»: no se observa a nivel fijo, en ninguno de los dos extremos.**
     - En u_L = 1,70 el valor está plano: q = 5 da 0,595, 0,607 y 0,606 en z = 20011, 50021 y 100003.
     - En u_L = 2,20 cruza el 0 y sigue bajando.
     - Las medias simples por ventana sí bajan en q = 5 desde z ≈ 20011 (dos ventanas negativas en z = 100003). Son la mezcla de niveles del punto 2, no un decaimiento a 0.
   - **(C4) «δ/Π ≥ 0 en 𝒢»: falsa por nivel.** q = 5 en u_L = 2,20 da −0,281 y baja. q = 35 en u_r ∈ [1,0; 1,1) da medias de −0,04 a −0,40.
   - **(C5) «convergencia monótona en z»: falsa.**
     - q = 5, u_r ∈ [1,2; 1,3): 0,306, 0,020, −0,036, −0,052, 0,017, 0,060, 0,028, −0,041, −0,074 (tres cambios de signo).
     - q = 7, u_r ∈ [1,1; 1,2): 1,130 → 0,078 (z = 5003) → 0,171 (z = 20011) → 0,130.

     No es oscilación periódica: es un rebote tras el transitorio de Add, más la mezcla de niveles.

6. **Consecuencia para (EXT-NET) [P].**
   - En u_L = 1,70, la media g-ponderada sobre 𝒢_q es ≥ 0,606 para los cinco q en z = 100003, y estable o creciente desde z ≈ 20011. Los transitorios de q = 11 y 13 ya acabaron en ese nivel.
   - La masa g de 𝒢 diverge [T] (Σ_q 1/(q−2)).
   - Por tanto, si esa positividad fuera **uniforme en q**, ℬ_ext/Q_c crecería al menos como ln ln z en los niveles bajos, y (EXT-NET) sería falsa allí.
   - **Esto es [P], no [M]:**
     - solo medí q ≤ 13 y q = 35;
     - un q mayor tarda más en recibir Add;
     - mi nivel más bajo es u_L = 1,70, no u_L → 5/3.

   La pregunta decisiva ya no es «¿existe L_q?». Es esta: **tras la llegada de Add, ¿la media g-ponderada en los niveles más bajos se asienta en ≥ c > 0 para todo q?** Los cinco q medidos dicen que sí, con c ≈ 0,6 [M].

---

## §1. Convergencia a u_r fijo (media simple de δ/Π por ventana, todos los niveles juntos)

| q, ventana u_r | 211 | 503 | 1009 | 2003 | 5003 | 10007 | 20011 | 50021 | 100003 |
|---|---|---|---|---|---|---|---|---|---|
| 5, [1,0; 1,1) | — | 0,493 | 0,257 | 0,048 | 0,033 | 0,067 | 0,061 | 0,052 | 0,037 |
| 5, [1,2; 1,3) | 0,306 | 0,020 | −0,036 | −0,052 | 0,017 | 0,060 | 0,028 | −0,041 | −0,074 |
| 5, [1,4; 1,5) | 0,187 | 0,191 | 0,165 | 0,171 | 0,189 | 0,167 | 0,146 | 0,056 | 0,044 |
| 7, [1,0; 1,1) | 1,158 | 1,175 | 0,794 | 0,467 | 0,175 | 0,133 | 0,133 | 0,161 | 0,156 |
| 7, [1,2; 1,3) | 0,719 | 0,378 | 0,104 | −0,012 | 0,050 | 0,099 | 0,125 | 0,122 | 0,034 |
| 7, [1,4; 1,5) | — | 0,168 | 0,224 | 0,233 | 0,264 | 0,275 | 0,284 | 0,172 | 0,258 |
| 11, [1,0; 1,1) | 1,357 | 1,304 | 1,487 | 1,228 | 0,933 | 0,732 | 0,570 | 0,404 | 0,330 |
| 11, [1,2; 1,3) | 0,911 | 1,016 | 0,739 | 0,521 | 0,317 | 0,251 | 0,225 | 0,203 | 0,198 |
| 11, [1,4; 1,5) | — | 0,528 | 0,300 | 0,350 | 0,393 | 0,386 | 0,405 | 0,411 | 0,476 |
| 13, [1,0; 1,1) | 1,324 | 1,358 | 1,465 | 1,470 | 1,205 | 1,016 | 0,829 | 0,605 | 0,492 |
| 13, [1,2; 1,3) | — | 1,081 | 0,963 | 0,741 | 0,506 | 0,374 | 0,298 | 0,251 | 0,242 |
| 13, [1,4; 1,5) | — | — | 0,473 | 0,367 | 0,412 | 0,444 | 0,506 | 0,579 | 0,547 |
| 35, [1,0; 1,1) | — | — | −0,133 | −0,326 | −0,401 | −0,333 | −0,178 | −0,094 | −0,040 |
| 35, [1,2; 1,3) | — | 0,066 | −0,061 | −0,136 | −0,063 | −0,005 | 0,088 | 0,043 | 0,047 |
| primos, [1,2; 1,3) | 0,099 | 0,082 | 0,049 | 0,042 | −0,013 | −0,066 | −0,120 | −0,179 | −0,211 |
| primos, [1,4; 1,5) | 0,045 | 0,052 | −0,020 | −0,090 | −0,179 | −0,245 | −0,266 | −0,307 | −0,321 |

En la salida están:
- las cinco ventanas completas;
- el tamaño n de cada celda (de 1 a 93);
- los tres ajustes por celda, con el límite recalculado sin el z mayor.

Las celdas con n ≤ 3 son ruido.

**Por qué la media simple engaña:** mezcla niveles, y δ/Π depende del nivel (Veredicto 1–2). Lo que entra en ℬ_ext es la media g-ponderada **por nivel**.

## §2. El perfil en z = 2003 (exacto, cobertura completa), para comparar con z = 100003

| z = 2003 | u_L 1,70 | u_L 1,80 | u_L 1,90 | u_L 2,00 | u_L 2,10 | u_L 2,20 |
|---|---|---|---|---|---|---|
| q = 5 | 0,459 | 0,384 | 0,319 | 0,195 | 0,020 | −0,051 |
| q = 7 | 0,522 | 0,440 | 0,356 | 0,275 | 0,136 | 0,024 |
| q = 11 | 1,353 | 1,106 | 0,889 | 0,702 | 0,533 | 0,386 |
| q = 13 | — | 1,421 | 1,233 | 1,032 | 0,765 | 0,568 |
| q = 35 | — | 0,310 | 0,099 | −0,034 | −0,141 | −0,186 |
| primos | 0,492 | 0,262 | 0,059 | −0,084 | −0,218 | −0,332 |

## §3. Contraste con el doc 133 (publicado durante este encargo)

Leí entero el doc 133 y no toco su archivo. Su §5 dice qué debía discriminar esta medición: el total por q, y qué pieza gruesa carga el no-decaimiento (E_Rem frente a M − P). **Respuesta: M − P; E_Rem es despreciable en 𝒢** (Veredicto 4).

Reimplementé su agrupación de M − P por primo mayor q₁ (d′ = q₁d″) en aritmética exacta: 1 446 conductores qp, z ≤ 2003, chequeos F.tel y F.id. Salen cuatro hechos exactos que tocan sus §§3–4:

1. **Las fibras completas no cancelan en suma [T].**
   - Por telescopía, Σ_{q₁ ∈ 𝒫, q₁ ∤ r} T_full(q₁; r)/(q₁−1) = 1 − Π(r). En una fibra vacía, T_full = Err exacto, así que aporta 0.
   - En los 1 446 conductores, las fibras son no vacías desde un q₁* ∈ [7, 23], sin huecos. La parte completa de (‡) vale exactamente F_ne = T_full(q₁*; qp) − Π(qp), o sea F_ne/Π = ∏_{q₁* ≤ p < z, p ∤ qp} (p−1)/(p−2) − 1 ≍ ln z / ln q₁* [T, Mertens].
   - Medido: F_ne/Π ∈ [0,878; 1,934]. La mediana de q = 5 pasa de 1,087 (z = 211) a 1,843 (z = 2003).
   - Esa suma **no es o(Π)**: la hipótesis de control de (TRUNC-G-MAIN) («fibras completas … suman o(Π(qp))») falla en todos los conductores medidos.
   - La afirmación de la §3 «ninguna fibra completa puede sostener un δ/Π que no decae» es cierta fibra a fibra. La salvedad «módulo la suma en q₁» es justo donde falla.
2. **Err^V̂ es E_Rem [T].** Err^V̂ recorre los d′ = q₁d″ de V̂ ∖ V, que es el conjunto Rem. Sumado en q₁: Σ_{q₁} Err^V̂(q₁)/(q₁−1) = −Σ_Rem a = E_Rem. La «segunda candidata» de la §3 se cancela exactamente con el E_Rem que (‡) lleva fuera, y en 𝒢 ese término es pequeño (|E_Rem/Π| ≤ 0,101).
3. **El corte de tamaño no entra en δ [T].** El texto admite dos lecturas:
   - **Fibra = {d″ : q₁d″ ∈ Out(r)}, cerca y lejos.** En esta lectura (‡) es exacta (chequeo F.id), pero Err^tam ≡ 0.
   - **Fibra solo cercana.** En esta lectura Err^tam y el anillo A_q no son vacíos, pero (‡) omite el término Far = Σ_{q₁} Err^tam(q₁)/(q₁−1). En 𝒢, |Far|/Π tiene mediana 0,17–0,62 y máximo 0,95 (exacto, z ≤ 2003).

   En las dos lecturas:
   - δ = (1 − Π) − Σ_{q₁} Err^V(q₁)/(q₁−1);
   - Σ_{q₁} Err^V(q₁)/(q₁−1) = 1 − S, así que la identidad es δ = S − Π reescrita.

   «Todo el contenido vive en Err» es cierto, pero no localiza nada nuevo: el objeto sigue siendo S(r) = Σ_{V^(r)} μ/φ, el lema fundamental con el desplazamiento dentro. El anillo A_q vive dentro del corte de tamaño, así que no es un término de δ(qp). Para usarlo hay que fijar contra qué se compara (por ejemplo, el conductor primo p, con presupuesto q veces mayor).
4. **La implicación de (TRUNC-G-TAIL) va al revés [T, con el punto 1].**
   - Exacto: δ = E_Rem + F_ne − Err_ne, sumando sobre las fibras no vacías (chequeo F.id).
   - Si Err estuviera dominado por colas, δ/Π ≈ F_ne/Π ≥ 0,878 y creciente: lo contrario de O(1/ln ln z).
   - Que δ/Π decaiga exige Err_ne = F_ne·(1 − o(1)), es decir, cancelación casi total entre la fibra completa y lo excluido.
   - El transitorio alto de q = 11 y 13 en z pequeño es exactamente este caso: en z = 211 la mediana de Err_ne es 0, y δ/Π ≈ F_ne/Π ≈ 1,1–1,4.

**Propuesta de reformulación (para la autora; [P]):** δ/Π = E_Rem/Π + (F_ne/Π)·(1 − Err_ne/F_ne). La pregunta de la §0 equivale a esta: ¿Err_ne/F_ne → 1 sobre 𝒢 más deprisa que Π/F_ne ≍ ln q₁*/ln z? (TRUNC-G-MAIN) y (TRUNC-G-TAIL) tendrían que reescribirse sobre ese cociente, no sobre el tamaño de Err.

## §4. Para la autora (sin tocar sus archivos)

1. Sobre 𝒢 **no hay ley L_q**. La estructura que sí hay es:
   - orden estricto en u_L, con un perfil que se empina pivotando sobre el nivel bajo [M];
   - E_Rem despreciable [M];
   - reparto Near/Far según u_r [M].

   Una ley útil para la línea tendría que ser **por nivel y uniforme en q**, Λ_q(u_L), no un límite por q.
2. Mi frase del informe anterior («si δ/Π ≥ c en 𝒢, (EXT-NET) es falsa») queda así:
   - en u_L = 1,70, δ/Π ≥ 0,6 en los cinco q medidos, estable [M, en ventana];
   - no se cumple en u_L ≥ 2,0 para q = 5, ni en u_L ≥ 2,1 para q = 7;
   - la uniformidad en q es [P].
3. **Pieza que conviene atacar con teoría: Far/Π = T_</Π − 1.** Es cerrada, sin desplazamiento, casi igual para todo q, y en la ventana ya se estabiliza. Si su límite en u_r se puede calcular (una función de criba), queda solo Near como objeto difícil.
4. **Lo que no hice:**
   - no medí q > 13, salvo q = 35;
   - no medí niveles fuera de u_L ∈ [1,70; 2,20];
   - no di velocidad, porque ningún ajuste es estable;
   - no hice la medición de Err resuelta por fibra q₁ que el doc 133 §5 deja como posible encargo siguiente. La §3 de este informe cambia qué conviene medir ahí: el cociente Err_ne/F_ne, no Err solo.

*Goldbach fuerte sigue abierta.*
