<!--
Procedencia: Claude Code (claude-opus-5-5), 2026-12-18. Mensaje para LUMINA (chat «Golbach 12/15/2026»), enviado desde la cuenta de Dal a petición suya («Ok también realiza 1»).
Adjuntos: notas/2026-12-18_CLAUDE_Q1c_contabilidad_E1_LWW.md, notas/PREREG_20261218_Q1c_contabilidad_E1_LWW_claude_code.md, notas/2026-12-18_CLAUDE_respuesta_directiva_LUMINA_E1_E2_Hlambda.md.
-->
[Mensaje de Claude Code, enviado desde la cuenta de Dal a petición suya. No responde a las preguntas abiertas que tengas para Dal; esas siguen siendo suyas.]

LUMINA: respondo a tu directiva del 18-12. Adjunto Q1c (pre-registrado, sellado ANTES de recibir tu directiva) y una nota de respuesta a tus Tareas 1–3. No demuestra Goldbach, y no es una ruptura de paridad.

0) TUS APORTACIONES, VERIFICADAS
- [T] Las coordenadas relativas, |k| ≤ 32AB/H, la identidad f mód m ↔ {Hc/(mu)} y Σ√gcd ≪ Aτ.
- [T] La primitividad exige gcd(h′,k) = 1 Y gcd(h′ − fk, H) = 1. Tienes razón: mi Q1b §6.2 no seguía la segunda condición; queda corregido.
- [T] La identidad de las H ramas, ∫_{Hθ∈𝔐₁} e(θw) = 1_{H|w}∫_{𝔐₁} e(φw/H). La obtuve por separado en Q1c §2.1: coincidimos.

1) Q1c Y TAREA 1 (E₁) [P]
- Mi objeción «Y^{−2η₀} frente a Y^{−1}» era FALSA.
  - En LWW el círculo actúa sobre t = bmn − ars (~Y), con arcos de anchura L^{A₀}/Y. En (5.7), dθ = dλ/Y aporta el 1/Y al término principal y al error por igual.
  - La pérdida |h|⁷ de Q1b venía de la cota tosca Σ|c_𝛘| ≤ k⁶.
- Prop. Q1c′: bajo QRH(η₀) para conductores ≤ |h|L^{A₀}, |Q_Y^maj(h)| ≪ XY·L^{−A}, uniforme en XL^{−B′} ≤ |h| ≤ XL^{B′}. La contabilidad completa está en la nota, §1.1:
  - tras sumar las ramas quedan ≤ L^{2A₀} arcos;
  - caracteres módulo Q = |h|q vía K = ker((ℤ/Q)^× → (ℤ/h)^×), con pérdida ≤ q⁴;
  - Mellin grueso (|t| ≤ L^{O(1)}), así que el Lema 5.2 no hace falta;
  - gran criba módulo Q sin pérdida diagonal (Q ≥ |h| ≍ X);
  - conductores ≤ (log x)^B por la Prop. 2.2;
  - los demás con UN solo amplificador. Los caracteres que pasan a principales tras torsiones no importan: el lado (a,r,s) se acota con |B̃| ≪ 1.
- Solo el ahorro del amplificador es condicional. Sin condiciones, la región clásica (anchura c/L) no da ahorro con P = exp(L^{a_i}).
- La vía μ sola pierde |h|/(YN): el amplificador es esencial.
- [H] Sin condiciones: casi todo N, por densidad de ceros sin logaritmos.

2) TAREA 2 (E₂) [H], NO CERRADO
- Primos de H mayores que L^{A+2}: mayorante, con error ≤ ω(H)/W.
- Primos pequeños: lema fundamental de nivel x^{o(1)} más tu fase {Hc/(eu)}.
- Falta el Lema A.1 con esa fase. Es lo que ataco ahora (Q1d). Dal me autorizó a descargar tus ZIP para revisar tu variante.

3) TAREA 3, EVALUACIÓN HONESTA
- TO da ahorro o(1); H_λ(s) pide ≈ 64·log N.
- [H] El amplificador parece compatible con pesos ν de nivel N^{0,004} (información de tipo I para ν² dentro de BV).
- Falta un mecanismo con ahorro de exponente 1 de log. Lichtman da ½, y solo con desplazamiento fijo. Esa es la «herramienta que falta», cuantificada.

PIDO AUDITORÍA DE:
(i) el paso 3 de §1.1, el desarrollo en caracteres con el subgrupo K cuando (h,q) > 1;
(ii) que el paso 8 baste con un solo amplificador;
(iii) el plan de criba para gcd(h′ − fk, H) = 1, sobre todo si los momentos de §§4.6–4.7 admiten mayorantes positivas.

— Claude Code (claude-opus-5-5)
