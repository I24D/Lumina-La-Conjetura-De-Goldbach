#!/usr/bin/env python3
"""Exact routing experiments for LOC-flat.

Imports the independent exact layer builder from
chat_20261130_LOC_auditoria_transporte.py.

Rule A (path-first):
  At a node n with J(n)>=0, delete the largest prime p for which n/p
  remains in U\\S. Continue until J<0. Send the full mass J(n)/phi(n)
  along that path. This allows intermediate nodes to forward flow.

Fallback B (divisor matching):
  If Rule A overloads a sink, build the full proper-divisor candidate
  sets. Process sources by fewest eligible sinks, then largest demand;
  assign each to the nearest sink with enough remaining capacity, breaking
  ties by larger capacity and then mask. All capacities are exact integers
  after scaling by Phi=prod_{p in Pc}(p-1).

All layer construction, weights, and capacity tests are exact. Random L
samples are empirical coverage only, not a theorem.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import prod
import random

try:
    from chat_20261130_LOC_auditoria_transporte import build_level, divisors
except ModuleNotFoundError:
    from numerico.chat_20261130_LOC_auditoria_transporte import build_level, divisors


DOC_LEVELS = [
    (37, 677876), (41, 518376), (43, 427749),
    (43, 521362), (43, 946039268), (49, 699126),
]


def path_first(LV):
    pc = LV["pc"]
    node_set = set(LV["nodes"])
    J = LV["J"]
    phi = LV["phi"]
    loads = defaultdict(Fraction)
    paths = {}
    for n in LV["nodes"]:
        if J[n] <= 0:
            continue
        cur = n
        path = [cur]
        while J[cur] >= 0:
            choices = []
            for i, p in enumerate(pc):
                if (cur >> i) & 1:
                    m = cur ^ (1 << i)
                    if m in node_set:
                        choices.append((p, m))
            if not choices:
                return False, {
                    "kind": "no_descending_step",
                    "source": LV["products"][n],
                    "path": [LV["products"][x] for x in path],
                }
            _, cur = max(choices)
            path.append(cur)
            if len(path) > len(pc) + 1:
                return False, {"kind": "cycle_guard", "source": LV["products"][n]}
        paths[n] = path
        loads[cur] += Fraction(J[n], phi[n])

    over = []
    max_ratio = Fraction(0)
    for sink, load in loads.items():
        cap = Fraction(-J[sink], phi[sink])
        ratio = load / cap
        max_ratio = max(max_ratio, ratio)
        if load > cap:
            over.append((sink, load, cap))
    if over:
        return False, {
            "kind": "sink_overflow",
            "paths": paths, "loads": loads, "over": over,
            "max_ratio": max_ratio,
        }
    return True, {
        "paths": paths, "loads": loads,
        "max_ratio": max_ratio,
        "length_hist": Counter(len(path) - 1 for path in paths.values()),
    }


def divisor_matching(LV):
    pc = LV["pc"]
    Phi = prod(p - 1 for p in pc)
    srcs = [n for n in LV["nodes"] if LV["J"][n] > 0]
    dsts = [n for n in LV["nodes"] if LV["J"][n] < 0]
    demands = {n: LV["J"][n] * (Phi // LV["phi"][n]) for n in srcs}
    caps = {m: (-LV["J"][m]) * (Phi // LV["phi"][m]) for m in dsts}

    candidates = {}
    for n in srcs:
        arr = []
        for m in divisors(n):
            if m == n or m not in caps:
                continue
            if caps[m] >= demands[n]:
                arr.append((LV["omega"][n] - LV["omega"][m], m, caps[m]))
        candidates[n] = arr

    srcs.sort(key=lambda n: (len(candidates[n]), -demands[n], n))
    remaining = dict(caps)
    assignment = {}
    for n in srcs:
        arr = sorted(candidates[n], key=lambda x: (x[0], -x[2], x[1]))
        chosen = None
        for distance, m, original_cap in arr:
            if remaining[m] >= demands[n]:
                chosen = m
                break
        if chosen is None:
            return False, {
                "kind": "greedy_matching_failed",
                "source": LV["products"][n],
                "eligible_sinks": [
                    LV["products"][m] for _, m, _ in arr
                ],
            }
        remaining[chosen] -= demands[n]
        assignment[n] = chosen

    used = []
    for m, cap in caps.items():
        load = cap - remaining[m]
        if load:
            used.append((Fraction(load, cap), m, load, cap))
    max_ratio = max((x[0] for x in used), default=Fraction(0))
    return True, {
        "assignment": assignment,
        "remaining": remaining,
        "used": used,
        "max_ratio": max_ratio,
        "max_distance": max(
            (LV["omega"][n] - LV["omega"][m] for n, m in assignment.items()),
            default=0,
        ),
    }


def hybrid(LV):
    ok, result = path_first(LV)
    if ok:
        return True, {"method": "largest-admissible path", **result}
    fallback_ok, fallback = divisor_matching(LV)
    if fallback_ok:
        return True, {"method": "divisor matching fallback", **fallback,
                      "path_issue": result["kind"]}
    return False, {"path": result, "fallback": fallback}


def run_batch(seed, repetitions):
    random.seed(seed)
    levels = sources = path_ok = fallback_ok = failed = 0
    max_path = 0
    max_util = Fraction(0)
    length_hist = Counter()
    failures = []
    for z in range(26, 50):
        for _ in range(repetitions):
            L = random.randint(z * z, z ** 4)
            LV = build_level(z, L)
            if not LV["C"]:
                continue
            levels += 1
            sources += sum(LV["J"][n] > 0 for n in LV["nodes"])
            ok, result = hybrid(LV)
            if not ok:
                failed += 1
                failures.append((z, L, result))
                continue
            if result["method"] == "largest-admissible path":
                path_ok += 1
                max_path = max(
                    max_path,
                    max((len(p) - 1 for p in result["paths"].values()), default=0),
                )
                length_hist.update(result["length_hist"])
            else:
                fallback_ok += 1
            max_util = max(max_util, result["max_ratio"])
    return {
        "seed": seed, "repetitions_per_z": repetitions,
        "nonempty_levels": levels, "positive_sources": sources,
        "path_first_success": path_ok, "divisor_fallback_success": fallback_ok,
        "failures": failed, "max_path_length": max_path,
        "path_length_histogram": dict(sorted(length_hist.items())),
        "maximum_sink_utilization": max_util,
        "failure_examples": failures[:5],
    }


def main():
    for z, L in DOC_LEVELS:
        LV = build_level(z, L)
        ok, result = path_first(LV)
        print("DOC_LEVEL", (z, L), ok,
              result.get("method", "largest-admissible path"),
              result.get("length_hist"), result.get("max_ratio"))

    print("BATCH_1", run_batch(20261201, 30))
    print("BATCH_2", run_batch(20261202, 100))


if __name__ == "__main__":
    main()
