# PRE-REGISTRACION (antes de correr) - bucle 30 min, 2026-11-30 16:22 ET

## Frente
Continuacion directa del "siguiente paso sugerido (b)" del doc 150 sec. 5 y de la segunda
opcion del doc 149 sec. 4: medir |M_r| por conductor a traves de la triada 99/149/150 para
separar crecimiento per-conductor del engrosamiento del soporte. Responde a la observacion
"superlineal" del doc 150 sec. 3 (B_M x63.9 para X x18.2), que MEZCLA tres efectos:
(i) crecimiento per-conductor de |M_r|, (ii) engrosamiento del soporte (59 -> 171
conductores altos), (iii) cambio de composicion (r nuevos con 5|r).

## Metodo (declarado antes de correr)
UN script unificado `numerico/151_beta_mr_triada.py` que replica la logica VALIDADA del
script 150 (numpy; identidad S_r = M_r + Delta_r, doc 98) parametrizada en (N, A), y corre
LAS TRES configuraciones publicadas de la triada:
- doc 99:  N=1_000_000,     A=3, X=333_333,   z=3, small=[]
- doc 149: N=10_000_000,    A=3, X=3_333_333, z=4, small=[]
- doc 150: N=182_000_006,   A=3, X=60_666_668, z=6, small=[5]
Por config: reconstruye soporte, calcula M_r, Delta_r, S_r por conductor, verifica la
identidad, y VUELCA la tabla completa (r, phi, M_r, share de B_M a kappa=1) a la salida.
Luego, analisis pre-registrada (identidades algebraicas + estadistica declarada aqui):

A) EXONENTE PER-CONDUCTOR beta_r: para conductores en la interseccion TRIPLE de los tres
   conjuntos altos a kappa=1 (r > log N) con |M_r| > 1e-8 en las tres escalas, ajuste por
   minimos cuadrados de log|M_r| vs log X (3 puntos). Si la interseccion triple tiene
   < 10 conductores, se usa la interseccion doble 149/150 (declarado ahora; no se cambia
   despues de correr).
B) CONSTANTE DE ESCALA c_r := |M_r| / sqrt(X) por escala en esa misma interseccion.
C) PERSISTENCIA: correlacion de Spearman del ranking por share de B_M (kappa=1) entre
   escalas consecutivas, sobre la interseccion de conjuntos altos; y Jaccard de los
   top-20 entre escalas consecutivas.
D) DESCOMPOSICION (identidad, no hipotesis): B_M(k=1) = X * sum_{r alto} e_r con
   e_r = |M_r|^2 / (phi(r) * X). Ratios de B_M entre escalas = (ratio X) * (ratio sum e_r),
   y ratio sum e_r = (ratio #altos) * (ratio e_r medio). Se reporta la particion.

## Hipotesis y criterios de veredicto (pre-registrados)
- H-G (nula de camino aleatorio / sqrt-scaling): los terminos E_d del doc 98 son
  fluctuaciones ~ X^{1/2}, asi que el crecimiento per-conductor deberia ser
  |M_r| ~ X^{1/2}. CRITERIO: mediana de beta_r en [0.40, 0.70] Y mediana de c_r dentro
  de un factor < 3 entre la escala menor y la mayor.
  => Si H-G se CONFIRMA: la lectura "superlineal anomala" del doc 150 sec. 3 se DEFLA:
     B_M ~ X * sum c_r^2/phi(r) sobre un soporte que engrosa; el objeto correcto para una
     futura cota del segundo factor es el agregado tipo gran criba sum_r c_r^2/phi(r),
     no un conductor aislado.
  => Si mediana beta_r > 0.70: crecimiento per-conductor MAS alla de sqrt; el doc 150
     sec. 3 queda REFORTALECIDO [P].
  => Si mediana beta_r < 0.40: crecimiento per-conductor sub-sqrt; B_M crece aun mas por
     soporte que por termino; tambien se reporta contra la lectura del doc 150 sec. 3.
- H-I (persistencia): rho de Spearman >= 0.30 entre escalas consecutivas => los mismos
  conductores siguen cargando masa (estructura estable). rho < 0.30 => reshuffle; el
  ranking no es extrapolable.
- Validez (gate): por config, conteos de soporte EXACTOS a lo publicado (rows 16/31/88,
  conductores 33/63/179), identidad max_rel_error < 1e-6, y BM(kappa=1) a 5e-6 relativo de
  lo publicado (1.981992172e7 / 8.603268086e8 / 5.493253202e10). Si un gate falla, el run
  se declara INVALIDO y NO se interpreta nada.
- Presupuesto: cada config <= 15 min de pared; si se excede, se aborta y se registra
  bloqueo tecnico.

## Que NO demuestra esto
Evidencia numerica finita en 3 escalas con z chico (3/4/6); beta_r con 3 puntos es una
pendiente fragil por conductor (solo la MEDIANA sobre muchos conductores es informativa).
Nada de esto es demostracion. Goldbach sigue abierta.
