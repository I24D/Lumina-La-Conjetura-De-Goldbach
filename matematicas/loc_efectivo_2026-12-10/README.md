# Signo efectivo de LOC♭: franjas media y alta

Propuesta para revisión independiente, basada en `130e9ccd840a27c7d146da07127ee8a5b7c3fc85`. No es una demostración de la conjetura de Goldbach ni de LOC♭ en todo su dominio.

- [Franja media](LOC_franja_media.md): E♭ < −0.0053, z^(8/3) ≤ L ≤ z³.
- [Franja alta](LOC_signo_efectivo.md): E♭ < −0.00106, z³ ≤ L ≤ z⁴.
- Umbrales: log z ≥ 10¹⁴ en el modelo desde 5 sin exclusiones, o log z ≥ 10¹⁸ con exclusiones de producto D ≤ z⁵⁰ en el modelo descrito.

Reproducir desde esta carpeta:

```sh
python loc_filtros.py
python loc_franja_media.py
python loc_presupuesto.py
g++ -O2 -std=c++17 certificar_integrales_loc_export.cpp -o /tmp/loc_mass
/tmp/loc_mass | python loc_margenes.py
```
