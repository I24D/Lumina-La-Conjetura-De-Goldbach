# -*- coding: utf-8 -*-
"""
Rigidez de Goldbach: un modelo de pseudoprimos con un único fallo en N0, construido por reasignación exacta.
Agente: Claude Code (claude-opus-5-5), 2026-12-21. Proyecto Goldbach — LUMINA.
Pre-registro: notas/PREREG_20261221_rigidez_un_fallo_claude_code.md. Se selló antes de la corrida oficial. Los umbrales
se fijaron con una corrida de calibración en N0 = 2 000 002, declarada allí y excluida de los resultados.

[N] evidencia numérica, no prueba. No depende de otros archivos del proyecto; solo usa numpy.

Construcción, para cada N0 par:
  z = ⌈N0^{1/4}⌉ (se criba por los primos < z) y Λ(p) = log p.
  Pares de Goldbach {s, N0 − s} con s ≤ N0/2. De cada par se quita un miembro: el pequeño si s < z, y si no uno al azar
  (semilla fija). Q es el conjunto de los quitados.
  E = {p < N0 primo : N0 − p compuesto y z-áspero}. La masa quitada se compensa tramo a tramo, con 64 tramos iguales
  de [0, N0): ρ_b = Λ(Q ∩ b)/Λ(E ∩ b).
  w = Λ fuera de Q ∪ E; w = 0 en Q; w = (1 + ρ_b)·Λ en E.
  Por construcción, G_w(N0) = 0. Para todo d > 1 cuyos primos son < z, Σ_{p: d | N0−p} w(p) = Σ_{p: d | N0−p} Λ(p),
  porque ningún p del soporte de Δ = w − Λ tiene un primo < z en N0 − p. Para d = 1 la masa también coincide.
Mediciones:
  S1  certificado de exactitud, y comprobación directa en los d ≤ 10⁴ cuyos primos son < z;
  S2  G_w(N) para todo N par ≤ 2N0, y R_w/R en [N0/2, 3N0/2];
  S3  clases mod q < z (suma tipo BV de Δ frente a la de los primos);
  S4  clases N0 mod ℓ, con ℓ primo en [z, √N0];
  S5  clases N mod ℓ, para N = N0 ± 2k (k = 1..10);
  descriptivo: sumas de paridad y objetivo de la criba con primos reales.
Uso:
  uv run --system-certs --no-project --with numpy python -I -u rigidez_un_fallo_claude_code.py [salida]
  uv run --system-certs --no-project --with numpy python -I -u rigidez_un_fallo_claude_code.py --calibracion N0
"""
import sys, math, time
import numpy as np

SEED = 20261221
NB = 64
OFICIALES = [4000000, 4000002, 4000004]
DMAX = 10000
UMBRALES = {"rho": 1.5, "rw_min": 0.85, "rw_max": 1.15, "s3": 1.5, "s4_frac": 0.90, "s4": 3.0, "s5": 1.0}  # del pre-registro

args = sys.argv[1:]
CAL = None
OUTPATH = None
if args and args[0] == "--calibracion":
    CAL = int(args[1])
elif args:
    OUTPATH = args[0]
OUT = open(OUTPATH, "w", encoding="utf-8") if OUTPATH else None


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if OUT:
        OUT.write(s + "\n")
        OUT.flush()


def criba_spf(M):
    spf = np.zeros(M + 1, dtype=np.int32)
    for p in range(2, math.isqrt(M) + 1):
        if spf[p] == 0:
            v = spf[p * p::p]
            v[v == 0] = p
    i = np.nonzero(spf == 0)[0]
    spf[i] = i
    spf[0] = 0
    spf[1] = 1
    return spf


def omega(spf, M):
    m = np.arange(M + 1, dtype=np.int64)
    om = np.zeros(M + 1, dtype=np.int16)
    idx = np.nonzero(m > 1)[0]
    while idx.size:
        m[idx] //= spf[m[idx]]
        om[idx] += 1
        idx = idx[m[idx] > 1]
    return om


def autoconv(a, L):
    F = np.fft.rfft(a, L)
    F *= F
    return np.fft.irfft(F, L)


def raiz4_sup(N):
    z = math.isqrt(math.isqrt(N))
    while z ** 4 < N:
        z += 1
    return z


def analiza(N0, spf, om, isP):
    t0 = time.time()
    M = 2 * N0
    z = raiz4_sup(N0)
    raiz = math.isqrt(N0)
    P = np.nonzero(isP[:M + 1])[0]
    Lam = np.zeros(M + 1)
    Lam[P] = np.log(P)
    Pm = P[P < N0]
    th = float(Lam[Pm].sum())
    s = P[P <= N0 // 2]
    s = s[isP[N0 - s]]
    l = N0 - s
    rng = np.random.default_rng(SEED)
    bit = rng.integers(0, 2, size=s.size)
    quita = np.unique(np.where(s < z, s, np.where(bit == 0, s, l)))
    nn = N0 - Pm
    E = Pm[(nn >= 2) & (~isP[nn]) & (spf[nn] >= z)]
    bQ = (quita.astype(np.int64) * NB) // N0
    bE = (E.astype(np.int64) * NB) // N0
    mQ = np.bincount(bQ, weights=Lam[quita], minlength=NB)
    mE = np.bincount(bE, weights=Lam[E], minlength=NB)
    assert (mE > 0).all(), "tramo sin compensación"
    rho = mQ / mE
    w = Lam.copy()
    w[quita] = 0.0
    w[E] = Lam[E] * (1.0 + rho[bE])
    D = w[:N0] - Lam[:N0]
    sop = np.nonzero(D)[0]
    val = D[sop]
    r = {"N0": N0, "z": z, "pares": int(s.size), "Q": int(quita.size), "E": int(E.size),
         "rho_min": float(rho.min()), "rho_max": float(rho.max()), "rho_med": float(np.median(rho)),
         "masaQ_rel": float(mQ.sum() / th)}
    # S1 exactitud
    rr = N0 - sop
    r["cert"] = bool((rr >= 2).all() and (spf[rr] >= z).all())
    r["sumD_rel"] = abs(float(val.sum())) / th
    peqs = [p for p in range(2, z) if isP[p]]
    maxd = 0.0
    nd = 0
    for d in range(2, DMAX + 1):
        m_ = d
        for p in peqs:
            while m_ % p == 0:
                m_ //= p
        if m_ != 1:
            continue
        nd += 1
        sel = (rr % d == 0)
        if sel.any():
            maxd = max(maxd, abs(float(val[sel].sum())))
    r["nd"] = nd
    r["maxd"] = maxd
    # S2 G_w(N) para todo N par
    r["Gw_N0_directo"] = int(((w[Pm] > 0) & (w[N0 - Pm] > 0)).sum())
    L = 1 << (2 * M + 1).bit_length()
    Gw = np.rint(autoconv((w > 0).astype(np.float64), L)[:M + 1]).astype(np.int64)
    Gr = np.rint(autoconv(isP[:M + 1].astype(np.float64), L)[:M + 1]).astype(np.int64)
    Rw = autoconv(w, L)[:M + 1].copy()
    R = autoconv(Lam, L)[:M + 1].copy()
    Ns = np.arange(4, M + 1, 2)
    nlo = raiz + (raiz % 2)
    r["goldbach_real_hasta_2N0"] = bool((Gr[Ns] > 0).all())
    nodeg = Ns[(Ns >= nlo) & (Ns != N0)]
    r["fallos_nodeg"] = [int(x) for x in nodeg[Gw[nodeg] == 0]]
    r["Gw_N0_conv"] = int(Gw[N0])
    deg = Ns[Ns < nlo]
    r["fallos_deg"] = [int(x) for x in deg[Gw[deg] == 0]]
    r["nlo"] = int(nlo)
    W = Ns[(Ns >= N0 // 2) & (Ns <= 3 * N0 // 2) & (Ns != N0)]
    rat = Rw[W] / R[W]
    r["RwR_min"] = float(rat.min())
    r["RwR_max"] = float(rat.max())
    r["RwR_N0"] = float(Rw[N0] / R[N0])
    del Gw, Gr, Rw, R
    # S3 clases mod q < z
    BD = BL = 0.0
    for q in range(2, z):
        cD = np.bincount(sop % q, weights=val, minlength=q)
        cL = np.bincount(Pm % q, weights=Lam[Pm], minlength=q)
        cop = np.array([math.gcd(a, q) == 1 for a in range(q)])
        phi = int(cop.sum())
        BD += float(np.abs(cD[cop]).max())
        BL += float(np.abs(cL[cop] - th / phi).max())
    r["S3_BD"] = BD
    r["S3_BL"] = BL
    r["S3_ratio"] = BD / BL
    # S4 y S5: clases mod ℓ primo en [z, √N0]
    ells = [x for x in range(z, raiz + 1) if isP[x]]
    cDs = {}
    cLs = {}
    for e in ells:
        cDs[e] = np.bincount(sop % e, weights=val, minlength=e)
        cLs[e] = np.bincount(Pm % e, weights=Lam[Pm], minlength=e)

    def B(N):
        bd = bl = 0.0
        pos = tot = 0
        for e in ells:
            if N % e == 0:
                continue
            a = N % e
            dv = float(cDs[e][a])
            bd += abs(dv)
            bl += abs(float(cLs[e][a]) - th / (e - 1))
            tot += 1
            pos += dv > 0
        return bd, bl, pos, tot

    bd, bl, pos, tot = B(N0)
    r["n_ell"] = len(ells)
    r["S4_ell_usados"] = tot
    r["S4_frac_pos"] = pos / tot
    r["S4_BD"] = bd
    r["S4_BL"] = bl
    r["S4_ratio"] = bd / bl
    rats = []
    for k in range(1, 11):
        for N in (N0 - 2 * k, N0 + 2 * k):
            bd_, bl_, _, _ = B(N)
            rats.append(bd_ / bl_)
    r["S5_ratio_max"] = max(rats)
    r["S5_ratio_med"] = float(np.median(rats))
    r["S5_ratio_min"] = min(rats)
    # descriptivo: paridad
    lam = 1 - 2 * (om[nn].astype(np.int64) & 1)
    rough = (nn >= 2) & (spf[nn] >= z)
    r["par_Lam_rel"] = float((Lam[Pm] * lam * rough).sum()) / th
    r["par_w_rel"] = float((w[Pm] * lam * rough).sum()) / th
    r["obj_criba_w_rel"] = float((w[Pm] * isP[nn]).sum()) / th
    r["obj_criba_Lam_rel"] = float((Lam[Pm] * isP[nn]).sum()) / th
    r["t"] = time.time() - t0
    return r


def muestra(r):
    say(f"\n== N0 = {r['N0']}  (z = {r['z']}, primos < z cribados; tiempo {r['t']:.1f} s)")
    say(f"  pares de Goldbach {r['pares']}; quitados |Q| = {r['Q']}; compensación |E| = {r['E']}; "
        f"masa(Q)/θ = {r['masaQ_rel']:.5f}")
    say(f"  ρ por tramo: mín {r['rho_min']:.4f}, mediana {r['rho_med']:.4f}, máx {r['rho_max']:.4f}")
    say(f"  S1 certificado (N0 − p sin primos < z en todo el soporte de Δ): {r['cert']}; |ΣΔ|/θ = {r['sumD_rel']:.2e}; "
        f"{r['nd']} módulos d ≤ {DMAX} con primos < z, máx |Σ_(d | N0−p) Δ| = {r['maxd']}")
    say(f"  S2 G_w(N0): directo {r['Gw_N0_directo']}, convolución {r['Gw_N0_conv']}; Goldbach real verificado hasta 2N0: "
        f"{r['goldbach_real_hasta_2N0']}")
    say(f"     fallos de G_w en N par ∈ [{r['nlo']}, 2N0], N ≠ N0: {r['fallos_nodeg']}")
    say(f"     fallos en la zona degenerada N < {r['nlo']} (descriptivo): {r['fallos_deg']}")
    say(f"     R_w/R en [N0/2, 3N0/2] sin N0: mín {r['RwR_min']:.4f}, máx {r['RwR_max']:.4f}; en N0: {r['RwR_N0']:.4f}")
    say(f"  S3 clases mod q < z: Σ_q máx_a |Δ| = {r['S3_BD']:.1f} frente a primos {r['S3_BL']:.1f}; "
        f"cociente {r['S3_ratio']:.4f}")
    say(f"  S4 clases N0 mod ℓ, ℓ primo en [z, √N0] ({r['S4_ell_usados']} de {r['n_ell']} ℓ, sin ℓ | N0): "
        f"fracción con Δ > 0 = {r['S4_frac_pos']:.4f}; Σ|Δ| = {r['S4_BD']:.1f} frente a primos {r['S4_BL']:.1f}; "
        f"cociente {r['S4_ratio']:.4f}")
    say(f"  S5 clases N mod ℓ, N = N0 ± 2k (20 valores): cociente mín {r['S5_ratio_min']:.4f}, "
        f"mediana {r['S5_ratio_med']:.4f}, máx {r['S5_ratio_max']:.4f}")
    say(f"  descriptivo, sumas de paridad Σ_p w(p)·λ(N0−p)·1_áspero/θ: primos {r['par_Lam_rel']:+.5f}, "
        f"modelo {r['par_w_rel']:+.5f}")
    say(f"  descriptivo, objetivo de la criba con primos reales Σ_p w(p)·1_P(N0−p)/θ: primos {r['obj_criba_Lam_rel']:.5f}, "
        f"modelo {r['obj_criba_w_rel']:.5f}")


def main():
    lista = [CAL] if CAL else OFICIALES
    if not CAL:
        assert UMBRALES is not None, "faltan los umbrales del pre-registro"
    say("Rigidez de Goldbach: modelo de pseudoprimos con un único fallo en N0 (reasignación exacta).")
    say("Claude Code (claude-opus-5-5), 2026-12-21. [N] evidencia numérica, no prueba.")
    say("Modo: " + ("CALIBRACIÓN (no oficial)" if CAL else "OFICIAL") + f"; N0 = {lista}; semilla {SEED}; {NB} tramos")
    Mx = 2 * max(lista)
    t = time.time()
    spf = criba_spf(Mx)
    isP = (spf == np.arange(Mx + 1, dtype=np.int32))
    isP[:2] = False
    om = omega(spf, max(lista))
    say(f"criba hasta {Mx}: {time.time() - t:.1f} s")
    res = []
    for N0 in lista:
        r = analiza(N0, spf, om, isP)
        muestra(r)
        res.append(r)
    if CAL:
        return
    U = UMBRALES
    say("\n== Predicciones pre-registradas (deben valer en los tres N0)")
    def todas(f):
        return all(f(r) for r in res)
    P = [
        ("P0  máx_b ρ_b ≤ %.2f (w ≤ %.2f·Λ)" % (U["rho"], 1 + U["rho"]), todas(lambda r: r["rho_max"] <= U["rho"])),
        ("P1  control: G_w(N0) = 0, certificado de exactitud, |ΣΔ|/θ ≤ 1e−9, Σ_(d|N0−p) Δ = 0 en los d de prueba",
         todas(lambda r: r["Gw_N0_directo"] == 0 and r["Gw_N0_conv"] == 0 and r["cert"] and r["sumD_rel"] <= 1e-9
               and r["maxd"] == 0.0)),
        ("P2  ningún otro fallo en N ∈ [√N0, 2N0]; R_w/R ∈ [%.2f, %.2f] en [N0/2, 3N0/2]" % (U["rw_min"], U["rw_max"]),
         todas(lambda r: r["fallos_nodeg"] == [] and r["RwR_min"] >= U["rw_min"] and r["RwR_max"] <= U["rw_max"])),
        ("P3  clases mod q < z: cociente Δ/primos ≤ %.2f" % U["s3"], todas(lambda r: r["S3_ratio"] <= U["s3"])),
        ("P4  clases N0 mod ℓ ∈ [z, √N0]: fracción Δ > 0 ≥ %.2f y cociente ≥ %.2f" % (U["s4_frac"], U["s4"]),
         todas(lambda r: r["S4_frac_pos"] >= U["s4_frac"] and r["S4_ratio"] >= U["s4"])),
        ("P5  clases N mod ℓ, N = N0 ± 2k: cociente máximo ≤ %.2f" % U["s5"],
         todas(lambda r: r["S5_ratio_max"] <= U["s5"])),
    ]
    for nombre, ok in P:
        say(("PASA  " if ok else "FALLA ") + nombre)
    say("\nNo se demuestra Goldbach. El modelo no son los primos: es un universo de pseudoprimos que cumple las "
        "estadísticas medidas.")


main()
if OUT:
    OUT.close()
