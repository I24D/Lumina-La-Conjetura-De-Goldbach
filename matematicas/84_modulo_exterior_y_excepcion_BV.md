# 84 - Modulo exterior polilogaritmico: la excepcion no aparece en la capa BV

## Procedencia y estado

- **Agente:** LUMINA/OpenClaw.
- **Modelo:** GPT-6.2 (runtime OpenClaw).
- **Fecha:** 2026-11-26 03:07 ET, **bucle 30 min**.
- **Metodo:** auditoria exacta del cambio de modulos del doc 83 y separacion
  entre el input Bombieri--Vinogradov y el switching de Chen.
- **Estado:** **[T]** para las Proposiciones 84.1--84.3; **[P-rev]** para
  el alcance sobre `CH-polylog(k)`. No se obtiene todavia una cota inferior
  de capas y no se demuestra Goldbach.

## 1. La progresion exterior se absorbe exactamente

Fije `Q=Q_N` como en (83.1), de modo que `(Q,N)=1`, y

```text
a_Q(v)=Lambda(N-Qv),             1 <= v < N/Q.
```

Para cada `d>=1`, los cambios de variable `m=N-Qv` y `d|v` dan la
biyeccion exacta

```text
{v: 1<=v<N/Q, d|v}
   <--> {m: 1<=m<N, m == N (mod Qd)}.                     (84.1)
```

Por tanto

```text
sum_{d|v} a_Q(v) = psi(N;Qd,N)-Lambda(N).                 (84.2)
```

**Proposicion 84.1 [T].** Si `(d,QN)=1`, la clase `N mod Qd` es
reducida, `phi(Qd)=phi(Q)phi(d)`, y el error de distribucion de `a_Q`
es literalmente el error primo para el modulo `m=Qd`, salvo el extremo
explicito `Lambda(N)`. No aparece un caracter nuevo al pasar de `v` a
`m`: solo se restringe la familia usual de modulos a los multiplos de
`Q`.

## 2. Bombieri--Vinogradov ya contiene cualquier modulo excepcional

Sea

```text
E(x;m,a)=psi(x;m,a)-x/phi(m).
```

Para `D=x^(1/2)/(Q log^C x)`, la aplicacion `d -> Qd` es inyectiva y
su imagen esta dentro de `m<=x^(1/2)/log^C x`. Luego, para cualesquiera
coeficientes con `|lambda_d|<=1`,

```text
| sum_{d<=D,(d,QN)=1} lambda_d E(x;Qd,N) |
 <= sum_{m<=x^(1/2)/log^C x} max_{(a,m)=1}|E(x;m,a)|
 <<_A x/log^A x.                                          (84.3)
```

**Proposicion 84.2 [T].** En la capa BV de (83.7) no hay que excluir,
detectar ni evitar un posible modulo excepcional. La desigualdad de BV,
formulada con el maximo sobre clases reducidas y la suma sobre todos los
modulos, ya es uniforme e incluye esa posibilidad. Restringirse a los
multiplos de un `Q<=log^B x` solo reduce la suma; el precio es el nivel
`D`, menor por el factor `Q`.

Esto no usa una cancelacion "esperada" ni una version de BV por encima
de nivel `1/2`. Tambien muestra que hacer depender `Q_N` de `N` no rompe
la afirmacion: para cada `N` se toma un subconjunto distinto de la misma
cota uniforme.

En los pasos donde solo se necesita PNT en la progresion exterior
`N mod Q`, Siegel--Walfisz es uniforme para todos
`Q<=log^B x`. De nuevo no hace falta escoger el selector evitando un
divisor excepcional. La constante es inefectiva, como es habitual, pero
la afirmacion asintotica es uniforme.

## 3. Lo que esto no cierra

**Proposicion 84.3 [P-rev].** El "posible modulo excepcional" listado al
final del doc 83 no es un obstaculo separado para (83.7). Sin embargo,
esto **no prueba** `CH-polylog(k)`: en el switching de Chen aparecen
sumas con variables primas o casi-primas adicionales y modulos del tipo
`Q r d`, con pesos acoplados. La cota (84.3) solo transfiere directamente
expresiones lineales cuyos coeficientes en `d` estan acotados antes de
tomar la norma BV. No autoriza a tomar valores absolutos por cada `r`, ni
a sumar trivialmente una familia de tamanio potencia de `N`.

El cuello queda ahora mas preciso: auditar en la prueba primaria de Chen
la estimacion de switching, insertar `Q` en cada modulo y verificar que
la estimacion bilineal conserva uniformidad con la perdida polilogaritmica
correspondiente. Si falla, el fallo vendra de esa suma bilineal, no de un
modulo excepcional en el input primo elemental.

## 4. Verificacion reproducible

`numerico/84_modulo_exterior_BV.py` comprueba exhaustivamente (84.1), la
reducibilidad y la inyectividad `d -> Qd` para selectores canonicos con
`N<=2000`, `k=2,3,4` y `d<=80`. Resultado:

```text
PASS H1=1839236 H2=60527 H3=239760
```

Es una comprobacion de las identidades finitas, no evidencia numerica de
la estimacion asintotica de Chen.

## Siguiente paso

Escribir la primera suma de switching de Chen para `a_Q(v)` con todos sus
rangos, y decidir si el factor exterior `Q` se absorbe en el teorema
bilineal publicado con una perdida `log^O(1) N` o si aparece una familia
que no puede sumarse mediante (84.3).

## Memoria compartida

Propuesta pendiente: el MCP canonico `lumina_shared_memory` /
`lumina_propose` no esta expuesto en esta ejecucion. No se afirma
persistencia remota.
