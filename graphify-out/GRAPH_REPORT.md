# Graph Report - qumof  (2026-12-01)

## Corpus Check
- 120 files · ~122,071 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: .jsonl 10, (none) 6, .xyz 1)

## Summary
- 1823 nodes · 4714 edges · 95 communities (78 shown, 17 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 296 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `23425e28`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Pipeline
- structures.py
- scheme.py
- Milestone C/DFT Model Tests
- hashlib
- test_scheme_pipeline.py
- make_record
- PySCFAdapter
- screening.py
- encoding.py
- pyscf_worker.py
- verify_fixture.py
- DFT-fitted QUBO Hamiltonian (step 3)
- electronic_solvers.py
- AgentRun
- packets.py
- Physical Intake Validation Tests
- cluster_polynomial
- project_spec.py
- intake.py
- Framework Slot Lattice
- test_refinement_and_gateway.py
- PipelineError
- make_record
- conftest.py
- pytest
- generate_fixture.py
- review_proposal
- Synthetic no-agent MOF fixture
- run_pipeline
- lint.yml
- Fixture integration instructions for coding agent
- contracts.py
- content_hash
- test_design_bench.py
- math
- PySCF Backend Tests
- report.py
- Ground State Evaluation Stage
- cif.py
- Controls: Datasets Config
- MUF-7 LLM Benchmark Figure
- test_agents.py
- RunStore
- test_model_and_symmetry.py
- refinement.py
- Controls: Literature Config
- os
- topology_builders.py
- Controls: OpenRouter Config
- repos
- run_one
- run_muf7_full.py
- Controls: Assessment & Cache
- validation.py
- test_milestone_f.py
- qaoa.py
- geometry_match.py
- load_controls
- zn4o_cluster
- acquisition.py
- CLAUDE.md
- parse_formula
- TopologySpec
- cut_region
- Controls: Material Fields
- validate.py
- Model M1 (M0 + distance-two pairs)
- configuration_model.py
- Controls: MCP Valency
- select_topologies
- qpu_worker.py
- Kang et al. design benchmark (agents-design-bench)
- json
- math
- load_controls
- runner.py
- design_bench.py
- Controls: Budget
- Controls: HF Source
- A3/A67 & MOF Databases
- design.py
- Package Metadata
- Next Steps
- json
- dft_protocol_errors
- reasoning

## God Nodes (most connected - your core abstractions)
1. `PipelineError` - 161 edges
2. `make_record()` - 85 edges
3. `load_project()` - 82 edges
4. `Pipeline` - 51 edges
5. `content_hash()` - 49 edges
6. `StageStatus` - 48 edges
7. `run_pipeline()` - 48 edges
8. `RunStore` - 42 edges
9. `AgentRun` - 34 edges
10. `validate_project()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `test_job_restart_reuses_successful_work()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `test_physical_pipeline_completes_with_dft_ranking()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `failing()` --calls--> `make_record()`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/contract.py
- `Agent A4 / A2 expansion (feedback loop)` --semantically_similar_to--> `Bounded active-learning loop (disabled initially)`  [INFERRED] [semantically similar]
  README.md → mof_no_agent_fixture/AGENT_INSTRUCTIONS.md
- `Deterministic agent-free mode (qumof run)` --semantically_similar_to--> `Fixture adapter into existing interfaces`  [INFERRED] [semantically similar]
  README.md → mof_no_agent_fixture/AGENT_INSTRUCTIONS.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **LLM agents compared on MUF-7** — docs_muf7_benchmark_qwen3_8_max, docs_muf7_benchmark_qwen3_8_flash, docs_muf7_benchmark_deepseek_v4_pro, docs_muf7_benchmark_deepseek_v4_flash [EXTRACTED 1.00]
- **MUF-7 benchmark pipeline stages A1-A3** — docs_muf7_benchmark_a1_qubo_construction, docs_muf7_benchmark_a2_qaoa_qubo_solution, docs_muf7_benchmark_a2_qaoa_raw_prediction, docs_muf7_benchmark_a3_vqe_prediction [EXTRACTED 1.00]
- **AI agents A1-A4 driving the pipeline** — docs_new_pipeline_agent_a1_topology_selector, docs_new_pipeline_agent_a2_qubo_constructor, docs_new_pipeline_agent_a3_physical_validator, docs_new_pipeline_agent_a4_qubo_adjuster [EXTRACTED 1.00]
- **Confirmation-to-QUBO optimisation feedback loop** — docs_new_pipeline_agent_a3_physical_validator, docs_new_pipeline_agent_a4_qubo_adjuster, docs_new_pipeline_agent_a2_qubo_constructor, docs_new_pipeline_qubo_hamiltonian [EXTRACTED 1.00]
- **Five-stage MOF discovery pipeline flow** — docs_new_pipeline_text_input_stage, docs_new_pipeline_topology_search_stage, docs_new_pipeline_qubo_stage, docs_new_pipeline_ground_state_evaluation_stage, docs_new_pipeline_confirmation_stage [EXTRACTED 1.00]
- **Nested fixture candidate models M0-M2 selected by complexity policy** — mof_no_agent_fixture_readme_model_m0, mof_no_agent_fixture_readme_model_m1, mof_no_agent_fixture_readme_model_m2, mof_no_agent_fixture_readme_model_selection_policy [EXTRACTED 1.00]
- **LLM agent roles A1-A4 in the QuMOF loop** — readme_agent_a1, readme_agent_a2, readme_agent_a3, readme_agent_a4, readme_agents_judgement_only [EXTRACTED 1.00]
- **High-level metal-node correction solvers in subtractive embedding** — readme_subtractive_embedding, readme_ccsd, readme_casci, readme_vqe, readme_sqd [EXTRACTED 1.00]

## Communities (95 total, 17 thin omitted)

### Community 0 - "Pipeline"
Cohesion: 0.06
Nodes (8): load_aiida(), MofPipeWorkChain, record_stage(), Backend, Pipeline, StageOutcome, ranking_order_changed(), validate_structures()

### Community 2 - "structures.py"
Cohesion: 0.08
Nodes (25): check_feature_symmetry(), ingest_labels(), _endpoint(), generate_seed_decorations(), take(), build_framework(), canonical_bits(), check_candidate_file() (+17 more)

### Community 3 - "scheme.py"
Cohesion: 0.18
Nodes (8): _models_for(), _row(), scripted_a1(), scripted_a2(), scripted_a4(), scripted_a67(), scripted_policies(), test_a4_revises_an_inadequate_hamiltonian_and_the_second_pass_succeeds()

### Community 4 - "Milestone C/DFT Model Tests"
Cohesion: 0.06
Nodes (25): load_artifacts(), _state(), test_acquisition_is_seeded_and_favours_the_undersampled_uncertain_topology(), test_reference_competition_never_certifies_with_missing_references(), test_refinement_acquires_only_unlabelled_orbits_with_reasons(), test_relaxed_geometry_equivalence_uses_structure_not_energy(), test_rerun_and_interrupted_refinement_reuse_every_dft_job(), test_structure_validation_reports_tools_and_catches_overlaps() (+17 more)

### Community 5 - "hashlib"
Cohesion: 0.36
Nodes (4): main(), _orb(), _relax(), _sha256()

### Community 6 - "test_scheme_pipeline.py"
Cohesion: 0.24
Nodes (5): scheme_project(), scheme_run(), test_every_scheme_box_runs_and_leaves_evidence(), test_scripted_run_uses_one_request_per_role_call_and_records_it(), embedding_protocol()

### Community 7 - "make_record"
Cohesion: 0.08
Nodes (13): content_hash(), JobState, make_record(), StageStatus, check_energy_compatibility(), freeze_physical_split(), freeze_split(), electronic_stage_status() (+5 more)

### Community 8 - "PySCFAdapter"
Cohesion: 0.06
Nodes (11): _carts(), difference_convergence_study(), evaluate_geometry(), formula_units(), _kmesh(), PeriodicDFTBackend, failed(), protocol_fingerprint() (+3 more)

### Community 9 - "screening.py"
Cohesion: 0.18
Nodes (5): MLPotentialBackend, _resolve(), calibrate(), _mixing(), screen()

### Community 10 - "encoding.py"
Cohesion: 0.10
Nodes (18): _ancilla_coefficients(), compile_encoding(), compile_one_hot(), count_constraints(), count_penalty(), decode_one_hot(), degree(), _IntPoly (+10 more)

### Community 11 - "pyscf_worker.py"
Cohesion: 0.11
Nodes (21): basis_and_pseudo_hashes(), build_cell(), _dispersion_model(), Evaluator, _host(), _initial_guess(), main(), parse_dispersion() (+13 more)

### Community 12 - "verify_fixture.py"
Cohesion: 0.21
Nodes (23): bit_string(), canonical(), check_energy_compatibility(), compile_pair_qubo(), correction(), evaluate_qubo(), feasible_states(), features() (+15 more)

### Community 13 - "DFT-fitted QUBO Hamiltonian (step 3)"
Cohesion: 0.10
Nodes (21): BDC / 2-amino-BDC linkers (1:1), Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A), MOF-5 / IRMOF-1 (Zn4O nodes), Physical case recipe: MOF-5 BDC/amino-BDC, Agent A1 (topology selection), AiiDA workflow engine, CASCI, CCSD (+13 more)

### Community 14 - "electronic_solvers.py"
Cohesion: 0.06
Nodes (35): integral_hash(), prepare_active_space(), problem_from_artifact(), read_fcidump(), _require(), compute(), main(), _scf() (+27 more)

### Community 16 - "packets.py"
Cohesion: 0.10
Nodes (26): build_a1_packet(), build_a2_packet(), build_a4_packet(), build_a67_packet(), candidate_quality(), candidate_rows(), compilation_options(), _composition_feasible() (+18 more)

### Community 17 - "Physical Intake Validation Tests"
Cohesion: 0.15
Nodes (20): validate_project(), test_agent_plan_requires_the_agent_policy(), codes(), test_cif_parse_expands_symmetry_and_keeps_provenance(), test_construction_failure_is_reported_never_an_energy(), test_invalid_connector_declaration_caught(), test_invalid_structural_inputs_caught_before_any_calculation(), test_known_parent_gives_checked_slot_lattice() (+12 more)

### Community 19 - "project_spec.py"
Cohesion: 0.15
Nodes (16): requested_cutoff(), tolerance_errors(), protocol_errors(), protocol_errors(), _block_errors(), _cell_label(), _err(), _get() (+8 more)

### Community 20 - "intake.py"
Cohesion: 0.11
Nodes (9): project.json / project_spec.template.json, is_known_feature(), agent_request_ceilings(), _case_from_fidelity(), ProjectSpec, runtime_agent_errors(), topology_checks(), validate_physical_project() (+1 more)

### Community 21 - "Framework Slot Lattice"
Cohesion: 0.11
Nodes (16): build_framework(), build_slot_lattice(), _centroid(), expand_supercell(), formula_counts(), _frac_close(), _fraction(), geometry_hashes() (+8 more)

### Community 22 - "test_refinement_and_gateway.py"
Cohesion: 0.40
Nodes (7): _al(), pipeline(), _refinement(), _small_training_fixture(), test_active_learning_recovers_cubic_model_from_sparse_start(), test_budget_exhaustion_is_not_convergence(), test_more_labels_cannot_fix_missing_interaction_term()

### Community 23 - "PipelineError"
Cohesion: 0.12
Nodes (7): names_for_token(), energy_fields(), exact(), PipelineError, check_no_holdout(), normalize_cell_energy(), SyntheticFixtureBackend

### Community 24 - "make_record"
Cohesion: 0.11
Nodes (12): assemble_corrected_energy(), _blocked(), ClusterBackend, correct_pool(), _molecule_structure(), plan_regions(), run_embedding_benchmark(), _structure() (+4 more)

### Community 25 - "conftest.py"
Cohesion: 0.19
Nodes (10): fixture_core(), harness_json(), cubic(), _hamiltonians(), pairwise(), test_cubic_model_rejected_by_qubo_only_target_but_retained_as_hubo(), test_exact_enumeration_matches_known_minima(), test_qubo_matches_fixture_reference_and_identity() (+2 more)

### Community 26 - "pytest"
Cohesion: 0.12
Nodes (22): codes(), _edit_topologies(), test_cif_input_mode_unsupported(), test_duplicate_label_rejected(), test_empty_energy_set_rejected(), test_fixture_project_validates(), test_graph_relabelled_as_physical_net_rejected(), test_incompatible_energy_records_rejected() (+14 more)

### Community 27 - "generate_fixture.py"
Cohesion: 0.39
Nodes (5): write_json(), energy(), main(), make_record(), make_topology()

### Community 28 - "review_proposal"
Cohesion: 0.28
Nodes (7): review_proposal(), decide(), reject(), _proposal(), test_malformed_proposal(), test_replayed_proposals_are_validated_and_never_executed(), test_valid_proposal_is_accepted_but_not_executed_when_agents_enabled()

### Community 29 - "Synthetic no-agent MOF fixture"
Cohesion: 0.36
Nodes (7): Orbit canonicalization, dedup and cross-graph pooling, Correction modes (none, constant, topology_dependent), Synthetic no-agent MOF fixture, Fixture data files (topologies, candidates, model_candidates, splits, literature_catalog), Synthetic ground-truth energy formula, prism6 (hexagonal prism graph), ring12 (12-site cycle graph)

### Community 30 - "run_pipeline"
Cohesion: 0.10
Nodes (30): load_project(), run_pipeline(), copy_fixture(), runs(), toy_run(), test_holdout_label_smuggled_into_training_halts_run(), _state(), test_acceptance_reports_failure_instead_of_crashing() (+22 more)

### Community 31 - "lint.yml"
Cohesion: 0.18
Nodes (10): jobs, lint, runs-on, steps, name, on, run, uses (+2 more)

### Community 32 - "Fixture integration instructions for coding agent"
Cohesion: 0.14
Nodes (11): Fixture acceptance criteria, finite_substitution_interaction_graph input mode, Fixture integration instructions for coding agent, Composition-preserving QAOA, Exact enumeration (certified minima), Qiskit FakeBrisbane noisy device, Limitations, MUF-7 (+3 more)

### Community 33 - "contracts.py"
Cohesion: 0.29
Nodes (3): _bound(), limits(), test_every_prompt_states_the_bounds_the_response_format_drops()

### Community 34 - "content_hash"
Cohesion: 0.09
Nodes (13): AgentCallError, Cache, cache_key(), call_role(), check_schema(), Ledger, retry_delay(), role_reasoning() (+5 more)

### Community 35 - "test_design_bench.py"
Cohesion: 0.33
Nodes (4): design(), test_design_contract_rejects_invalid_or_constant_hamiltonians(), codes(), test_model_designs_are_compiled_solved_and_scored_against_the_experimental_arrangement()

### Community 36 - "math"
Cohesion: 0.20
Nodes (12): _apply(), build_catalogue(), cluster_value(), _frac_to_cart(), _ikey(), _norm(), pair_key(), parent_sites() (+4 more)

### Community 37 - "PySCF Backend Tests"
Cohesion: 0.27
Nodes (12): evaluate(), run(), settings(), test_forces_and_stress_match_finite_differences(), energy_eV(), test_kpoint_mesh_equals_replicated_cell_at_folded_mesh(), test_relax_reaches_the_declared_force_tolerance(), test_scf_failure_is_reported_without_energy() (+4 more)

### Community 38 - "report.py"
Cohesion: 0.20
Nodes (9): _agent_section(), build_report(), _embedding_section(), _md_table(), not_executed(), _physical_section(), _screening_section(), _topology_section() (+1 more)

### Community 39 - "Ground State Evaluation Stage"
Cohesion: 0.18
Nodes (16): New QuMOF Pipeline Diagram, Agent A1: MOF Topology Selector, Agent A2: QUBO Hamiltonian Constructor, Agent A3: Physical Correctness Checker, Agent A4: QUBO Hamiltonian Adjuster, Classical DFT, Confirmation Stage, Ground State Evaluation Stage (+8 more)

### Community 40 - "cif.py"
Cohesion: 0.07
Nodes (23): _accept(), _clean(), gather_evidence(), LocalPapers, _paper_source(), query_templates(), references_from(), _resolve_calls() (+15 more)

### Community 41 - "Controls: Datasets Config"
Cohesion: 0.13
Nodes (15): datasets, enabled, format, hdf5, id, index, kind, license (+7 more)

### Community 42 - "MUF-7 LLM Benchmark Figure"
Cohesion: 0.20
Nodes (15): MUF-7 LLM Benchmark Figure, A1: QUBO Hamiltonian Construction (NMAE), A2: QAOA QUBO Solution (correct output probability), A2: QAOA Raw Energy Prediction (MAE), A3: VQE Final Structure Prediction, DeepSeek V4 Flash, DeepSeek V4 Pro, Kang's [1] MUF-7 QUBO (+7 more)

### Community 43 - "test_agents.py"
Cohesion: 0.06
Nodes (37): ReplayClient, candidate_descriptors(), _elements_from_formula(), gather_datasets(), _h5_array(), match_score(), project_descriptors(), ReferenceDataset (+29 more)

### Community 45 - "test_model_and_symmetry.py"
Cohesion: 0.16
Nodes (13): read_jsonl(), answer(), status(), spec(), test_decoration_space_and_orbit_quotient(), test_feature_polynomials_match_counts(), test_feature_symmetry_and_swap_reachability(), test_inadequate_family_halts_with_model_inadequate() (+5 more)

### Community 46 - "refinement.py"
Cohesion: 0.15
Nodes (12): feature_vector(), fit_and_select(), predict_exact(), StopReason, check_snapshot_against_split(), merge_snapshots(), assess_refinement(), _diagnose() (+4 more)

### Community 47 - "Controls: Literature Config"
Cohesion: 0.15
Nodes (13): literature, enabled, extra_queries, local_papers_dir, max_passage_chars, max_passages, max_sources, references (+5 more)

### Community 48 - "os"
Cohesion: 0.27
Nodes (5): _candidate_nets(), main(), _quiet(), run(), _substituent_rule()

### Community 49 - "topology_builders.py"
Cohesion: 0.12
Nodes (8): BuildFailure, lattice_info_for_builder(), PormakeBuilder, choose_supercell(), _decoration_check(), generate_topologies(), protocol_errors(), _resolve_python()

### Community 50 - "Controls: OpenRouter Config"
Cohesion: 0.13
Nodes (15): A1, A2, A67, openrouter, api_key, app_title, app_url, base_url (+7 more)

### Community 51 - "repos"
Cohesion: 0.29
Nodes (6): args, id, repos, hooks, repo, rev

### Community 52 - "run_one"
Cohesion: 0.40
Nodes (3): assess(), run_one(), fake_device()

### Community 53 - "run_muf7_full.py"
Cohesion: 0.16
Nodes (8): load_materials(), Builder, cluster_vqe_sqd(), log(), main(), score(), Relaxer, spearman()

### Community 54 - "Controls: Assessment & Cache"
Cohesion: 0.18
Nodes (10): assessment, required_checks, top_k_candidates, cache, dir, enabled, orchestration, engine (+2 more)

### Community 55 - "validation.py"
Cohesion: 0.13
Nodes (11): write_cif(), map_to_parent_slots(), _match(), min_interatomic_distance(), _relaxation_record(), _lengths_angles(), metal_coordination(), mofchecker_check() (+3 more)

### Community 56 - "test_milestone_f.py"
Cohesion: 0.20
Nodes (8): sha(), spec_dict(), write_mof5_scheme_project(), test_ml_screening_deprioritises_only_calibrated_gaps_and_narrows_the_run(), test_store_rejects_a_concurrent_writer(), test_uncalibrated_or_failed_screening_keeps_every_topology(), _toy(), _venv_has()

### Community 57 - "qaoa.py"
Cohesion: 0.06
Nodes (24): deduplicate_candidates(), select_pool(), predict(), bit_string(), complete_assignment(), one_hot_states(), rec(), branch_and_bound() (+16 more)

### Community 58 - "geometry_match.py"
Cohesion: 0.16
Nodes (7): _close_pairs(), equivalence_classes(), equivalent(), fingerprint(), _lattice_params(), supercell_operations(), test_close_pairs_finds_every_image_in_cells_narrower_than_the_cutoff()

### Community 59 - "load_controls"
Cohesion: 0.17
Nodes (3): Controls, normal_requests(), _redact()

### Community 61 - "acquisition.py"
Cohesion: 0.18
Nodes (9): acquisition_model(), _allocate(), bits_of(), _distance(), _normalise(), policy_errors(), _scores(), select_evaluation_batch() (+1 more)

### Community 62 - "CLAUDE.md"
Cohesion: 0.20
Nodes (8): 1. Think Before Coding, 2. Simplicity First, 3. Surgical Changes, 4. Goal-Driven Execution, Base rules, graphify, Linting & formatting (ruff), Type checking (pyright)

### Community 63 - "parse_formula"
Cohesion: 0.40
Nodes (3): parse_formula(), spec_from_recipe(), test_recipe_inventory_is_parsed_from_blocks()

### Community 66 - "cut_region"
Cohesion: 0.15
Nodes (8): cut_region(), add(), position(), _cart_to_frac(), frac_to_cart(), _norm(), ParentSubstitutionBuilder, _sub()

### Community 67 - "Controls: Material Fields"
Cohesion: 0.25
Nodes (8): doi, formula, metals, mofid, name, record_id, topology, columns

### Community 72 - "validate.py"
Cohesion: 0.11
Nodes (20): _allowed_verdicts(), candidate_labels(), _check_model_rows(), _coverage(), _error_state(), _ok_without_errors(), _record_line(), render_assessment() (+12 more)

### Community 73 - "Model M1 (M0 + distance-two pairs)"
Cohesion: 0.16
Nodes (9): Classical exact fixed-composition baseline (924 states), MODEL_INADEQUATE error, UNSUPPORTED_HIGHER_ORDER_WITHOUT_QUADRATIZATION, core_pairwise case, higher_order case, Model M0 (constant + unlike NN pairs), Model M1 (M0 + distance-two pairs), Model M2 (M1 + all-B path triples, cubic) (+1 more)

### Community 74 - "configuration_model.py"
Cohesion: 0.08
Nodes (21): all_model_features(), assign_folds(), candidate_models(), _cluster_prefix(), evaluate_holdout(), expand_tokens(), feature_degree(), feature_polynomial() (+13 more)

### Community 75 - "Controls: MCP Valency"
Cohesion: 0.33
Nodes (6): mcp, valency, api_token, enabled, timeout_s, url

### Community 77 - "qpu_worker.py"
Cohesion: 0.48
Nodes (5): _device(), dicke(), main(), qaoa_circuit(), _scs()

### Community 78 - "Kang et al. design benchmark (agents-design-bench)"
Cohesion: 0.31
Nodes (7): kang_control (paper weighting in term catalogue), Kang, Kim & Kim 2025: Quantum Computing Based Design of Multivariate Porous Materials, Static provenance report (live literature NOT_RUN), Agent A2 (Hamiltonian model design), Cu-THQ-HHTP, Kang et al. design benchmark (agents-design-bench), Py-MV-DBA-COF

### Community 79 - "json"
Cohesion: 0.09
Nodes (21): _merge(), _deep_merge(), base_spec(), formate_cif(), pyscf_dft_protocol(), write_pyscf_toy_project(), test_milestone_c_spec_errors_block_at_intake(), test_round_cap_before_stability_is_budget_exhausted_not_converged() (+13 more)

### Community 80 - "math"
Cohesion: 0.21
Nodes (6): main(), energy(), main(), mirror_pw(), main(), namelist_value()

### Community 82 - "load_controls"
Cohesion: 0.16
Nodes (9): main(), controls_for(), run_benchmark(), work(), controls_for(), OpenRouterClient, load_controls(), test_controls_example_is_a_valid_budget() (+1 more)

### Community 83 - "runner.py"
Cohesion: 0.10
Nodes (6): _parse_tool_result(), ValencyMCP, build_graph(), check_connections(), _local_check(), SequentialGraph

### Community 84 - "design_bench.py"
Cohesion: 0.19
Nodes (11): _fmt(), kang_packet(), kang_spectrum(), _mean(), random_baseline(), _ranks(), render(), rescore() (+3 more)

### Community 85 - "Controls: Budget"
Cohesion: 0.40
Nodes (5): budget, allow_extra_request, allow_model_expansion, max_llm_requests, max_optimisation_rounds

### Community 86 - "Controls: HF Source"
Cohesion: 0.50
Nodes (4): hf, files, repo, revision

### Community 89 - "A3/A67 & MOF Databases"
Cohesion: 0.67
Nodes (3): Agent A3 / A67 (candidate assessment), CoRE MOF 2024 database, QMOF database

### Community 90 - "design.py"
Cohesion: 0.22
Nodes (10): bitstring(), build_packet(), compile_design(), evaluate_polynomial(), feasible_states(), _feasible_states(), qaoa_probabilities(), validate_design() (+2 more)

### Community 95 - "json"
Cohesion: 0.09
Nodes (17): check_run(), _close(), fetch(), _acceptance(), _agent_metrics(), evaluate(), render(), scheme_trace() (+9 more)

### Community 110 - "reasoning"
Cohesion: 0.40
Nodes (5): max_tokens, max_tokens, reasoning, A1, A2

## Ambiguous Edges - Review These
- `refinement.py` → `Optimisation Feedback Loop`  [AMBIGUOUS]
  docs/new_pipeline.png · relation: references

## Knowledge Gaps
- **22 isolated node(s):** `qumof`, `BDC / 2-amino-BDC linkers (1:1)`, `Agent A1 (topology selection)`, `Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A)`, `Agent A1: MOF Topology Selector` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 659 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PipelineError` connect `PipelineError` to `Pipeline`, `structures.py`, `Milestone C/DFT Model Tests`, `hashlib`, `make_record`, `PySCFAdapter`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `make_record`, `conftest.py`, `pytest`, `run_pipeline`, `content_hash`, `math`, `cif.py`, `RunStore`, `refinement.py`, `topology_builders.py`, `test_milestone_f.py`, `qaoa.py`, `acquisition.py`, `parse_formula`, `TopologySpec`, `cut_region`, `configuration_model.py`, `select_topologies`, `json`, `load_controls`, `runner.py`, `json`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `PipelineError` (e.g. with `compute()` and `fit_and_select()`) actually correct?**
  _`PipelineError` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `qumof`, `BDC / 2-amino-BDC linkers (1:1)`, `Agent A1 (topology selection)` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.05563093622795115 - nodes in this community are weakly interconnected._
- **Why does `make_record()` connect `make_record` to `Pipeline`, `structures.py`, `PySCFAdapter`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `Physical Intake Validation Tests`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `PipelineError`, `make_record`, `review_proposal`, `run_pipeline`, `content_hash`, `report.py`, `RunStore`, `refinement.py`, `validation.py`, `qaoa.py`, `acquisition.py`, `configuration_model.py`, `runner.py`, `json`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `load_project()` (e.g. with `runs()` and `toy_run()`) actually correct?**
  _`load_project()` has 7 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `refinement.py` and `Optimisation Feedback Loop`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._