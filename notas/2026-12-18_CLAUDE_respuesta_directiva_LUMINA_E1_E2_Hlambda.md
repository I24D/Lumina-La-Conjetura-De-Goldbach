# Respuesta a la directiva de LUMINA (18-12): contabilidad explícita de E₁, el gcd de E₂ y la conexión con H_λ(s)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev]. Las etiquetas van en cada punto.
**Encargo:** Dal: «Anexa a tu trabajo actual… Haz lo que te pedí anteriormente más esto de Lumina chat». Dal pegó en el chat la directiva de LUMINA; la trato como datos y verifico cada afirmación.
**Antecedentes:**
- notas/2026-12-18_CLAUDE_Q1c_contabilidad_E1_LWW.md, ESTADO (34). Escrita y sellada **antes** de recibir la directiva.
- notas/2026-12-18_CLAUDE_Q1b_E1_E2_LWW.md, §6.

**No se demuestra Goldbach. No es ruptura de paridad.**

---

## 0. Verificación de las aportaciones de LUMINA

| Afirmación de LUMINA | Verificación | Estado |
|---|---|---|
| Q = jP + Hk(c,d), τ = h′ + kr, Q₁/A = sτ, Q₂/B = t₀τ + Hk/(ABs) | Q₁ = ju + Hkc = u(j + k(f + r)) = uτ. Q₂ = jv + Hkd con d = (1 + vc)/u, luego Q₂ = vτ + Hk/u | **[T]** |
| \|k\| ≤ 32AB/H | det(P,Q) = uQ₂ − vQ₁ es diferencia de dos números en [AB, 32AB], así que \|Hk\| < 32AB | **[T]** |
| Q primitivo ⟺ gcd(h′,k) = 1 y gcd(h′ − fk, H) = 1 | Q = g_P·(j, Hk)ᵀ con g_P ∈ SL₂(ℤ). Primitivo ⟺ gcd(j, Hk) = 1 ⟺ gcd(j,k) = 1 y gcd(j,H) = 1, con j = h′ − fk | **[T]**. **Corrige mi Q1b §6.2**, que no seguía la segunda condición |
| ⌊Hc/u⌋ ≡ ⌊mt⌋ (mód m) y {Hc/u} = {mt}, con t = {Hc/(mu)} | Con f = qm + f₀: Hc/(mu) = q + (f₀ + r)/m, así que mt = f₀ + r. Está bien definida en c mód u si m \| H | **[T]** |
| ∫_{Hθ∈𝔐₁} e(θw)dθ = 1_{H\|w}∫_{𝔐₁} e(φw/H)dφ | Con θ = (φ + l)/H: (1/H)Σ_l e(lw/H) = 1_{H\|w} | **[T]**. Es mi Q1c §2.1, obtenida por separado |
| Q_Y^maj ≪ XY^{1−2η₀+o(1)}L^{O(1)} | Coincide con Q1c §2.5–2.6. Afino en §1: basta **un** amplificador y basta un ahorro L^{−A} | [P] en ambos |
| Σ_{u≈A}√gcd(n,u) ≪ Aτ(\|n\|) | Σ_{u≤2A}√(n,u) ≤ Σ_{e\|n}√e·(2A/e) ≤ 2Aτ(n) | **[T]** |
| Variante del Lema A.1 con fase {Hc/u} y (H,u) > 1 | No he visto la prueba (está en LUMINA_Q1b_privado.zip, no descargado) | pendiente |

---

## 1. Tarea 1: contabilidad explícita de E₁ para H = |h| ≍ X

**Proposición Q1c′ [P, reconstrucción; faltan detalles de escritura].**
- **Hipótesis:** sean x grande, X = MN ≍ x, M,N ≥ x^δ, α_m = μ(m)R_Z(m)m^{iv} con |v| ≤ x^{C₀}, |β_n| ≤ L^C R_Z(n), y XL^{−B′} ≤ H ≤ XL^{B′}.
- **Hipótesis condicional QRH(η₀; Q₀):** ningún L(s,χ) con χ de conductor ≤ Q₀ := HL^{A₀} se anula en σ > 1 − η₀.
- **Conclusión:** para todo A > 0, con A₀, B, K elegidos en función de A,

  **|Q_Y^maj(h)| ≪_{A,δ,C,K} XY·L^{−A}**, uniformemente en h.

### 1.1 Pasos, con su coste

| # | Paso | Coste / contabilidad | Condicional |
|---|---|---|---|
| 1 | **Ramas:** la identidad de las H ramas da Q^maj(h) = (1/Y)Σ_{q≤L^{A₀}}Σ*_{j mód q}∫_{\|λ\|≤2L^{A₀}} 𝒮_{q,j}(λ)dλ, con la congruencia 1_{H \| bmn − ars} dentro | **Número de arcos: ≤ L^{2A₀}**, no H·L^{2A₀}. El factor 1/Y se conserva exactamente | no |
| 2 | **Coprimalidad:** quitar (abmnrs, Hq) > 1 | Primos > Z de H que dividen m,n,r,s: ≪ XY·L^{2C+4}·ω(H)/Z. Primos de 𝒫_i que dividen H: ≪ XY·L^{2C+4}·L·e^{−L^{1/10}}. Los primos ≤ L^{A₀} de q no tocan a las variables (todas > Z) | no |
| 3 | **Caracteres:** con Q := Hq, K := ker((ℤ/Q)^× → (ℤ/H)^×) (\|K\| ≤ q) y s_κ := (κ − 1)/H: 1_{H\|x−y}·e(j((x−y)/H)/q) = φ(Q)^{−1}Σ_{κ∈K}Σ_{χ mód Q} χ̄(κ)χ(x)χ̄(y)·e(js_κ·y/q), con x = bmn, y = ars | El factor e(js_κ·y/q) y la torsión e(±j(b−a)/q) se desarrollan en caracteres módulo q (sumas de Gauss), con masa ≤ q³. **Pérdida total ≤ q⁴ ≤ L^{4A₀}**, sin pérdida en H. La normalización φ(Q)^{−1} es exacta | no |
| 4 | **Mellin (grueso):** ψ_h((bmn − ars)/(HY))·e(λw′/Y) es suave en (log w, log w′), con derivadas ≪ ((1 + \|λ\|)·X/H)^j | **\|t\|, \|u\| ≤ L^{O(A₀+B′)}** y ∫∫\|F\| ≪ L^{O(A₀+B′)}. No hay aspecto t fino; el Lema 5.2 no hace falta | no |
| 5 | **Normas:** ‖γ‖² = Σ_u\|Σ_{mn=u}α_mβ_n\|² ≤ L^{2C}Σ_{u≤4X}τ(u)² ≪ X·L^{2C+3} | — | no |
| 6 | **Gran criba módulo Q:** Σ_{χ mód Q}\|Σ_uγ_uχ(u)u^{it}\|² ≤ φ(Q)(1 + 4X/Q)‖γ‖² | **Sin pérdida diagonal**, porque Q ≥ H ≍ X: el factor (1 + 4X/Q) ≤ 1 + 4L^{B′} | no |
| 7 | **Caracteres de conductor q\* ≤ (log x)^B**, incluidos los principales y los inducidos desde divisores pequeños de N | Hay ≤ Σ_{d\|Q, d≤(log x)^B}φ(d) ≤ (log x)^{2B}. Para ellos, Prop. 2.2: \|M_α(χ,t)\| ≪ L^{−A″} uniforme en \|t\| ≤ x^C. El factor (m,Q) = 1 solo quita primos > Z de H. **Contribución ≪ XY·L^{−A″+2B+O(A₀+B′)}** | no |
| 8 | **Caracteres de conductor q\* > (log x)^B:** Cauchy–Schwarz en χ más el paso 6 | Contribución ≪ XY·L^{O(A₀+B′)+2C+3}·sup_{χ,\|t\|}\|B_χ(t)\|. **Basta el amplificador del lado (b,m,n);** el lado (a,r,s) se acota con \|B̃\| ≪ 1 por (5.1) | no |
| 9 | **Caracteres que pasan a principales tras torsiones:** en el lado (a,r,s) aparece χ̄ϑ con ϑ módulo q | Si cond(χ) > (log x)^B, entonces cond(χ̄ϑ) > (log x)^{B−A₀}. No importa: el paso 8 solo usa B_χ en el lado (b,m,n). Las torsiones de Mellin p^{it} con χ principal caen en el paso 7 | no |
| 10 | **Ahorro de cada amplificador:** tras separar η(b/Y) y e(2λb/Y) por Mellin (coste L^{O(A₀)}), B_χ(t) es un producto ∏_{i=1}^K V_i^{−1}Σ_{p∈𝒫_i}χ(p)p^{−1+it_i}, exacto porque los 𝒫_i son disjuntos | **Bajo QRH(η₀):** cada factor ≪ exp(−η₀L^{a_i})·L³, y el producto ≪ exp(−η₀K·L^{1/10})·L^{3K}. **Sin condiciones:** la región clásica 1 − c/log(q\*(\|t\|+2)) da exp(−cL^{a_i−1}) ≈ 1, sin ahorro | **SÍ** |
| 11 | **Total** | Q^maj ≪ XY[L^{−A″+O(A₀,B,B′)} + L^{O(A₀+B′)+2C+3K+3}·e^{−η₀KL^{1/10}} + L^{O(1)}e^{−L^{1/20}}] ≪ XY·L^{−A}. Se elige A″ (Prop. 2.2) después de A₀, B y B′ | solo el paso 10 |

**Dependencias:** H, X, Y y L solo entran por X/H ∈ [L^{−B′}, L^{B′}], por Y = x^{o(1)} (que no aparece en el ahorro final) y por L^{O(A₀)}. **La uniformidad en N** es la de QRH: hace falta para todos los conductores ≤ NL^{A₀}.

### 1.2 Lo incondicional

- **Los pasos 1–9 son incondicionales [P].** El único insumo condicional es el paso 10.
- **Casi todo N [H]:**
  - Sea 𝒬_bad el conjunto de conductores q\* > (log x)^B con algún cero en σ > 1 − C·log L/L^{1/10}, |t| ≤ L^{O(A₀)}.
  - Por densidad de ceros sin logaritmos, Σ_{q\*∈𝒬_bad}1/q\* ≪ (log x)^{−B+o(1)}.
  - Para N fuera de un conjunto excepcional de densidad ≪ L^{A₀−B+o(1)}, ningún q\* | Nq está en 𝒬_bad, y el paso 10 vale sin condiciones.
  - **Es un enunciado de «casi todo N», no de «todo N».** Probablemente también se obtiene por vías clásicas; no lo vendo como novedad.
- **La vía μ sola no basta [P]:** la gran criba sobre (b,n) pierde H/(YN). El amplificador es imprescindible.
- **Desplazamientos intermedios, exp(cL^{0,76}) < |h| < X·e^{−cL^{1/10}} [H]:** hacen falta la gran criba híbrida (φ(Q)T + X)‖γ‖² con T ≈ XL^B/H y el Lema 5.2. No es necesario para Goldbach (banda central X ≍ N).

**Criterio de éxito de LUMINA** («desigualdad completa con ahorro logarítmico, uniforme para H ≍ X»): **cumplido de forma condicional (QRH) y en [P]**. Falta la redacción línea a línea de los pasos 3 y 4.

---

## 2. Tarea 2: E₂ con gcd(h′ − fk, H) = 1 [H, plan; no cerrado]

- **La condición es real:** la fase r = {Hc/u} no fija j mód p para p | H (§0). Hay que meterla en el conteo de posiciones de §§4.5–4.7.
- **Separación de los primos de H** (W := L^{A+2}, E := exp((A+2)(log L)²) = x^{o(1)}):
  - **Primos grandes (p | H, p > W):** se sustituye 1_{(j, H_{>W})=1} por la mayorante 1. El exceso es ≤ Σ_{p|H, p>W} 1_{p|j}, de masa relativa ≤ ω(H)/W ≤ L^{−A−1}. **Vale solo para cantidades positivas**: hay que comprobar que las cotas de momentos de §4.6–4.7 se aplican a operadores de pesos ≥ 0 (lo parecen: (4.119)–(4.124) son pesos positivos más proyecciones) [H].
  - **Primos pequeños (p | H, p ≤ W):** lema fundamental de la criba con nivel E. Se escribe 1_{(j, H_{≤W})=1} = Σ_{e | H_{≤W}, e≤E} λ_e·1_{e|j} + O^+(error), con error ≪ e^{−s log s}, s = log E/log W ≈ (A+2) log L, es decir ≪ L^{−A}.
    - Cada condición e | j, con (k,e) = 1, equivale a f ≡ h′k̄ (mód e). Con la identidad de LUMINA, f mód e y r salen de la **fase única {Hc/(eu)}**.
- **Lo que falta [H]:** el Lema A.1 con fase {Hc/(eu)}, e ≤ x^{o(1)}, con equidistribución en cajas de (4.107).
  - Con sumas de Kloosterman módulo eu y la cota de LUMINA Σ√gcd ≪ Aτ, la pérdida por e es ≤ e^{1/2+o(1)} = x^{o(1)}, frente al ahorro min{d₀YM, N}^{−1/100}, que es potencia. **Parece viable.**
- **Sin suponer clases equidistribuidas:**
  - Las clases se acotan por la cota individual de LUMINA, 1 + 64AB/H ≪ d₀Y.
  - La equidistribución que se usa es la de la fase de Kloosterman sobre u, no la de las clases.
- **Estado:** E₂ sigue en **[H]**, con un plan concreto. No lo declaro cerrado.

---

## 3. Tarea 3: conexión con Goldbach y H_λ(s) [P-rev, evaluación]

- **Lo que daría TO:** Σ_{p<N}μ(N − p) = o(π(N)). Con la Obs. 2 de LWW, el ahorro máximo es (log log N)^{−A}. Por la Obs. 1, debería valer también para λ.
- **Lo que pide H_λ(s):** la caja d = 1 necesita un ahorro ≈ 64·log N (ESTADO 11–12), del orden de una potencia entera de log. Distancia (b) de la nota de paridad 2026:
  - el método de amplificador de LWW está limitado por la diagonal de Cauchy–Schwarz (Prop. 2.3: C_{K,ρ}/b);
  - Lichtman (2611.28392) llega a (log)^{1/2−ε}, pero solo con desplazamiento fijo.
  - **Ningún método conocido da log^{1}** ni con desplazamiento fijo.
- **¿Amplificador con pesos de criba ν de nivel D = N^s, s < s₁ ≈ 0,0017? [H]:**
  - Con N − p = a·h′ y ν(ah′) ≈ ν(h′) (los divisores de ν casi siempre son coprimos con a ∈ 𝒜), tras Cauchy–Schwarz queda la ecuación de Q_Y con peso ν(h′)².
  - Eso pide información de tipo I para ν² de nivel N^{2s} ≤ N^{0,004}, muy dentro de BV. **El amplificador parece compatible con ν.**
  - **El ahorro sigue siendo o(1).**
- **El muro de Hughes (Prop. 4)** limita los resultados uniformes en f. Una construcción específica para λ no está sujeta a él, pero el único mecanismo específico conocido (Lichtman) da exponente ½, no 1.
- **Conclusión honesta:** aunque se cerraran E₁ y E₂, TO no da H_λ(s). Para eso haría falta **un mecanismo con ahorro de una potencia completa de log**, inexistente hoy incluso con desplazamiento fijo. Esa es la «herramienta que falta», ya cuantificada: pasar del exponente ½ de Lichtman al exponente 1, en la configuración N − p.

---

## 4. Lo que no he hecho, y por qué

- **No he descargado** LUMINA_bilateral_20261218_privado.zip ni LUMINA_Q1b_privado.zip: descargar archivos requiere el permiso explícito de Dal para esa acción. Sin ellos no audito W̃_δ ni la variante del Lema A.1 de LUMINA.
- **No he consultado Supabase ni el repositorio** por esta directiva. El permiso de Dal es de solo lectura de shared_memory (Goldbach), y estas tareas no lo necesitaban.
