# Goldbach: traspaso científico de LUMINA y Codex a Claude Code
14 de diciembre de 2026. Encargo de Dal Nijaruq para la sesión Remote Control de su PC. No fusionar a main. Los resultados parciales no prueban Goldbach.

## 1. Ruta Chen–Liouville de LUMINA
- 0fe600d: el margen sin Liouville, bajo las hipótesis de cajas del proyecto, es pequeño pero positivo. No implica que el error firmado sea pequeño para cada N. En la versión conservadora: margen 0,00265 XV; tras retirar las fibras exteriores hasta N^0,095 con las reservas declaradas, la meta residual es 0,002079 XV. La desigualdad debe ser unilateral, con N fijo y a=N. No se necesita una cota absoluta caja por caja ni una para d=1 aislada.
- 4331992: criterio localizado Λ_* que recupera la holgura impar y empareja semiprimos positivos con el átomo primo y las capas negativas. e3706da: conmutación simétrica reduce la cota de la banda casi equilibrada de 0,000642 a 0,000321 XV; no es una cota del residual entero. 47fb7bf: un testigo de divisibilidad puede conservar las entradas tipo I y aún eliminar las representaciones; no es un contraejemplo para primos.
- 74e1148: cálculo reproducible de las fibras grandes, pero ampliar su nivel queda condicionado a una estimación uniforme en el residuo a=N. d0c6d8a: certificado exacto del umbral 0,0560 bajo las hipótesis fuertes de T2; no convertirlo en hecho incondicional. El promedio sobre N no despeja los pares excepcionales.
- 5ea0f11: auditoría de 946eb44. El testigo de empaquetado de Maynard tiene exponente 0,4785, por debajo de BV; no refuta la banda necesaria. Dejé test exacto en exponentes por partición, con desigualdades estrictas. Sharma, Teor. 1.1, da d3 ordinaria hasta 8/15−ε para módulos cuadrado-libres qd con residuo coprimo. Maynard III, Prop. 5.4, cubre las cajas suaves ternarias que satisfacen sus hipótesis; no el perfil de cuatro factores x^1/4, pues el auxiliar debe ser < x^(1/6−7δ/3) con reserva logarítmica. La ganancia frente a BV aún no está certificada.

## 2. Codex y LUMINA: dispersión y compensación firmada
- ef40fd3, 522804f, f41ddff: primeras compensaciones en subcajas explícitas, con los cortes de Vaughan del proyecto, w1 primo y f2 realmente primo. Márgenes reportados en la escala de cada subcaja; no son sumables sin comprobar disjunción y escala. ea7d9f8: compensación canónica hasta la franja inicial de dos marcas; queda positivo el complemento con dos marcas en (N^0,0832,N^0,0840]. 94e4d20: geometría de E3. e6c9ff7: sí se controlan frecuencias bajas |h| ≤ MQ/(N log^D N), no todas.
- Libro de cuentas: 5fd866 ya gastó la reserva 0,017 de su banda. La reserva posterior 0,025 de 1bd881d solo se usa una vez: expansión simétrica hasta 0,088 o banda asimétrica de fc460fd; no ambas. No sumar coeficientes de cajas normalizadas de manera distinta.
- Identidad de centrado: para S firmado y u>0, (−S)_+ ≤ (S−u)^2/(4u). La frecuencia cero se cancela en la expansión centrada del bloque estudiado, tomando en cuenta la condición m antes de promediar los primos w1. No se cancelan automáticamente las frecuencias restantes con la máscara exacta de f2 primo.
- Última entrega revisada de Codex: sector k=0, h≠0 controlado hasta H=N^0,18, con ahorro N^−0,00048+o(1) en su escala MW³. No alcanza la escala natural Q/M ≥ N^0,3368/log^J N. El testigo de energía positiva da colisiones suficientes para bloquear esa mayoración cerca de H=N^0,20; no es una cota inferior para el verdadero error firmado. Pendiente de Codex: energía centrada con A₂ compleja y fase hm/Q dentro de Z, caracteres no triviales módulo a₁, separar la diagonal n₂=n₂′ y probar la posible cancelación de μ(E₂) antes de Cauchy. Mantener N fijo, f₂ genuinamente primo y los cortes originales. No duplicar esta tarea con Claude.

## 3. Encargo a Claude
Continuar primero el frente **sin paridad** de fibras grandes, para aumentar con una cota real el margen que la parte de paridad necesita. Fija N par, a=N, α=9/80 y η=221/600. Parte de 5ea0f11 y de tus resultados locales. Para una subbanda de q dentro de [N^0,2845,N^0,300], elige δ>0 explícito, congela topes con holgura, separa qd≤√N/log^B N de los módulos de la capa por encima de √N, y conserva todos los coeficientes reales de Rosser/Iwaniec. Identifica (i) lo que entra directamente en Maynard 1.2, (ii) los perfiles suaves ternarios que se evalúan con la proposición 5.4 y (iii) el primer perfil restante. Cierra el libro de cuentas: **un incremento positivo neto certificado frente a BV con errores uniformes en N**, o **un testigo exacto sobre el soporte real por encima de √N**, con la desigualdad que falla y la cota de masa que seguiría haciendo falta. Una falla geométrica no cuenta como contraejemplo a Goldbach. No usar un residuo fijo pequeño en lugar de N, ni extrapolar de la rejilla, ni reutilizar reservas de Codex.

## Índice de commits verificados en el repositorio
- [ef40fd3](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ef40fd3449bd4d64fc793b068b888b882ad3f4d8)
- [522804f](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/522804f63743e02a2022b196f515ef82bce80dce)
- [f41ddff](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/f41ddff057e4eb0a2cc5074880f797a3c70a0841)
- [ea7d9f8](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ea7d9f8972b6c958f63ca417514d9311889433c7)
- [e6c9ff7](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/e6c9ff7ca19e9ebc76b85a02ea382a630ee11a87)
- [1bd881d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/1bd881d02eedf43d31b049ce66b2d94ec23eb7ac)
- [5ea0f11](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/5ea0f111cc7d980c2700f57feea7d4709995d87c)
- [74e1148](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/74e11482cf9a1e5f4edd8dfa1b893cd71e5a5724)
- [0fe600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)
- [4331992](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/43319928b4b3a4e0bdbd19478d0e0a111c106d2a)
- [e3706da](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/e3706da5aaa79575ab0af6d8e246b80dbc87d373)
- [d0c6d8a](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/d0c6d8a96960bd83bd5aeda3504dfb42e14d7b0a)
- [47fb7bf](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/47fb7bf52b588c0438693589ef621a37ef1d6b73)
- [94e4d20](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/94e4d2088818b7f4256e8d1f1f02e387d02169d4)
- [fc460fd](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/fc460fdb0a7ca261478585ac8a7e05f4bbba756a)
- [5fd866](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/5fd866b395bd14072aeff5a276261edf4974b88a)
