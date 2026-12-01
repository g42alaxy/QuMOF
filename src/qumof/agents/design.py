"""A2 design-Hamiltonian mode: the LLM composes an occupation Hamiltonian from a term catalogue; code solves it.

Input is a material's site graph (edges with distances and edge kinds: topological / second-neighbour), its two
candidate linkers with their characteristic lengths, and the composition. No energies exist. A2 (the LLM) chooses
terms from the catalogue; code turns the choice into an exact binary polynomial (x_i = 1 when site i carries the
second linker), searches the fixed-composition states exhaustively, and runs the QAOA statevector simulation
(optionally a Qiskit fake device) on that Hamiltonian.

Catalogue (code computes every coefficient; the model never writes numbers other than alpha and relative weights):
  length_balance      sum_e w_e (l_i + l_j - Lbar)^2, Lbar = 2 x composition-weighted mean linker length
  unlike_pair_mixing  sum_e w_e [x_i == x_j]  (penalize_like_pairs)  or  sum_e w_e [x_i != x_j]  (penalize_unlike_pairs)
  w_e = relative_weight x (d_e | d_e^alpha | 1) for weighting (distance | distance_power | uniform)

FIXME: nothing in the qumof package calls this module. Its only user is the benchmark harness in
benchmarks/kang2025/ (design_bench.py, run_muf7_full.py); the pipeline's A2 (agents/runner.py) proposes model forms
whose coefficients are fitted to DFT labels and does not use design mode. It stays in src for two reasons:
  - client.call_role looks up a role's prompt and schema in contracts.PROMPTS / contracts.SCHEMAS (cache key and
    validation), so moving the A2_design contract out would need call_role to accept a caller-supplied prompt and
    schema instead;
  - it is the natural place if design mode becomes a pipeline feature, e.g. for materials without DFT labels.
It is not fully paper-independent either: the term catalogue generalises the Hamiltonian form of the benchmark's
source paper, and build_packet reads the benchmark's material format ({"id", "name", "public": {...}}).
Decide: wire it into the pipeline (then give it a project-spec input), or move it with its contract to benchmarks/.
"""

from __future__ import annotations

import json
import math
import random
import subprocess
from functools import cache
from itertools import combinations
from pathlib import Path

from ..contract import canonical_json, content_hash
from .client import Cache, Ledger, call_role
from .contracts import CONTRACT_VERSION

TOL = 1e-9
DEFAULT_QAOA = {"layers": 2, "seeds": [0, 1, 2], "restarts": 2, "max_evaluations": 200}


def build_packet(material: dict, run_id: str) -> dict:
    pub = material["public"]
    packet = {
        "run_id": run_id,
        "schema_version": CONTRACT_VERSION,
        "mode": "design_hamiltonian",
        "role": "A2",
        "material": {
            "name": material["name"],
            "description": pub["description"],
            "net": pub["net"],
        },
        "linkers": pub["linkers"],
        "composition": pub["composition"],
        "sites": {
            "n_sites": pub["n_sites"],
            "encoding": {pub["linkers"][0]["id"]: 0, pub["linkers"][1]["id"]: 1},
        },
        "edges": pub["edges"],
        "term_catalogue": [
            {
                "term_id": "length_balance",
                "formula": "sum over chosen edges of w_e * (l_i + l_j - Lbar)^2; l = characteristic "
                "linker length on each end, Lbar = twice the composition-weighted mean linker length (constant)",
                "meaning": "penalises edges whose combined linker length departs from the average (geometric strain)",
            },
            {
                "term_id": "unlike_pair_mixing",
                "formula": "sum over chosen edges of w_e * [same linker on both ends] "
                "(penalize_like_pairs) or w_e * [different linkers] (penalize_unlike_pairs)",
                "meaning": "favours mixing or segregation of the two linkers along the chosen edges",
            },
        ],
        "weightings": {
            "distance": "w_e = relative_weight * d_e",
            "distance_power": "w_e = relative_weight * d_e^alpha",
            "uniform": "w_e = relative_weight",
        },
        "fixed_by_code": [
            "composition (exact linker counts)",
            "one linker per site",
            "all coefficients",
        ],
        "limits": {"max_terms": 6},
    }
    return {**packet, "input_hash": content_hash(packet)}


def _weight(term: dict, edge: dict) -> float:
    d = edge["distance_A"]
    base = {"distance": d, "distance_power": d ** term["alpha"], "uniform": 1.0}[term["weighting"]]
    return term["relative_weight"] * base


def compile_design(design: dict, packet: dict) -> dict:
    """Binary polynomial {sites tuple: coefficient} (x_i = 1: second linker) from the chosen terms."""
    (a, la), (b, lb) = [
        (linker["id"], linker["characteristic_length_A"]) for linker in packet["linkers"]
    ]
    n, counts = packet["sites"]["n_sites"], packet["composition"]
    lbar = 2 * (counts[a] * la + counts[b] * lb) / n
    poly: dict = {}

    def add(key, value):
        poly[key] = poly.get(key, 0.0) + value

    for term in design["terms"]:
        for e in packet["edges"]:
            if e["kind"] not in term["edge_kinds"]:
                continue
            w, i, j = _weight(term, e), e["i"], e["j"]
            # (2 la - lbar + dl x_i + dl x_j)^2 with x^2 = x
            if term["term_id"] == "length_balance":
                c, dl = 2 * la - lbar, lb - la
                add((), w * c * c)
                add((i,), w * (2 * c * dl + dl * dl))
                add((j,), w * (2 * c * dl + dl * dl))
                add((min(i, j), max(i, j)), w * 2 * dl * dl)
            else:  # [x_i != x_j] = x_i + x_j - 2 x_i x_j
                sign = 1.0 if term["preference"] == "penalize_unlike_pairs" else -1.0
                if sign < 0:
                    add((), w)  # [x_i == x_j] = 1 - [x_i != x_j]
                add((i,), sign * w)
                add((j,), sign * w)
                add((min(i, j), max(i, j)), -2 * sign * w)
    return {k: v for k, v in poly.items() if abs(v) > 1e-15}


def feasible_states(packet: dict) -> list:
    return list(
        _feasible_states(
            packet["sites"]["n_sites"], packet["composition"][packet["linkers"][1]["id"]]
        )
    )


@cache
def _feasible_states(n: int, k: int) -> tuple:
    return tuple(tuple(int(i in ones) for i in range(n)) for ones in combinations(range(n), k))


def evaluate_polynomial(poly: dict, x) -> float:
    ones = {i for i, v in enumerate(x) if v}
    return sum(c for key, c in poly.items() if ones.issuperset(key))


def validate_design(output: dict, packet: dict) -> dict:
    if output["status"] != "OK":
        ok = bool(output["error_codes"] or output["missing_input_ids"])
        return {
            "status": output["status"] if ok else "REJECTED",
            "errors": [] if ok else [{"code": "EMPTY_ERROR_STATE", "detail": output["status"]}],
        }
    errors, seen = [], set()
    kinds = {e["kind"] for e in packet["edges"]}
    if not output["terms"]:
        errors.append({"code": "NO_TERMS", "detail": "at least one term is required"})
    for t in output["terms"]:
        key = (t["term_id"], tuple(sorted(t["edge_kinds"])))
        if key in seen:
            errors.append({"code": "DUPLICATE_TERM", "detail": str(key)})
        seen.add(key)
        if set(t["edge_kinds"]) - kinds:
            errors.append(
                {"code": "UNKNOWN_EDGE_KIND", "detail": str(sorted(set(t["edge_kinds"]) - kinds))}
            )
        if (t["term_id"] == "length_balance") != (t["preference"] == "not_applicable"):
            errors.append(
                {"code": "PREFERENCE_MISMATCH", "detail": f"{t['term_id']}: {t['preference']}"}
            )
        if t["relative_weight"] <= 0:
            errors.append({"code": "ZERO_WEIGHT", "detail": t["term_id"]})
    if output["error_codes"] or output["missing_input_ids"]:
        errors.append(
            {
                "code": "OK_WITH_ERROR_CODES",
                "detail": str(output["error_codes"] + output["missing_input_ids"]),
            }
        )
    if not errors:
        poly = compile_design(output, packet)
        values = [evaluate_polynomial(poly, s) for s in feasible_states(packet)]
        if max(values) - min(values) < TOL:
            errors.append(
                {"code": "CONSTANT_HAMILTONIAN", "detail": "every arrangement has the same cost"}
            )
    return {"status": "VALID" if not errors else "REJECTED", "errors": errors}


def bitstring(state) -> str:
    return "".join(map(str, state))


def qaoa_probabilities(packet: dict, poly: dict, reference: set, config: dict) -> dict:
    """QAOA (XY exchange mixer on every edge, Dicke start) on the compiled Hamiltonian within the feasible subspace."""
    from ..qaoa import evolve, exchange_pairs, nelder_mead

    states = feasible_states(packet)
    values = [evaluate_polynomial(poly, s) for s in states]
    mean = sum(values) / len(values)
    spread = math.sqrt(sum((v - mean) ** 2 for v in values) / len(values)) or 1.0
    cost = [(v - mean) / spread for v in values]
    edges = sorted({(min(e["i"], e["j"]), max(e["i"], e["j"])) for e in packet["edges"]})
    pairs = exchange_pairs(states, edges)
    minimum = min(values)
    ground = [u for u, v in enumerate(values) if v - minimum < TOL]
    ref = [u for u, s in enumerate(states) if bitstring(s) in reference]
    runs = []
    if not config["seeds"] or config["restarts"] < 1:
        raise ValueError("QAOA needs at least one seed and one restart")

    def expectation(p):
        return sum(abs(a) ** 2 * c for a, c in zip(evolve(p, cost, pairs), cost, strict=False))

    for seed in config["seeds"]:
        rng = random.Random(seed)
        # restarts run in order (each draws its start from rng); the lowest expectation wins, the first on a tie
        best_params, _, _ = min(
            (
                nelder_mead(
                    expectation,
                    [rng.uniform(0, math.pi / 2) for _ in range(2 * config["layers"])],
                    0.3,
                    config["max_evaluations"],
                )
                for _ in range(config["restarts"])
            ),
            key=lambda result: result[1],
        )
        probs = [abs(a) ** 2 for a in evolve(best_params, cost, pairs)]
        runs.append(
            {
                "seed": seed,
                "params": [round(p, 6) for p in best_params],
                "p_ground_state": sum(probs[u] for u in ground),
                "p_reference": sum(probs[u] for u in ref),
            }
        )
    best = max(runs, key=lambda r: r["p_ground_state"])
    return {
        "layers": config["layers"],
        "runs": runs,
        "edges": [list(e) for e in edges],
        "median_p_reference": sorted(r["p_reference"] for r in runs)[len(runs) // 2],
        "median_p_ground_state": sorted(r["p_ground_state"] for r in runs)[len(runs) // 2],
        "uniform_baseline_p_reference": len(ref) / len(states),
        "best_params": best["params"],
        "scale": {"mean": mean, "spread": spread},
    }


def fake_device(
    packet: dict, poly: dict, reference: set, qaoa: dict, qpu: dict, workdir: Path
) -> dict:
    """Sample the best QAOA circuit on a Qiskit fake IBM device (qpu_worker.py); decode and score against the reference."""
    from ..qpu import WORKER

    k = packet["composition"][packet["linkers"][1]["id"]]
    terms = sorted([list(s), c / qaoa["scale"]["spread"]] for s, c in poly.items() if s)
    job = {
        "device": qpu["device"],
        "n_qubits": packet["sites"]["n_sites"],
        "n_ones": k,
        "edges": qaoa["edges"],
        "terms": terms,
        "optimization_level": qpu.get("optimization_level", 3),
        "runs": [{"seed": 0, "params": qaoa["best_params"], "shots": qpu["shots"]}],
    }
    workdir.mkdir(parents=True, exist_ok=True)
    (workdir / "job.json").write_text(json.dumps(job))
    proc = subprocess.run(
        [qpu["python"], str(WORKER), "job.json"],
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=qpu.get("timeout_s", 3600),
    )
    if proc.returncode != 0:
        return {"status": "FAILED", "error": proc.stderr[-300:]}
    run = json.loads((workdir / "result.json").read_text())["runs"][0]
    samples = [("".join(reversed(b)), n) for b, n in run["counts"].items()]
    shots = sum(n for _, n in samples)
    feasible = sum(n for b, n in samples if b.count("1") == k)
    hits = sum(n for b, n in samples if b in reference)
    return {
        "status": "COMPLETED",
        "device": qpu["device"],
        "shots": shots,
        "postselection_rate": feasible / shots,
        "p_reference_per_shot": hits / shots,
        "p_reference_per_feasible": hits / feasible if feasible else 0.0,
        "two_qubit_gates": run["transpiled"]["two_qubit_gates"],
        "depth": run["transpiled"]["depth"],
    }


def ask_design(
    packet: dict, client, controls, ledger: Ledger, cache: Cache
) -> tuple[dict | None, dict, dict]:
    """One A2 design request (+ one repair on invalid output if the extra request is allowed)."""
    max_tokens = controls["openrouter"]["max_tokens"]["A2"]
    output, meta = call_role(
        "A2_design", packet, client=client, ledger=ledger, cache=cache, max_tokens=max_tokens
    )
    validation = validate_design(output, packet)
    if validation["status"] == "REJECTED":
        ledger.note_rejection(validation["errors"])
    if validation["status"] == "REJECTED" and ledger.extra_available:
        detail = "; ".join(f"{e['code']}: {e['detail']}" for e in validation["errors"])
        repair = [
            {"role": "assistant", "content": canonical_json(output)},
            {
                "role": "user",
                "content": f"Application validation rejected the output: {detail}. "
                "Return one corrected, complete JSON object.",
            },
        ]
        output, meta = call_role(
            "A2_design",
            packet,
            client=client,
            ledger=ledger,
            cache=cache,
            max_tokens=max_tokens,
            purpose="repair",
            repair=repair,
        )
        validation = validate_design(output, packet)
        if validation["status"] == "REJECTED":
            ledger.note_rejection(validation["errors"])
    return output, meta, validation
