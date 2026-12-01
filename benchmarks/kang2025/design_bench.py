"""Kang et al. (2025) reproduction benchmark for A2 design mode (qumof.agents.design).

Inputs per material are what Kang et al. started from (ACS Cent. Sci. 2025, doi:10.1021/acscentsci.5c00918;
arXiv:2502.06339, Tables S2-S3): the net-derived site graph with edge distances and edge kinds (topological /
second-neighbour), the candidate linkers with their characteristic lengths, and the composition (the ``public``
block of each material JSON in this directory). A2 composes the Hamiltonian; code compiles, solves and scores it.

The reference answer is held back from the model: the experimental arrangement as reported in the paper (the
ground state of their model corresponds to the experimental structure, Fig. S3). ``kang_control`` evaluates the
paper's own weighting choices through the same compiler, as a check of this code, not as a model output.

Spectrum agreement with the paper's numbers: the paper's Hamiltonian (Eq. 2, 5-8; Table S3 weights) is evaluated on
every fixed-composition state and checked against its published levels (Fig. S3). A designed Hamiltonian has its own
scale and offset, so its values are mapped onto the paper's by the least-squares affine map with a non-negative
scale (lower must stay lower); MAE is in the paper's units, NMAE divides by the paper's spectrum range so materials
can be averaged, and Spearman rho compares the orderings.

    .venv/bin/python benchmarks/kang2025/design_bench.py --controls controls.yaml --models qwen/qwen3.8-flash
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from qumof.agents.client import AgentCallError, Cache, Ledger, OpenRouterClient
from qumof.agents.contracts import EDGE_KINDS
from qumof.agents.controls import load_controls
from qumof.agents.design import (
    DEFAULT_QAOA,
    TOL,
    ask_design,
    bitstring,
    build_packet,
    compile_design,
    evaluate_polynomial,
    fake_device,
    feasible_states,
    qaoa_probabilities,
    validate_design,
)
from qumof.contract import content_hash

HERE = Path(__file__).resolve().parent


def kang_packet(material: dict) -> dict:
    return build_packet(material, f"kang2025:{material['id']}")


def load_materials(directory) -> list:
    return [json.loads(p.read_text()) for p in sorted(Path(directory).glob("*.json"))]


def kang_spectrum(material: dict, packet: dict) -> dict:
    """The paper's Hamiltonian on every fixed-composition state (ratio/occupancy terms vanish there)."""
    ref = material["reference"]["kang_hamiltonian"]
    lengths = [linker["characteristic_length_A"] for linker in packet["linkers"]]
    out = {}
    for s in feasible_states(packet):
        Ls = [
            (ref["weights"][e["kind"]], 2 * (lengths[s[e["i"]]] + lengths[s[e["j"]]]))
            for e in packet["edges"]
        ]
        lbar = sum(L for _, L in Ls) / len(Ls)
        out[bitstring(s)] = sum(w * (L - lbar) ** 2 for w, L in Ls)
    return out


def _ranks(values: list) -> list:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and abs(values[order[j + 1]] - values[order[i]]) < TOL:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2
        i = j + 1
    return ranks


def spectrum_agreement(
    material: dict, packet: dict, poly: dict, kang: dict | None = None, values: dict | None = None
) -> dict:
    """MAE / NMAE after the best non-negative affine map onto the paper's values, and Spearman rho, over all states.

    ``kang``: a precomputed ``kang_spectrum(material, packet)`` (it does not depend on the design);
    ``values``: the design's {bitstring: value} over the feasible states, when the caller already has them.
    """
    kang = kang or kang_spectrum(material, packet)
    keys = sorted(kang)
    k = [kang[b] for b in keys]
    q = [values[b] if values else evaluate_polynomial(poly, tuple(int(c) for c in b)) for b in keys]
    n = len(keys)
    mq, mk = sum(q) / n, sum(k) / n
    var = sum((x - mq) ** 2 for x in q)
    scale = (
        max(sum((x - mq) * (y - mk) for x, y in zip(q, k, strict=False)) / var, 0.0)
        if var > TOL
        else 0.0
    )
    offset = mk - scale * mq
    mae = sum(abs(scale * x + offset - y) for x, y in zip(q, k, strict=False)) / n
    rq, rk = _ranks(q), _ranks(k)
    mrq, mrk = sum(rq) / n, sum(rk) / n
    den = math.sqrt(sum((a - mrq) ** 2 for a in rq) * sum((b - mrk) ** 2 for b in rk))
    spread = max(k) - min(k)
    return {
        "mae": mae,
        "nmae": mae / spread if spread else None,
        "spearman": (sum((a - mrq) * (b - mrk) for a, b in zip(rq, rk, strict=False)) / den)
        if den
        else None,
        "scale": scale,
        "offset": offset,
        "n_states": n,
        "units": "paper's Hamiltonian units (Fig. S3)",
    }


_QAOA_RESULTS: dict = {}


def _qaoa(packet: dict, poly: dict, reference: set, config: dict) -> dict:
    """qaoa_probabilities, computed once per material and polynomial: repeats often return the same design."""
    key = content_hash(
        {
            "packet": packet["input_hash"],
            "poly": sorted([list(k), v] for k, v in poly.items()),
            "reference": sorted(reference),
            "config": config,
        }
    )
    if key not in _QAOA_RESULTS:
        _QAOA_RESULTS[key] = qaoa_probabilities(packet, poly, reference, config)
    return _QAOA_RESULTS[key]


def assess(
    material: dict, packet: dict, design: dict, qaoa_cfg: dict, qpu: dict | None, workdir: Path
) -> dict:
    reference = set(material["reference"]["ground_state_bitstrings"])
    poly = compile_design(design, packet)
    states = feasible_states(packet)
    values = {bitstring(s): evaluate_polynomial(poly, s) for s in states}
    minimum = min(values.values())
    ground = {b for b, v in values.items() if v - minimum < TOL}
    levels = sorted({round(v, 9) for v in values.values()})
    ref_energy = min(values[b] for b in reference)
    outcome = (
        "REPRODUCED"
        if ground <= reference
        else "REFERENCE_AMONG_DEGENERATE_MINIMA"
        if reference & ground
        else "MISSED"
    )
    qaoa = _qaoa(packet, poly, reference, qaoa_cfg)
    out = {
        "outcome": outcome,
        "n_states": len(states),
        "ground_states": sorted(ground),
        "reference_level_rank": levels.index(round(ref_energy, 9)) + 1,
        "n_levels": len(levels),
        "reference_gap_to_minimum": ref_energy - minimum,
        "spectrum": spectrum_agreement(material, packet, poly, values=values),
        "qaoa": {k: v for k, v in qaoa.items() if k not in ("best_params", "scale", "edges")},
    }
    if qpu:
        out["fake_device"] = fake_device(packet, poly, reference, qaoa, qpu, workdir / "qpu")
    return out


def run_one(
    material: dict,
    controls,
    model: str,
    repeat: int,
    out_dir: Path,
    client=None,
    qaoa_cfg=None,
    qpu=None,
) -> dict:
    run_dir = out_dir / material["id"] / model.replace("/", "_") / f"r{repeat}"
    run_dir.mkdir(parents=True, exist_ok=True)
    packet = kang_packet(material)
    (run_dir / "packet.json").write_text(json.dumps(packet, indent=2))
    row = {"material": material["id"], "model": model, "repeat": repeat}
    t0 = time.time()
    # the paper's weighting choices through the same compiler (code check, no LLM)
    if model == "kang_control":
        design, meta, validation = (
            material["reference"]["kang_control"],
            {},
            {"status": "VALID", "errors": []},
        )
        ledger = None
    else:
        ledger = Ledger(run_dir / "ledger.json", controls["budget"]["allow_extra_request"])
        try:
            design, meta, validation = ask_design(packet, client, controls, ledger, Cache(None))
        except AgentCallError as exc:
            design, meta, validation = None, {}, {"status": "ERROR", "errors": [exc.as_dict()]}
    row.update(
        validation=validation["status"],
        validation_errors=validation["errors"],
        design=design,
        llm_requests=ledger.requests if ledger else 0,
        usage=[e.get("usage") for e in (ledger.entries if ledger else []) if e.get("usage")],
        model_id=meta.get("model"),
        provider=meta.get("provider"),
        llm_seconds=round(time.time() - t0, 1),
    )
    row["cost_usd"] = round(sum((u or {}).get("cost") or 0 for u in row["usage"]), 5)
    if validation["status"] == "VALID":
        assert design is not None  # a VALID validation always carries a design
        row["assessment"] = assess(material, packet, design, qaoa_cfg or DEFAULT_QAOA, qpu, run_dir)
    (run_dir / "result.json").write_text(json.dumps(row, indent=2, default=str))
    return row


def run_benchmark(
    materials: list,
    controls_factory,
    models: list,
    repeats: int,
    out_dir,
    client_factory=None,
    qaoa_cfg=None,
    qpu=None,
    workers: int = 4,
    control: bool = True,
) -> list:
    """controls_factory(model) -> Controls; client_factory(model) -> client (default: OpenRouter with that model)."""
    out_dir = Path(out_dir)
    jobs = [(m, "kang_control", 0) for m in materials] if control else []
    jobs += [(m, model, r) for m in materials for model in models for r in range(repeats)]

    def work(job):
        material, model, r = job
        controls = controls_factory(model) if model != "kang_control" else None
        client = (
            None
            if model == "kang_control"
            else (client_factory(model) if client_factory else OpenRouterClient(controls))
        )
        return run_one(material, controls, model, r, out_dir, client, qaoa_cfg, qpu)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(work, jobs))
    (out_dir / "results.json").write_text(json.dumps(rows, indent=2, default=str))
    (out_dir / "results.md").write_text(render(rows, materials, random_baseline(materials)))
    return rows


def random_baseline(materials: list, n: int = 500, seed: int = 0) -> dict:
    """Seeded random valid catalogue designs: what the scores look like without any chemical judgement."""
    rng, out = random.Random(seed), {}
    for m in materials:
        packet, ref = kang_packet(m), set(m["reference"]["ground_state_bitstrings"])
        kang = kang_spectrum(m, packet)
        scores, reproduced = [], 0
        while len(scores) < n:
            terms = []
            for _ in range(rng.randint(1, 3)):
                t = rng.choice(["length_balance", "unlike_pair_mixing"])
                terms.append(
                    {
                        "term_id": t,
                        "edge_kinds": rng.choice([[k] for k in EDGE_KINDS] + [list(EDGE_KINDS)]),
                        "weighting": rng.choice(["distance", "distance_power", "uniform"]),
                        "alpha": rng.random(),
                        "relative_weight": rng.uniform(0.05, 1.0),
                        "preference": "not_applicable"
                        if t == "length_balance"
                        else rng.choice(["penalize_like_pairs", "penalize_unlike_pairs"]),
                    }
                )
            design = {"status": "OK", "terms": terms, "missing_input_ids": [], "error_codes": []}
            if validate_design(design, packet)["status"] != "VALID":
                continue
            poly = compile_design(design, packet)
            values = {bitstring(s): evaluate_polynomial(poly, s) for s in feasible_states(packet)}
            low = min(values.values())
            reproduced += {b for b, v in values.items() if v - low < TOL} <= ref
            scores.append(spectrum_agreement(m, packet, poly, kang, values))
        out[m["id"]] = {
            "n": n,
            "reproduced_rate": reproduced / n,
            "nmae": _mean([x["nmae"] for x in scores]),
            "spearman": _mean([x["spearman"] for x in scores]),
            "mae": _mean([x["mae"] for x in scores]),
        }
    return out


def rescore(out_dir, materials: list) -> list:
    """Recompute the spectrum metrics of saved runs from their designs (no LLM requests) and re-render."""
    out_dir, by_id = Path(out_dir), {m["id"]: m for m in materials}
    rows = json.loads((out_dir / "results.json").read_text())
    for r in rows:
        if r.get("assessment") and r.get("design"):
            material = by_id[r["material"]]
            packet = kang_packet(material)
            r["assessment"]["spectrum"] = spectrum_agreement(
                material, packet, compile_design(r["design"], packet)
            )
    (out_dir / "results.json").write_text(json.dumps(rows, indent=2, default=str))
    (out_dir / "results.md").write_text(render(rows, materials, random_baseline(materials)))
    return rows


def _mean(values: list):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def _fmt(value, spec=".3f") -> str:
    return "-" if value is None else format(value, spec)


def _tokens(rows: list) -> str:
    """Prompt / completion tokens of every request in these runs, with the reasoning share of the completion."""
    usage = [u for r in rows for u in r.get("usage") or []]
    reasoning = sum(
        (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0 for u in usage
    )
    prompt = sum(u.get("prompt_tokens") or 0 for u in usage)
    return f"{prompt} / {sum(u.get('completion_tokens') or 0 for u in usage)} ({reasoning})"


def render(rows: list, materials: list, baseline: dict | None = None) -> str:
    kang = {m["id"]: m["reference"].get("kang_vqe_ground_state_probability") for m in materials}
    groups = {}
    for r in rows:
        groups.setdefault((r["material"], r["model"]), []).append(r)
    lines = [
        "# Kang et al. (2025) design benchmark: LLM-designed Hamiltonians vs the paper",
        "",
        "Inputs as in the paper (net graph, edge distances, linker lengths, composition); A2 composes the "
        "Hamiltonian, code computes coefficients and solves. `kang_control` = the paper's weighting through the "
        "same compiler. MAE: designed spectrum vs the paper's Hamiltonian values over every fixed-composition state, "
        "after the best non-negative affine map (paper units); NMAE = MAE / paper spectrum range; rho = Spearman.",
        "QAOA here samples only fixed-composition states; the paper's VQE samples the full register, so the two "
        "probabilities are not directly comparable.",
        "",
        "## Per model (materials weighted equally)",
        "",
        "| model | runs | valid | reproduced | mean NMAE | mean rho | MAE per material | extra requests | "
        "tokens in / out (reasoning) | cost $ |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for model in sorted({r["model"] for r in rows}):
        rs = [r for r in rows if r["model"] == model]
        per_mat = {
            mat: [r["assessment"]["spectrum"] for r in g if "assessment" in r]
            for (mat, m), g in groups.items()
            if m == model
        }
        nmae = _mean([_mean([x["nmae"] for x in v]) for v in per_mat.values() if v])
        rho = _mean([_mean([x["spearman"] for x in v]) for v in per_mat.values() if v])
        maes = ", ".join(
            f"{mat} {_fmt(_mean([x['mae'] for x in v]), '.1f')}"
            for mat, v in sorted(per_mat.items())
            if v
        )
        reproduced = sum((r.get("assessment") or {}).get("outcome") == "REPRODUCED" for r in rs)
        extra = sum(max(r.get("llm_requests", 0) - 1, 0) for r in rs)
        lines.append(
            f"| {model} | {len(rs)} | {sum('assessment' in r for r in rs)} | {reproduced}/{len(rs)} | "
            f"{_fmt(nmae)} | {_fmt(rho)} | {maes} | {extra} | {_tokens(rs)} | "
            f"{sum(r['cost_usd'] for r in rs):.4f} |"
        )
    if baseline:
        maes = ", ".join(f"{mat} {_fmt(b['mae'], '.1f')}" for mat, b in sorted(baseline.items()))
        lines.append(
            f"| random catalogue design (baseline, {next(iter(baseline.values()))['n']} per material) | - | - | "
            f"{_fmt(_mean([b['reproduced_rate'] for b in baseline.values()]), '.0%')} | "
            f"{_fmt(_mean([b['nmae'] for b in baseline.values()]))} | "
            f"{_fmt(_mean([b['spearman'] for b in baseline.values()]))} | {maes} | - | - | - |"
        )
    lines += [
        "",
        "## Per material and model",
        "",
        "| material | model | runs | reproduced | MAE | NMAE | rho | median QAOA p(ref) | uniform p(ref) | "
        "paper VQE p(ground) | cost $ |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for (mat, model), rs in sorted(groups.items()):
        assessed = [r["assessment"] for r in rs if "assessment" in r]
        spec = [a["spectrum"] for a in assessed]
        p = sorted(a["qaoa"]["median_p_reference"] for a in assessed)
        lines.append(
            f"| {mat} | {model} | {len(rs)} | {sum(a['outcome'] == 'REPRODUCED' for a in assessed)}/{len(rs)} | "
            f"{_fmt(_mean([x['mae'] for x in spec]), '.2f')} | {_fmt(_mean([x['nmae'] for x in spec]))} | "
            f"{_fmt(_mean([x['spearman'] for x in spec]))} | {_fmt(p[len(p) // 2] if p else None)} | "
            f"{_fmt(assessed[0]['qaoa']['uniform_baseline_p_reference'] if assessed else None)} | {kang.get(mat)} | "
            f"{sum(r['cost_usd'] for r in rs):.4f} |"
        )
    lines += ["", "## Designs chosen", ""]
    for r in rows:
        if r.get("design") and r["model"] != "kang_control":
            terms = "; ".join(
                f"{t['term_id']}[{'+'.join(t['edge_kinds'])}, {t['weighting']}"
                + (f" a={t['alpha']}" if t["weighting"] == "distance_power" else "")
                + f", w={t['relative_weight']}"
                + ("" if t["preference"] == "not_applicable" else f", {t['preference']}")
                + "]"
                for t in r["design"].get("terms", [])
            )
            sp = (r.get("assessment") or {}).get("spectrum") or {}
            lines.append(
                f"- {r['material']} / {r['model']} r{r['repeat']}: {r['validation']} — "
                f"{(r.get('assessment') or {}).get('outcome', '-')}, NMAE {_fmt(sp.get('nmae'))}, "
                f"rho {_fmt(sp.get('spearman'))} — {terms}"
            )
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Kang et al. (2025) benchmark: A2 designs the Hamiltonian, code solves"
    )
    p.add_argument("--controls", default="controls.yaml")
    p.add_argument("--materials", default=str(HERE))
    p.add_argument(
        "--models", default="qwen/qwen3.8-flash", help="comma-separated OpenRouter model IDs"
    )
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--out", default="runs/kang2025_design")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument(
        "--qpu-python", help="interpreter with qiskit: also sample each design on fake_brisbane"
    )
    p.add_argument(
        "--control-only",
        action="store_true",
        help="only the paper's weighting through the same code (no LLM)",
    )
    p.add_argument(
        "--reasoning-effort",
        choices=("low", "medium", "high"),
        help="OpenRouter reasoning effort for A2 (replaces --reasoning-max-tokens)",
    )
    p.add_argument(
        "--reasoning-max-tokens",
        type=int,
        default=4000,
        help="cap on A2 reasoning tokens (OpenRouter reasoning.max_tokens); 0 = the controls file's setting. "
        "Measured 2026-12-01 on qwen3.8-flash: same quality as uncapped (9/9 reproduced) at ~1/5 of the tokens",
    )
    p.add_argument(
        "--rescore",
        action="store_true",
        help="recompute metrics of the runs in --out from their saved designs",
    )
    args = p.parse_args(argv)
    controls = load_controls(args.controls)
    if args.rescore:
        rescore(args.out, load_materials(args.materials))
        print((Path(args.out) / "results.md").read_text())
        return 0
    models = [] if args.control_only else [m for m in args.models.split(",") if m]
    # the benchmark makes no literature lookups, so a missing Valency token is not an error here
    errors = [(c, f) for c, f in controls.errors() if c != "MISSING_VALENCY_TOKEN"]
    if models and errors:
        print(
            json.dumps(
                {
                    "error": "INVALID_CONTROLS",
                    "fields": [{"code": c, "field": f} for c, f in errors],
                }
            ),
            file=sys.stderr,
        )
        return 2
    qpu = (
        {"device": "fake_brisbane", "python": args.qpu_python, "shots": 4000}
        if args.qpu_python
        else None
    )
    reasoning = (
        {"effort": args.reasoning_effort}
        if args.reasoning_effort
        else {"max_tokens": args.reasoning_max_tokens}
        if args.reasoning_max_tokens
        else None
    )

    def controls_for(model: str):
        # a reasoning override replaces the controls file's setting (load_controls)
        extra = {"reasoning": reasoning} if reasoning else {}
        return load_controls(args.controls, {"openrouter": {"model": model, **extra}})

    run_benchmark(
        load_materials(args.materials),
        controls_for,
        models,
        args.repeats,
        args.out,
        qpu=qpu,
        workers=args.workers,
    )
    print((Path(args.out) / "results.md").read_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
