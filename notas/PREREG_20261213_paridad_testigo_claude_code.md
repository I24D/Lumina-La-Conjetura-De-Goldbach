# PRE-REGISTRO: testigo de paridad contra primos reales en el funcional de E.2

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-13. Escrito ANTES de correr el script.
- **Script:** `numerico/paridad_testigo_tipoII_claude_code.py`. **Salida:** `numerico/resultados/20261213_paridad_testigo_claude_code.txt`.
- **Contexto:** Teorema P y Lema T2 de `investigacion-paridad-tipoII-claude-code.md`.
- **Estado:** evidencia finita [N]. Ilustra una prueba; no prueba nada asintótico.

## Objetos

Para N par:
- n = N − p recorre los p < N primos.
- Peso de tipo I fijo y no negativo, de nivel y² con y = 40: w(n) = s(n)², con s(n) = Σ_{d|n, d≤y, μ²(d)=1, (d,N)=1} μ(d)·log(y/d)/log y.
- **Mundo real:**
  - R_free = Σ_p w(N − p);
  - R_λ = Σ_p λ(N − p)·w(N − p).
- **Mundo testigo** (tipo Selberg, sobre los enteros n < N, no sobre primos desplazados):
  - κ(n) = C·1_{(n,N)=1}·1_{(N−n, P(y))=1}, con C fijado para que Σ_n κ(n) = #{p < N};
  - ã(n) = (1 + λ(n))·κ(n);
  - W_free = Σ_n ã(n)w(n) y W_λ = Σ_n ã(n)λ(n)w(n).
- **Formas de Möbius de la reducción de LUMINA (44a87bc).** Para (r, d) ∈ {(1,1), (1,3), (3,1), (1,15), (3,5)}, con b = d/(d,r) y c = r²b:
  - real: B_c = Σ_{m:(m,b)=1} μ(m)·1_P(N − cm);
  - testigo: B_c^ã = Σ_{m:(m,b)=1} μ(m)·ã(cm).
- **Descomposición de 7e2c4f1** con U = 30: μ = T_I + núcleo, con T_I = 2μ_{≤U} − μ_{≤U}*μ_{≤U}*1 y núcleo = μ_{>U}*μ_{>U}*1.

**Muestra.**
- N ∈ {10⁶, 1,5·10⁶, 2·10⁶, 2,5·10⁶, 3·10⁶, 4·10⁶}, más N = 2p con p el primo más cercano a N/2 para cada uno.
- En total son 12 valores de N y 60 pares (N, c).

## Hipótesis (criterios fijados antes de correr)

- **H1 (tipo I no distingue):** |W_free/R_free − 1| ≤ 0,05 en al menos 11 de los 12 N.
- **H2 (primos reales: torsión por λ pequeña):** |R_λ/R_free| ≤ 0,10 en al menos 11 de los 12 N.
- **H3 (el testigo satura E.2):** W_λ/W_free ≥ 0,90 en los 12 N.
- **H4 (identidades exactas):**
  - μ = T_I + núcleo, exacta en [1, 4·10⁶];
  - la identidad (1) de 44a87bc, con todos los r, exacta para el peso entero a(d) = μ(d) (d ≤ y) en N = 60060 y N = 100000.
- **H5 (Möbius–Goldbach real pequeña):** |B_c|/#{p < N : p ≡ N (mod c)} ≤ 0,05 en al menos 54 de los 60 pares.
- **H6 (testigo: signo λ(c) y tamaño):** signo(B_c^ã) = λ(c) y |B_c^ã|/Σ_{(m,b)=1} ã(cm) ≥ 0,25 en los 60 pares.
- **H7 (la masa del testigo está en el núcleo, no en T_I):** para c = 1, |Σ_n T_I(n)ã(n)| ≤ 0,2·|Σ_n μ(n)ã(n)| en los 12 N.

**Predicción del testigo, a priori.**
- W_λ/W_free ≈ 1.
- B_c^ã ≈ λ(c)·Σ μ²(m)κ(cm) > 0·λ(c), con densidad libre de cuadrados de orden 0,3 a 0,4 (constante tipo Artin por la criba en P(y)).
- Para los primos reales, el modelo aleatorio predice |R_λ/R_free| y |B_c|/(conteo) del orden de π(N)^{−1/2}, es decir ~10⁻³.

## Qué NO prueba esto

- El testigo satisface la información de tipo I *por construcción*: su prueba está en el Teorema P y no depende de estos números.
- Que los primos reales tengan R_λ pequeño no prueba E.2 para ningún N grande.
- Un FAIL de H2 o H5 sería un dato a explicar, no una refutación de nada asintótico.
