"""A2 design mode on the Kang et al. (2025) inputs (benchmarks/kang2025): scripted designs, no network."""

import pytest

pytest.importorskip("jsonschema")

from conftest import REPO
from design_bench import (
    kang_packet,
    kang_spectrum,
    load_materials,
    run_benchmark,
    run_one,
    spectrum_agreement,
)

from qumof.agents.client import ReplayClient, check_schema
from qumof.agents.controls import load_controls
from qumof.agents.design import compile_design, validate_design

MATERIALS = {m["id"]: m for m in load_materials(REPO / "benchmarks/kang2025")}


def design(*terms):
    return {
        "status": "OK",
        "missing_input_ids": [],
        "error_codes": [],
        "terms": [
            {
                "term_id": t,
                "edge_kinds": kinds,
                "weighting": "distance",
                "alpha": 1.0,
                "relative_weight": 1.0,
                "preference": pref,
            }
            for t, kinds, pref in terms
        ],
    }


MIX = design(("unlike_pair_mixing", ["topological"], "penalize_like_pairs"))
SEGREGATE = design(("unlike_pair_mixing", ["topological"], "penalize_unlike_pairs"))


def test_model_designs_are_compiled_solved_and_scored_against_the_experimental_arrangement(
    tmp_path,
):
    hcb = [MATERIALS["cu_thq_hhtp"]]
    scripts = {"m/mix": [MIX], "m/segregate": [SEGREGATE]}
    rows = run_benchmark(
        hcb,
        lambda m: load_controls(None, {"budget": {"allow_extra_request": False}}),
        list(scripts),
        1,
        tmp_path,
        client_factory=lambda m: ReplayClient({"A2_design": scripts[m]}),
        workers=1,
    )
    by_model = {r["model"]: r for r in rows}
    assert (
        by_model["kang_control"]["assessment"]["outcome"] == "REPRODUCED"
    )  # the paper's weighting, same compiler
    assert (
        by_model["m/mix"]["assessment"]["outcome"] == "REPRODUCED"
    )  # alternation from mixing on hcb bonds
    assert by_model["m/segregate"]["assessment"]["outcome"] == "MISSED"
    qaoa = by_model["m/mix"]["assessment"]["qaoa"]
    assert qaoa["median_p_reference"] > 3 * qaoa["uniform_baseline_p_reference"]
    assert "ground_state_bitstrings" not in str(
        kang_packet(hcb[0])
    )  # the answer never reaches the model


def test_design_contract_rejects_invalid_or_constant_hamiltonians():
    packet = kang_packet(MATERIALS["muf7"])

    def codes(d):
        return {e["code"] for e in validate_design(d, packet)["errors"]}

    assert codes(design(("length_balance", ["topological"], "penalize_like_pairs"))) == {
        "PREFERENCE_MISMATCH"
    }
    assert codes(design(("length_balance", ["topological"], "not_applicable"))) == set()
    same_length = {
        **packet,
        "linkers": [{**linker, "characteristic_length_A": 3.0} for linker in packet["linkers"]],
    }
    balance = design(("length_balance", ["topological", "second_neighbor"], "not_applicable"))
    assert {e["code"] for e in validate_design(balance, same_length)["errors"]} == {
        "CONSTANT_HAMILTONIAN"
    }
    with pytest.raises(Exception, match="SCHEMA_VIOLATION"):
        check_schema(
            "A2_design", {**MIX, "coefficients": [1.0]}
        )  # numbers beyond the catalogue are not accepted


def test_reference_reproduces_the_published_spectrum_and_scores_the_paper_weighting_as_exact():
    for material in MATERIALS.values():
        packet = kang_packet(material)
        levels = sorted({round(v, 3) for v in kang_spectrum(material, packet).values()})
        assert levels == [
            round(x, 3)
            for x in material["reference"]["kang_hamiltonian"]["published_feasible_levels"]
        ]
        control = spectrum_agreement(
            material, packet, compile_design(material["reference"]["kang_control"], packet)
        )
        assert (
            control["nmae"] < 0.002 and control["spearman"] > 0.999
        )  # only the rounding of Table S3 weights differs
        segregate = spectrum_agreement(material, packet, compile_design(SEGREGATE, packet))
        assert (
            segregate["scale"] == 0.0
        )  # an anti-correlated design gets no credit from the affine map


def test_a_rejected_design_is_repaired_and_the_ledger_says_why(tmp_path):
    import json

    bad = design(("length_balance", ["topological"], "penalize_like_pairs"))
    row = run_one(
        MATERIALS["muf7"],
        load_controls(None),
        "m/x",
        0,
        tmp_path,
        ReplayClient({"A2_design": [bad, MIX]}),
    )
    assert row["validation"] == "VALID" and row["llm_requests"] == 2
    ledger = json.loads(next(tmp_path.rglob("ledger.json")).read_text())["entries"]
    assert [e["purpose"] for e in ledger] == ["initial", "repair"]
    assert ledger[0]["app_validation"]["errors"][0]["code"] == "PREFERENCE_MISMATCH"
    assert "app_validation" not in ledger[1]
