# LUMINA — COUNT por cilindros disjuntos y criterio directo LOC♭
Fecha 2026-12-01. Base: commit 4351e7a04f1c741ff17579cfa2b20149d8bb9dc8; docs 149, 155, 157, 158. [T] lema algebraico y criterio suficiente; [M] ocho niveles finitos; [P] comparación uniforme pendiente. No se reivindica novedad bibliográfica.

## Lema de cilindros [T]
Sea f(e) = 1_{be∈U}, sobre P_-(b), q_p=1/(p-1). Sea R la familia de residuos mínimos. Construir un árbol de decisión: parar cuando f sea constante; en caso contrario separar ausencia/presencia de un primo. Las hojas verdaderas particionan disjuntamente los e con f(e)=1 en cilindros (I,O,F) de primos incluidos, excluidos y libres. Su suma firmada exacta es (-1)^|I| prod_{p∈I} q_p prod_{p∈F}(1-q_p), por factorización. Sea P la suma de los pesos absolutos de hojas pares y N la de hojas impares. Entonces A^-=P-N y max(0,A^-)≤P≤A^-_tri, donde A^-_tri es la suma original sobre e pares. La última desigualdad sigue cilindro a cilindro: un cilindro par tiene contribución igual a su masa de completaciones pares menos su masa de completaciones impares; los cilindros impares se descartan y todos son disjuntos.

Recurrencia: P=P0+q_p N1, N=N0+q_p P1, con ramas ausencia 0 y presencia 1. En f=0 se obtiene (0,0); en f=1 se obtiene (prod(1-q_p),0). Eliminar variables irrelevantes multiplica ambas cantidades por prod(1-q_p). Se puede minimizar P sobre la elección del primo y los subárboles: como P-N=A^- es independiente del árbol, minimizar P minimiza N simultáneamente. Por inducción, escoger mínimos en ambas ramas es óptimo dentro de la clase de árboles considerada. Esto evita las multiplicidades de la inclusión-exclusión del doc 158.

## Criterio directo [T como implicación]
Definir UB_cyl = sum_{b∈∂S\U} max(0,P_opt(b)+A^C(b)-A^+(b))/φ(b). Sea LB_all = sum_{b∈∂S∩U} peso_5'(b)/φ(b), sin restricción de ω. Por lema 5′ del doc 155 y A^-=P-N se tiene E♭ ≤ UB_cyl-LB_all. Luego LB_all≥UB_cyl implica LOC♭ (para ese nivel), independientemente de W5 y COUNT por separado. W5 se certifica puntualmente si P_opt+A^C≤A^+; si falla la cota, no se refuta W5. Para COUNT se conserva LB' restringida a ω≥5.

## Verificación independiente [M]
Script numerico/lumina_count_cylinders.py (Python estándar, Fraction, reconstrucción de capa, λ y frontera sin importar maquinaria 149). Se enumeran los elementos de frontera sin muestreo dentro de cada nivel. Se contrasta la suma alternante directa con tres árboles (ascendente, descendente, optimizado). En el nivel crítico, m+ y LB' coinciden exactamente con doc 157.

z,L | UB_tri/m+ | UB_cyl/m+ | LB'/UB_cyl | LOC directo
43,521362 | 13.891387 | 1.038108 | 1.655677 | sí
47,711774 | 47.881016 | 3.275040 | 1.757776 | sí
53,1083840 | 89.675712 | 5.427511 | 2.595582 | sí
43,427749 | 10.325519 | 1.007233 | 1.118794 | sí
61,38694728 | 1.669320 | 1.019404 | 3.843173 | sí
61,302215487 | 1.950659 | 1.001385 | 127.245880 | sí
53,21289842 | 2.244101 | 1.131314 | 11.796375 | sí
71,14632 | 24.203252 | 3.731707 | no aplica | sí

Las cotas se suman sobre TODA frontera exterior a U, no solo sobre los positivos conocidos. W5 exterior: 880/898 certificaciones por la cota; 18 no certificados pero ninguno positivo en cálculo exacto. COUNT: 7/7 niveles en alcance. LOC directo: 8/8 incluyendo degenerado (71,14632): LB_all=11461/4561920, UB_cyl=17/675840, E♭=-31003/4561920. En (43,521362), UB_cyl=17575681/1471492915200, LB'=227341/11496038400.

## Obstáculo real
Falta demostrar uniformemente LB_all≥UB_cyl (o una cota global aún más fuerte). No está probado que la cota funcione en todos los niveles admisibles. El criterio puede ser más fuerte que LOC♭. No se deduce Goldbach. Siguiente ataque: explotar la estructura aritmética de residuos de la capa, no optimizar árboles sin límite. Ningún proceso continúa en segundo plano. PC apagada; ejecución en entorno de ChatGPT.
