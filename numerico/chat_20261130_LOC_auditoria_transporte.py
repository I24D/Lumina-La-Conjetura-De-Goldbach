#!/usr/bin/env python3
"""Independent exact audit of doc 152 transport graphs.

Builds the doc-148 layer from its predicates using Fraction/integer arithmetic.
Compares:
  (1) one-prime bipartite matching (no forwarding),
  (2) all-proper-divisor bipartite matching (shortcut graph),
  (3) transshipment on the immediate one-prime downward DAG.
No numpy, floats, or Muse scripts are used.
"""
from fractions import Fraction
from math import isqrt, prod
from collections import deque

LEVELS = [
    (37, 677876), (41, 518376), (43, 427749),
    (43, 521362), (43, 946039268), (49, 699126),
]
WITNESS_N = 19605131


def primes_below(z):
    out = []
    for p in range(5, z):
        if all(p % q for q in range(2, isqrt(p) + 1)):
            out.append(p)
    return out


def divisors(mask):
    d = mask
    while True:
        yield d
        if d == 0:
            break
        d = (d - 1) & mask


def build_level(z, L):
    allow = primes_below(z)
    pc = [p for p in allow if p ** 3 < L]
    k = len(pc)
    N = 1 << k
    full = N - 1

    products = [1] * N
    lambdas = [1] * N
    phi = [1] * N
    omega = [0] * N
    for m in range(1, N):
        i = m.bit_length() - 1
        rest = m ^ (1 << i)
        p = pc[i]
        products[m] = products[rest] * p
        phi[m] = phi[rest] * (p - 1)
        omega[m] = omega[rest] + 1
        desc = [pc[j] for j in range(k) if (m >> j) & 1]
        desc.sort(reverse=True)
        P = 1
        lam = products[m]
        for pos, x in enumerate(desc, start=1):
            P *= x
            if pos % 2:
                lam = max(lam, x * x * P)
        lambdas[m] = lam

    S = [v < L for v in lambdas]

    C = []
    for m in range(1, N):
        r = products[m]
        if z * r > L or z ** 3 * r * r <= L * L or lambdas[m] >= L:
            continue
        Pi = Fraction(1)
        for p in allow:
            if p not in pc or not ((m >> pc.index(p)) & 1):
                # For r subset Pc, every allow prime not in r remains in Pi_z.
                Pi *= Fraction(p - 2, p - 1)
        if Pi >= Fraction(1, 2):
            continue
        s1 = next((p for p in allow if p not in pc or not ((m >> pc.index(p)) & 1)), None)
        if s1 is None or r * s1 ** 3 >= L:
            continue
        C.append(m)

    U = [False] * N
    for c in C:
        for n in range(N):
            if (n & c) == c:
                U[n] = True

    boundary = []
    for b in range(1, N):
        if not S[b]:
            low = b & -b
            if S[b ^ low]:
                boundary.append(b)

    by_min = [[] for _ in range(k)]
    for b in boundary:
        by_min[(b & -b).bit_length() - 1].append(b)

    nodes = [n for n in range(1, N) if U[n] and not S[n]]
    K = [0] * N
    Pload = [0] * N
    Qload = [0] * N
    for n in nodes:
        imin = (n & -n).bit_length() - 1
        K[n] = sum(1 for b in by_min[imin] if (b & n) == b)
        Pload[n] = int(omega[n] % 2 == 1)
        Qload[n] = int(omega[n] % 2 == 0)
        for c in C:
            if (n & c) == c:
                d = n ^ c
                if not S[d]:
                    if omega[d] % 2:
                        Pload[n] += 1
                    else:
                        Qload[n] += 1

    J = [Pload[n] - Qload[n] - K[n] for n in range(N)]
    return {
        "z": z, "L": L, "allow": allow, "pc": pc, "N": N,
        "products": products, "lambda": lambdas, "phi": phi,
        "omega": omega, "S": S, "C": C, "U": U,
        "boundary": boundary, "nodes": nodes,
        "K": K, "P": Pload, "Q": Qload, "J": J,
    }


def maxflow(vertex_count, edges, source, sink):
    graph = [[] for _ in range(vertex_count)]

    def add_edge(u, v, cap):
        graph[u].append([v, cap, len(graph[v])])
        graph[v].append([u, 0, len(graph[u]) - 1])

    for u, v, cap in edges:
        add_edge(u, v, cap)

    total = 0
    while True:
        level = [-1] * vertex_count
        level[source] = 0
        q = deque([source])
        while q:
            u = q.popleft()
            for v, cap, rev in graph[u]:
                if cap and level[v] < 0:
                    level[v] = level[u] + 1
                    q.append(v)
        if level[sink] < 0:
            break
        it = [0] * vertex_count

        def dfs(u, f):
            if u == sink:
                return f
            while it[u] < len(graph[u]):
                e = graph[u][it[u]]
                v, cap, rev = e
                if cap and level[v] == level[u] + 1:
                    pushed = dfs(v, min(f, cap))
                    if pushed:
                        e[1] -= pushed
                        graph[v][rev][1] += pushed
                        return pushed
                it[u] += 1
            return 0

        while True:
            pushed = dfs(source, 10 ** 200)
            if not pushed:
                break
            total += pushed
    return total


def complete_bipartite_flow(LV, graph_type):
    nodes = LV["nodes"]
    pc = LV["pc"]
    Phi = prod(p - 1 for p in pc)
    idxL = {n: i + 1 for i, n in enumerate(nodes)}
    idxR = {n: 1 + len(nodes) + i for i, n in enumerate(nodes)}
    source = 0
    sink = 1 + 2 * len(nodes)
    edges = []
    total_supply = 0
    for n in nodes:
        supply = LV["P"][n] * (Phi // LV["phi"][n])
        total_supply += supply
        if supply:
            edges.append((source, idxL[n], supply))
        # Local cancellation is represented by the self edge.
        edges.append((idxL[n], idxR[n], total_supply + Phi + 1))
        if graph_type == "immediate":
            dests = (n ^ (1 << i) for i in range(len(pc)) if (n >> i) & 1)
        else:
            dests = (m for m in divisors(n) if m != n)
        for m in dests:
            if m in idxR:
                edges.append((idxL[n], idxR[m], 10 ** 200))
    for m in nodes:
        cap = (LV["Q"][m] + LV["K"][m]) * (Phi // LV["phi"][m])
        if cap:
            edges.append((idxR[m], sink, cap))
    flow = maxflow(sink + 1, edges, source, sink)
    return flow, total_supply


def residual_bipartite_flow(LV, graph_type):
    pc = LV["pc"]
    Phi = prod(p - 1 for p in pc)
    srcs = [n for n in LV["nodes"] if LV["J"][n] > 0]
    dsts = [n for n in LV["nodes"] if LV["J"][n] < 0]
    idxL = {n: i + 1 for i, n in enumerate(srcs)}
    idxR = {n: 1 + len(srcs) + i for i, n in enumerate(dsts)}
    source = 0
    sink = 1 + len(srcs) + len(dsts)
    edges = []
    total_supply = 0
    for n in srcs:
        supply = LV["J"][n] * (Phi // LV["phi"][n])
        total_supply += supply
        edges.append((source, idxL[n], supply))
        if graph_type == "immediate":
            dests_n = (n ^ (1 << i) for i in range(len(pc)) if (n >> i) & 1)
        else:
            dests_n = (m for m in divisors(n) if m != n)
        for m in dests_n:
            if m in idxR:
                edges.append((idxL[n], idxR[m], 10 ** 200))
    for m in dsts:
        cap = (-LV["J"][m]) * (Phi // LV["phi"][m])
        edges.append((idxR[m], sink, cap))
    return maxflow(sink + 1, edges, source, sink), total_supply


def downward_dag_transshipment(LV):
    pc = LV["pc"]
    Phi = prod(p - 1 for p in pc)
    nodes = LV["nodes"]
    idx = {n: i + 1 for i, n in enumerate(nodes)}
    source = 0
    sink = len(nodes) + 1
    edges = []
    total_supply = 0
    for n in nodes:
        J = LV["J"][n]
        if J > 0:
            supply = J * (Phi // LV["phi"][n])
            total_supply += supply
            edges.append((source, idx[n], supply))
        elif J < 0:
            edges.append((idx[n], sink, (-J) * (Phi // LV["phi"][n])))
        for i in range(len(pc)):
            if (n >> i) & 1:
                m = n ^ (1 << i)
                if m in idx:
                    edges.append((idx[n], idx[m], 10 ** 200))
    return maxflow(sink + 1, edges, source, sink), total_supply


def audit_witness(LV):
    pc = LV["pc"]
    n = next((m for m in LV["nodes"] if LV["products"][m] == WITNESS_N), None)
    if n is None:
        return None
    phi_n = LV["phi"][n]
    immediate = []
    for i, p in enumerate(pc):
        if (n >> i) & 1:
            m = n ^ (1 << i)
            immediate.append({
                "removed": p, "product": LV["products"][m],
                "in_U": LV["U"][m], "in_S": LV["S"][m],
                "P": LV["P"][m], "Q": LV["Q"][m],
                "K": LV["K"][m], "J": LV["J"][m],
            })
    lhs = Fraction(LV["P"][n], phi_n)
    neighborhood = {n}
    neighborhood.update(
        n ^ (1 << i) for i in range(len(pc))
        if (n >> i) & 1 and LV["U"][n ^ (1 << i)] and not LV["S"][n ^ (1 << i)]
    )
    rhs = sum(
        (Fraction(LV["Q"][m] + LV["K"][m], LV["phi"][m]) for m in neighborhood),
        Fraction(0)
    )
    negative_proper = [
        m for m in divisors(n)
        if m != n and LV["U"][m] and not LV["S"][m] and LV["J"][m] < 0
    ]
    neg_mass = sum(
        (Fraction(-LV["J"][m], LV["phi"][m]) for m in negative_proper),
        Fraction(0)
    )
    residual_source = Fraction(LV["J"][n], phi_n)
    return {
        "n": n, "product": WITNESS_N, "omega": LV["omega"][n],
        "lambda": LV["lambda"][n], "phi": phi_n,
        "P": LV["P"][n], "Q": LV["Q"][n], "K": LV["K"][n],
        "J": LV["J"][n], "lhs_Hall": lhs, "rhs_Hall": rhs,
        "immediate": immediate,
        "negative_proper_count": len(negative_proper),
        "negative_proper_products": [LV["products"][m] for m in negative_proper],
        "negative_proper_mass": neg_mass,
        "residual_source_mass": residual_source,
        "negative_to_source_ratio": neg_mass / residual_source,
    }


def main():
    for z, L in LEVELS:
        LV = build_level(z, L)
        complete_1 = complete_bipartite_flow(LV, "immediate")
        complete_all = complete_bipartite_flow(LV, "all")
        residual_1 = residual_bipartite_flow(LV, "immediate")
        residual_all = residual_bipartite_flow(LV, "all")
        dag = downward_dag_transshipment(LV)
        print({
            "level": (z, L), "Pc": len(LV["pc"]), "C": len(LV["C"]),
            "nodes": len(LV["nodes"]),
            "sources": sum(LV["J"][n] > 0 for n in LV["nodes"]),
            "sinks": sum(LV["J"][n] < 0 for n in LV["nodes"]),
            "complete_immediate": complete_1,
            "complete_all_divisors": complete_all,
            "residual_immediate": residual_1,
            "residual_all_divisors": residual_all,
            "one_prime_DAG_transshipment": dag,
        })
        if (z, L) == (49, 699126):
            w = audit_witness(LV)
            print("HALL_SINGLETON_WITNESS", w)
            assert w["P"] == 7 and w["Q"] == 1 and w["K"] == 0 and w["J"] == 6
            assert w["lhs_Hall"] == Fraction(7, 12773376)
            assert w["rhs_Hall"] == Fraction(1, 12773376)
            assert w["negative_proper_count"] == 10
            assert w["negative_to_source_ratio"] == 602
            assert complete_1[0] < complete_1[1]
            assert complete_all[0] == complete_all[1]
            assert residual_1[0] < residual_1[1]
            assert residual_all[0] == residual_all[1]
            assert dag[0] == dag[1]


if __name__ == "__main__":
    main()
