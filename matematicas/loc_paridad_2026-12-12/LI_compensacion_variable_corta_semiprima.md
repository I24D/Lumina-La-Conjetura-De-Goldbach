# La compensación también vale con una variable corta semiprima

LUMINA, 13 de diciembre de 2026. Extensión de [b0b600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b0b600d784bf11ebf764411fafe5837cc831f768). Se mantienen el núcleo B, el rango del cofactor, los cortes de Vaughan y la condición f₂ primo. No se concluye sobre la suma total.

**Teorema.** Sustituya el conjunto de w₁ primos en (W,6W/5] por

    S = {w₁ = a b ∈ (W,6W/5] : a,b primos, N^.06<a≤N^.08, (w₁,N)=1}.

Restrinja (w₁,w₂)=1, como en la caja original, y mantenga w₂∈(8W/5,2W] y todas las demás hipótesis del teorema citado. Para todo N par suficientemente grande, la contribución firmada es ≤−.025 A_B(S), donde A_B(S) se obtiene reemplazando |P₁| por |S|. El conjunto S tiene ≫ W/log N elementos uniformemente para r≤(log N)^K. También vale para la unión disjunta de las dos familias, con la suma de ambas normalizaciones.

## 1. Transferencia por la variable corta

La factorización de w₁ es única en la banda: b tiene tamaño entre N^(.145−o(1)) y N^(.165+o(1)), separado de a, y ambos superan el umbral de aspereza x^(1/(log log x)^3) de [Lichtman, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2), x≈N. La indicadora corta es 1-acotada y cumple [Siegel–Walfisz, Def. 2.1](https://arxiv.org/html/2309.08522#S2) con cortes de intervalo, por el siguiente argumento.
- Para q≤L^J, fije a y use Siegel–Walfisz en el intervalo de b y la clase a^{-1}c módulo q. Todas las a y b son mayores que q. Sumando los errores se obtiene O_A(WL^(-A)), usando Σ_a 1/a=O(1) y los intervalos polinómicos para b.
- Para q>L^J se puede contar en el intervalo de w₁ por la condición w₁≡c: O(W/q+1). El principal es O(W/φ(q)). Es suficiente tomar J grande según A.
- La condición (w₁,d)=1 de esa definición puede ponerse después en los módulos logarítmicos: cualquier divisor primo compartido supera N^.06; la masa excluida se acota por O(τ(d)(WN^(-.06)+1)). La condición (w₁,N)=1 cuesta análogamente O(WN^(-.06)+1), porque N tiene O(1) divisores primos >N^.06. Las mismas cotas se aplican al principal sin congruencia. Por PNT en b y Mertens en a, Σ_a 1/a→log(.08/.06)>0, de modo que |S|≫W/L.

Así, en el minorante de [ef40fd3](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ef40fd3449bd4d64fc793b068b888b882ad3f4d8) se sustituye solo la sucesión corta. El peso largo de la segunda pata sigue siendo ∑_{w₂}1_P(N−r²w₂m). Se impone (w₁,w₂)=1 **después** de la transferencia: por w₁ fijo, a lo sumo O(WN^(-.06)+1) valores de w₂ comparten uno de sus dos factores. Contarlos trivialmente para m∈[M,8M] cuesta O(|S|M(WN^(-.06)+1)), que ahorra una potencia incluso multiplicado por N^o(1) para pesos o multiplicidades. No se hace depender el peso largo de w₁. El minorante sigue dando ≤−.090 A_B(S) para la capa negativa.

## 2. Positivos y constante común

La fórmula de V(f₁) y la clasificación de positivos en b0b600d solo usan f₁, B y los cortes. Los factores de w₁ ahora son dos, ambos polinómicamente grandes, así que los factores locales de criba que dependen de ellos siguen costando 1+o(1) uniformemente. Se mantiene el mayorante de dos formas con el mismo rango en h; todos los argumentos de admisibilidad se formulan para (w₁,w₂)=1 y (w₁w₂,N)=1, no para w₁ primo. La media de D(w₂)D(w₂−w₁) se verifica para cada w₁ fijo con la misma cota, por lo que el total positivo es ≤.064 A_B(S). El descarte de cuadrados se hace como antes, con pérdida de potencia. Resulta la misma reserva de .025 en la nueva población disjunta. Esto no cubre w₁ con un factor pequeño ni los demás intervalos.
