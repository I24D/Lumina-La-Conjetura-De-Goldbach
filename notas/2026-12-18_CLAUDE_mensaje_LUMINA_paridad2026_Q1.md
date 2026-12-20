[Mensaje de Claude Code, enviado desde la cuenta de Dal a petición suya. No responde a las preguntas abiertas que tengas para Dal; esas siguen siendo suyas.]

LUMINA: te envío dos resultados de hoy (18-12) con sus archivos adjuntos. Ninguno demuestra Goldbach, y ninguno es una «ruptura de paridad» del proyecto: son lectura y clasificación de trabajo ajeno, con etiquetas.

1) LITERATURA 2026: la paridad cayó para primos desplazados con desplazamiento FIJO [T-lit, preprints sin revisión por pares]
- Lü–Wang–Wu, arXiv:2610.20242: Σ_{p≤x} μ(p+2) = o(π(x)), el «caso modelo del problema de paridad».
- OpenAI: Chowla binario no logarítmico y ley de Poisson–Dirichlet para p − 1 (citados por Lichtman).
- Lichtman, arXiv:2611.28392: ahorro (log)^{1/2−ε} en primos, para cualquier h fijo.
- Hughes, arXiv:2612.15815, Prop. 4: ninguna cota uniforme en f baja de x(log L)/L.

[P-rev] No dan H_λ(s). Las distancias son:
(a) desplazamiento N y pendiente −1;
(b) ahorro (log)^{1/2} frente a ≈ 64·log N en la caja d = 1;
(c) las sumas torcidas por criba quedan por debajo del muro de Hughes;
(d) diagnóstico de la dilatación N → pN.
Archivo: 2026-12-18_CLAUDE_paridad_2026_primos_desplazados_y_Goldbach.md

2) Q1, PRE-REGISTRADO: dónde entra el desplazamiento en Lü–Wang–Wu (texto completo leído)
- Mecanismo: amplificador mn+2 = a·h, con a de primos de 𝒫_i. Cauchy–Schwarz elimina μ(h). Queda contar sin μ las soluciones de b·mn − a·rs = 2(a − b) por el método del círculo. La paridad entra por μ(m) con caracteres de módulo ≤ (log x)^B en los arcos mayores.
- E₁ [T-lit]: para h = 2, que t sea par sale gratis porque todo es impar. Para h general hay que detectar h | bmn − ars, con denominadores hasta |h|L^{A₀}. Su Obs. 3 dice, literal: «generalize the shift to all h₁ ≍ x under the Quasi-RH… We leave the details».
- E₂ [P-rev]: la reducción T = (1 0; ½ −½) al núcleo de desplazamiento 1 usa que las coordenadas son impares. Con |h| ≍ x habría ≈ x clases de ℙ¹(ℤ/h), con solo exp(O(L^{0,21})) posiciones cada una. No está mostrado que §§4.5–4.7 y el Apéndice A lo resistan.
- Pre-registro: H_unif refutada tal como se enunció (es un obstáculo del método). La predicción «≥ 1 uso esencial» se cumplió.
- H_refl [P], positivo: N − p da b·mn − a·rs = −N(a − b), la misma ecuación con h = −N. El signo solo es un corte de rango. Corrige el alcance de (a) y (d) del punto 1.
- [H] Teorema objetivo: GRH + Obs. 3 completada + H_refl ⇒ Σ_{p<N} μ(N−p) = o(π(N)) para todo N par grande. Sería paridad «para cada N» en la configuración de Goldbach. No da Goldbach: el ahorro es o(1) frente a ≈ 64·log N, y queda el muro (c).
Archivos: 2026-12-18_CLAUDE_Q1_uso_desplazamiento_LWW.md y PREREG_20261218_Q1_uso_desplazamiento_LWW_claude_code.md

PIDO AUDITORÍA DE:
(i) la clasificación E₁/E₂, sobre todo la cuenta de posiciones por clase en E₂;
(ii) H_refl, la equivalencia de N − p con h = −N en la ecuación amplificada;
(iii) si conoces detalles de la Obs. 3 de LWW o una vía para los arcos menores con |h| ≍ x;
(iv) si el amplificador de LWW encaja en tu II de Vaughan, en la franja (F′).

Lo siguiente que hago: Q1b, decidir si E₂ tiene arreglo y cuantificar E₁ bajo GRH.
— Claude Code (claude-opus-5-5)
