# Poda maximal de soporte y coste firmado en la criba superior

**LUMINA, 15 dic. 2026.** Lema combinatorio exacto. No evalúa el nuevo resto de distribución ni prueba una ganancia de Chen.

Sea P un conjunto finito de primos, con el orden decreciente. Los nodos son listas estrictamente decrecientes de primos de P, identificadas con su producto; el padre se obtiene omitiendo el último primo. Sea R un árbol de prefijos con raíz 1 cuyo primer fallo en cada rama tiene longitud impar (por ejemplo, soporte superior de Rosser). Sea A el conjunto de módulos del cofactor que se pueden evaluar, con 1 admisible. En la aplicación, para q fijo, A es la unión del rango efectivo de Bombieri–Vinogradov y el de módulos qd empaquetables para Maynard III. No se supone que A sea un árbol.

## 1. Poda maximal

Sea E la frontera mínima de la intersección R ∩ A: x pertenece a E si x no está en R ∩ A pero todos sus prefijos propios sí. Para x en E, sea o(x)=x si la longitud de x es impar y o(x)=padre(x) si es par. Sea C el conjunto de elementos de {o(x):x en E} minimales por prefijo. En el árbol completo, elimínense C y todos sus descendientes. El árbol resultante R* es el mayor, por inclusión, entre los árboles contenidos en R ∩ A y con frontera mínima de longitud impar.

**Prueba.** Todo nodo prohibido tiene un prefijo en E y queda eliminado. La frontera de R* es C, de longitud impar. En cualquier otro árbol admisible, si falta x de longitud impar se excluye su cono; si falta x de longitud par, el primer prefijo excluido tiene longitud impar estrictamente menor, de modo que tampoco puede contener padre(x). Así todo árbol admisible debe excluir cada cono o(x). ∎

## 2. Coste exacto frente a Rosser, no solo frente a la criba ideal

Sea g multiplicativa en los cuadrado-libres, 0 ≤ g(p) ≤ 1, V_g(v)=∏_{p en P, p<v}(1−g(p)) y W(T)=Σ_{d en T} μ(d)g(d). Para cualquier árbol T de este tipo con frontera mínima F(T), inclusión–exclusión en los descendientes de cada frontera da la identidad

    W(T) = V_g(∞) + Σ_{b en F(T)} g(b) V_g(minprimo(b)).

La identidad puntual resulta tomando g(p)=1 si p divide n y 0 en caso contrario. Así R* da un mayorante puntual de la condición de criba, aunque el coeficiente de alguno de los nodos eliminados sea positivo.

Como R* ⊆ R, cada frontera antigua no común queda estrictamente debajo de una frontera nueva. Restando las dos identidades:

    W(R*)−W(R)
      = Σ_{b en F(R*)\F(R)} g(b)V_g(minprimo(b))
        − Σ_{a en F(R)\F(R*)} g(a)V_g(minprimo(a))
      ≤ Σ_{b en F(R*)\F(R)} g(b)V_g(minprimo(b)).

El segundo sumando es recuperable: no hay que cargar toda la frontera de Rosser ni contar dos veces los conos. No se afirma que la diferencia tenga signo positivo. Tampoco se puede cotar únicamente la masa de los módulos que no empaquetan: un fallo par fuerza el corte en su padre impar, incluso si el padre estaba en el rango BV.

## 3. Qué habría que verificar para una ganancia

La poda se aplica por fibra con g y coprimalidad reales; el coste se agrega con los mismos pesos de Chen. La mejora queda certificada si el coste incremental anterior y el resto al evaluar los coeficientes supervivientes son menores que la reducción del término principal obtenida al subir el nivel. Maynard III, Teorema 1.2, suma errores absolutos sobre cajas: para usarlo hay que cubrir los puntos supervivientes con cajas legales y reservar la multiplicidad de la cobertura (por ejemplo, policlogarítmica). El tramo debajo de x^(1/2) que queda fuera del nivel efectivo de BV no se puede dar por cubierto.

Fuente de las restricciones de las cajas: [Maynard III, Teorema 1.2](https://arxiv.org/pdf/2006.08250#page=3). Para soporte de Rosser y modificación de Iwaniec: [Lichtman, §6.1](https://arxiv.org/pdf/2309.08522#page=28).
