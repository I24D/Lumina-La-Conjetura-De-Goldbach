#!/usr/bin/env python3
"""Exact exterior-down graph experiment for LOC-flat.

Independent implementation from the definitions in docs 148-149.
No floating-point arithmetic is used for lambda, layer membership, phi,
charges, flow capacities, or matching.

Graph:
  V = {n subset Pc : lambda(n) >= L} = complement of S.
  Hasse edges n -> n/p whenever n/p is also in V.
  Positive J nodes are sources; negative J nodes are sinks.
  This graph deliberately includes nodes outside U.

The script:
  1. checks the principal-divisor identity for selected small levels;
  2. checks exact max-flow saturation on selected levels;
  3. runs a deterministic scarce-first divisor matching on 399 random
     nonempty levels for 26 <= z <= 53.

The random sweep is measurement, not a theorem.
"""
from collections import Counter
from fractions import Fraction
from math import isqrt, prod
import random


def primes_lt(z):
    out = []
    for p in range(5, z):
        if all(p % q for q in range(2, isqrt(p) + 1)):
            out.append(p)
    return out


def build_level(z, L):
    """Build Pc, S, C, U, phi, and the full-lattice J exactly."""
    allow = primes_lt(z)
    pc = [p for p in allow if p ** 3 < L]
    k = len(pc)
    N = 1 << k
    full = N - 1

    products = [1] * N
    phi = [1] * N
    pop = [0] * N
    A = [0] * N
    B = [0] * N
    lam = [1] * N

    # Exact positional lambda recurrence from doc 149.
    for mask in range(1, N):
        i = mask.bit_length() - 1
        rest = mask ^ (1 << i)
        p = pc[i]
        products[mask] = products[rest] * p
        phi[mask] = phi[rest] * (p - 1)
        pop[mask] = pop[rest] + 1
        A[mask] = max(p ** 3, p * B[rest])
        B[mask] = p * A[rest]
        lam[mask] = max(products[mask], A[mask])

    S = [value < L for value in lam]

    # Exact layer predicate (doc 148).
    Pi_full = Fraction(1)
    for p in allow:
        Pi_full *= Fraction(p - 2, p - 1)

    pc_index = {p: i for i, p in enumerate(pc)}
    C = []
    for mask in range(1, N):
        r = products[mask]
        if z * r > L or z ** 3 * r * r <= L * L or lam[mask] >= L:
            continue

        Pi = Pi_full
        for i, p in enumerate(pc):
            if (mask >> i) & 1:
                Pi /= Fraction(p - 2, p - 1)
        if Pi >= Fraction(1, 2):
            continue

        s1 = None
        for p in allow:
            i = pc_index.get(p)
            if i is None or not ((mask >> i) & 1):
                s1 = p
                break
        if s1 is None or r * s1 ** 3 >= L:
            continue
        C.append(mask)

    Cset = set(C)

    # U is the upward closure of C.
    U = [False] * N
    for c in C:
        free = full ^ c
        sub = free
        while True:
            U[c | sub] = True
            if sub == 0:
                break
            sub = (sub - 1) & free

    # f(d) = mu(d) * 1_{d notin S}; zeta(f) = sum_{d|n} f(d).
    f = [0] * N
    for d in range(N):
        if not S[d]:
            f[d] = -1 if pop[d] & 1 else 1

    zeta_f = f.copy()
    for i in range(k):
        bit = 1 << i
        for n in range(N):
            if n & bit:
                zeta_f[n] += zeta_f[n ^ bit]

    # (f * 1_C)(n) = sum_{c|n,c in C} f(n/c).
    layer_convolution = [0] * N
    for c in C:
        free = full ^ c
        sub = free
        while True:
            layer_convolution[c | sub] += f[sub]
            if sub == 0:
                break
            sub = (sub - 1) & free

    # J = f*1 - f - f*1_C, for every node of the full Pc lattice.
    J = [
        zeta_f[n] - f[n] - layer_convolution[n]
        for n in range(N)
    ]

    Phi = prod(p - 1 for p in pc)
    return {
        "z": z, "L": L, "allow": allow, "pc": pc, "k": k, "N": N,
        "products": products, "phi": phi, "pop": pop, "lambda": lam,
        "S": S, "C": C, "Cset": Cset, "U": U, "J": J, "Phi": Phi,
    }


def add_edge(graph, u, v, capacity):
    graph[u].append([v, capacity, len(graph[v])])
    graph[v].append([u, 0, len(graph[u]) - 1])


def dinic(vertex_count, edges, source, sink):
    graph = [[] for _ in range(vertex_count)]
    for u, v, capacity in edges:
        add_edge(graph, u, v, capacity)

    total = 0
    while True:
        level = [-1] * vertex_count
        level[source] = 0
        from collections import deque
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v, cap, _ in graph[u]:
                if cap > 0 and level[v] < 0:
                    level[v] = level[u] + 1
                    queue.append(v)
        if level[sink] < 0:
            break

        cursor = [0] * vertex_count

        def send(u, amount):
            if u == sink:
                return amount
            while cursor[u] < len(graph[u]):
                edge = graph[u][cursor[u]]
                v, cap, rev = edge
                if cap > 0 and level[v] == level[u] + 1:
                    pushed = send(v, min(amount, cap))
                    if pushed:
                        edge[1] -= pushed
                        graph[v][rev][1] += pushed
                        return pushed
                cursor[u] += 1
            return 0

        while True:
            pushed = send(source, 10 ** 100)
            if not pushed:
                break
            total += pushed
    return total


def full_exterior_flow(level):
    """All positive J nodes source to all negative J nodes in V=Pc\\S."""
    N = level["N"]
    S, J = level["S"], level["J"]
    phi, pc, Phi = level["phi"], level["pc"], level["Phi"]
    source = 2 * N
    sink = source + 1
    vertex_count = sink + 1
    infinity = 10 ** 100
    edges = []
    supply = 0
    demand = 0

    for n in range(1, N):
        if S[n]:
            continue
        inside = 2 * n
        outside = inside + 1
        edges.append((inside, outside, infinity))

        if J[n] > 0:
            amount = J[n] * (Phi // phi[n])
            edges.append((source, inside, amount))
            supply += amount
        elif J[n] < 0:
            amount = (-J[n]) * (Phi // phi[n])
            edges.append((outside, sink, amount))
            demand += amount

        for i in range(len(pc)):
            bit = 1 << i
            if n & bit:
                child = n ^ bit
                if not S[child]:
                    edges.append((outside, 2 * child, infinity))

    flow = dinic(vertex_count, edges, source, sink)
    return {
        "flow": flow, "supply": supply, "demand": demand,
        "deficit": supply - flow, "Phi": Phi,
        "vertices": vertex_count, "edges": len(edges),
    }


def verify_principal_identity(level):
    """Verify H(n)=sum_{e|n,e>1,e notin C} F(n/e)/phi(e) for all n."""
    N, k = level["N"], level["k"]
    Phi = level["Phi"]
    S, J, phi, pop = level["S"], level["J"], level["phi"], level["pop"]
    Cset = level["Cset"]

    f_scaled = [
        (0 if S[d] else (-1 if pop[d] & 1 else 1) * (Phi // phi[d]))
        for d in range(N)
    ]
    F_scaled = f_scaled.copy()
    for i in range(k):
        bit = 1 << i
        for n in range(N):
            if n & bit:
                F_scaled[n] += F_scaled[n ^ bit]

    H_scaled = [J[n] * (Phi // phi[n]) for n in range(N)]
    for i in range(k):
        bit = 1 << i
        for n in range(N):
            if n & bit:
                H_scaled[n] += H_scaled[n ^ bit]

    if any(value > 0 for value in F_scaled):
        return False, "F(v)>0"

    for n in range(N):
        rhs = 0
        e = n
        while e:
            if e not in Cset:
                divisor_phi = phi[e]
                numerator = F_scaled[n ^ e]
                if numerator % divisor_phi:
                    return False, "nonintegral scaled summand"
                rhs += numerator // divisor_phi
            e = (e - 1) & n
        if rhs != H_scaled[n]:
            return False, ("identity mismatch", n, rhs, H_scaled[n])
    return True, "all masks exact"


def nearest_negative_distance(level, n):
    """Smallest number of prime deletions to a negative-J node outside S."""
    N = level["N"]
    S, J, pop = level["S"], level["J"], level["pop"]
    best = None
    d = n
    while True:
        if d and not S[d] and J[d] < 0:
            distance = pop[n] - pop[d]
            if best is None or distance < best:
                best = distance
        if d == 0:
            break
        d = (d - 1) & n
    return best


def greedy_target_matching(level):
    """One sink per target source; all negative non-S divisors are eligible."""
    N = level["N"]
    S, U, J = level["S"], level["U"], level["J"]
    phi, pop, Phi = level["phi"], level["pop"], level["Phi"]

    sources = [
        n for n in range(1, N)
        if U[n] and not S[n] and J[n] > 0
    ]
    sinks = {
        m: (-J[m]) * (Phi // phi[m])
        for m in range(1, N)
        if not S[m] and J[m] < 0
    }
    demand = {
        n: J[n] * (Phi // phi[n])
        for n in sources
    }

    candidates = {}
    distance_histogram = Counter()
    for n in sources:
        arr = []
        d = n
        while True:
            if d in sinks:
                arr.append((pop[n] - pop[d], -sinks[d], d))
            if d == 0:
                break
            d = (d - 1) & n
        arr.sort()
        candidates[n] = arr
        if not arr:
            return False, {"kind": "no negative divisor", "source": level["products"][n]}
        distance_histogram[arr[0][0]] += 1

    # Scarce sources first; then larger demand.
    sources.sort(key=lambda n: (len(candidates[n]), -demand[n], -pop[n], n))
    remaining = dict(sinks)
    assignment = {}

    for n in sources:
        chosen = None
        for distance, negative_capacity, m in candidates[n]:
            if remaining[m] >= demand[n]:
                chosen = m
                break
        if chosen is None:
            return False, {
                "kind": "capacity failure",
                "source": level["products"][n],
                "eligible_sinks": len(candidates[n]),
            }
        remaining[chosen] -= demand[n]
        assignment[n] = chosen

    max_utilization = Fraction(0)
    used_sinks = 0
    max_distance = 0
    for n, m in assignment.items():
        max_distance = max(max_distance, pop[n] - pop[m])
    for m, original_capacity in sinks.items():
        used = original_capacity - remaining[m]
        if used:
            used_sinks += 1
            max_utilization = max(max_utilization, Fraction(used, original_capacity))

    return True, {
        "sources": len(sources),
        "used_sinks": used_sinks,
        "max_utilization": max_utilization,
        "max_distance": max_distance,
        "nearest_distance_histogram": dict(sorted(distance_histogram.items())),
    }


def prime_sum(z):
    return sum((Fraction(1, p - 1) for p in primes_lt(z)), Fraction(0))


def run_random_batch():
    rng = random.Random(20261204)
    levels = 0
    sources = 0
    failures = []
    max_utilization = Fraction(0)
    max_distance = 0
    nearest_histogram = Counter()

    for z in range(26, 54):
        for _ in range(20):
            L = rng.randint(z * z, z ** 4)
            level = build_level(z, L)
            if not level["C"]:
                continue
            levels += 1
            ok, result = greedy_target_matching(level)
            if not ok:
                failures.append((z, L, result))
                continue
            sources += result["sources"]
            max_utilization = max(max_utilization, result["max_utilization"])
            max_distance = max(max_distance, result["max_distance"])
            nearest_histogram.update(result["nearest_distance_histogram"])

    return {
        "nonempty_levels": levels,
        "positive_U_sources": sources,
        "failures": len(failures),
        "failure_examples": failures[:5],
        "max_sink_utilization": max_utilization,
        "max_distance": max_distance,
        "nearest_distance_histogram": dict(sorted(nearest_histogram.items())),
    }


def main():
    print("G(71) =", prime_sum(71), float(prime_sum(71)))
    print("G(72) =", prime_sum(72), float(prime_sum(72)))

    flow_levels = [
        (47, 568067), (49, 699126), (53, 21289842),
        (38, 23486376), (43, 427749), (43, 521362),
        (43, 946039268), (61, 302215487), (71, 214122630),
    ]
    for z, L in flow_levels:
        level = build_level(z, L)
        result = full_exterior_flow(level)
        print("FULL_EXTERIOR_FLOW", (z, L), result)
        assert result["deficit"] == 0

    for z, L in [(47, 568067), (49, 699126), (53, 21289842)]:
        level = build_level(z, L)
        ok, message = verify_principal_identity(level)
        print("PRINCIPAL_IDENTITY", (z, L), ok, message)
        assert ok

    print("RANDOM_GREEDY_BATCH", run_random_batch())


if __name__ == "__main__":
    main()
