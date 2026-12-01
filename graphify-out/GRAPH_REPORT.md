# Graph Report - qumof  (2026-12-01)

## Corpus Check
- 120 files · ~120,109 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: .jsonl 10, (none) 6, .xyz 1)

## Summary
- 1788 nodes · 4649 edges · 95 communities (78 shown, 17 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 270 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aabb71cb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Pipeline
- structures.py
- scheme.py
- Milestone C/DFT Model Tests
- dft.py
- qaoa.py
- contract.py
- transfer.py
- screening.py
- encoding.py
- pyscf_worker.py
- No-Agent Fixture Core
- Toy Framework Test Helpers
- electronic_solvers.py
- test_agents.py
- packets.py
- Physical Intake Validation Tests
- contract.py
- project_spec.py
- intake.py
- Framework Slot Lattice
- Ground State Evaluation Stage
- design.py
- make_record
- review_proposal
- Intake Contract Tests
- DFT-fitted QUBO Hamiltonian (step 3)
- design_bench.py
- aiida_engine.py
- load_project
- lint.yml
- qumof/datasets.py
- run_one
- call_role
- PipelineError
- math
- PySCF Backend Tests
- report.py
- Encoding/Solver Tests & Conftest
- cif.py
- Controls: Datasets Config
- MUF-7 LLM Benchmark Figure
- agents/datasets.py
- RunStore
- conftest.py
- refinement.py
- Controls: Literature Config
- literature.py
- topology_builders.py
- Controls: OpenRouter Config
- repos
- ReplayClient
- pathlib
- Controls: Assessment & Cache
- validation.py
- evaluate.py
- optimization.py
- geometry_match.py
- load_controls
- __main__.py
- acquisition.py
- CLAUDE.md
- active_space.py
- TopologySpec
- parse_formula
- cut_region
- Controls: Material Fields
- cluster_worker.py
- validate.py
- test_milestone_d.py
- references.py
- Controls: MCP Valency
- select_topologies
- qpu_worker.py
- controls
- validate_assessment
- render_assessment
- mock_mlip.py
- test_openrouter_request_follows_the_guide
- fake_device
- Controls: Budget
- Controls: HF Source
- Controls: Agent Token Limits
- A3/A67 & MOF Databases
- dft_protocol_errors
- protocol_errors
- Package Metadata
- Next Steps

## God Nodes (most connected - your core abstractions)
1. `PipelineError` - 162 edges
2. `make_record()` - 85 edges
3. `load_project()` - 82 edges
4. `Pipeline` - 51 edges
5. `content_hash()` - 49 edges
6. `StageStatus` - 48 edges
7. `run_pipeline()` - 48 edges
8. `RunStore` - 43 edges
9. `AgentRun` - 37 edges
10. `validate_project()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `test_job_restart_reuses_successful_work()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `test_physical_pipeline_completes_with_dft_ranking()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `codes()` --calls--> `validate_hamiltonian_proposal()`  [INFERRED]
  tests/test_agents.py → src/qumof/agents/validate.py
- `MOF-5 / IRMOF-1 (Zn4O nodes)` --conceptually_related_to--> `MUF-7 full-scheme run (approximate)`  [INFERRED]
  mof_no_agent_fixture/physical_case/README.md → README.md
- `Agents make judgement calls only (schema-validated)` --semantically_similar_to--> `Agent policy boundaries table`  [INFERRED] [semantically similar]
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
Cohesion: 0.10
Nodes (5): electronic_stage_status(), Pipeline, StageOutcome, ranking_order_changed(), validate_structures()

### Community 2 - "structures.py"
Cohesion: 0.14
Nodes (11): build_framework(), check_candidate_file(), decode_species(), define_decoration_space(), feasible_states(), make_decoration(), n_ones_of(), states_of() (+3 more)

### Community 3 - "scheme.py"
Cohesion: 0.13
Nodes (11): _load(), _models_for(), _row(), scheme_trace(), scripted_a1(), scripted_a2(), scripted_a4(), scripted_a67() (+3 more)

### Community 4 - "Milestone C/DFT Model Tests"
Cohesion: 0.05
Nodes (27): take(), load_artifacts(), _state(), test_acquisition_is_seeded_and_favours_the_undersampled_uncertain_topology(), test_reference_competition_never_certifies_with_missing_references(), test_refinement_acquires_only_unlabelled_orbits_with_reasons(), test_relaxed_geometry_equivalence_uses_structure_not_energy(), test_rerun_and_interrupted_refinement_reuse_every_dft_job() (+19 more)

### Community 5 - "dft.py"
Cohesion: 0.06
Nodes (12): JobState, _carts(), difference_convergence_study(), evaluate_geometry(), formula_units(), _kmesh(), PeriodicDFTBackend, failed() (+4 more)

### Community 6 - "qaoa.py"
Cohesion: 0.11
Nodes (16): qaoa_probabilities(), predict(), one_hot_states(), rec(), simulated_annealing(), apply_mixer(), evolve(), exchange_pairs() (+8 more)

### Community 7 - "contract.py"
Cohesion: 0.13
Nodes (5): cache_key(), canonical_json(), content_hash(), energy_fields(), _json_default()

### Community 8 - "transfer.py"
Cohesion: 0.16
Nodes (10): deduplicate_candidates(), bit_string(), table_from_result(), canonical_bits(), orbit_id(), is_replica(), _key(), native_states() (+2 more)

### Community 9 - "screening.py"
Cohesion: 0.12
Nodes (8): ML-potential screening (orb-v3 + D3BJ), MLPotentialBackend, _resolve(), calibrate(), _endpoint(), generate_seed_decorations(), _mixing(), screen()

### Community 10 - "encoding.py"
Cohesion: 0.11
Nodes (17): _ancilla_coefficients(), compile_encoding(), compile_one_hot(), count_constraints(), count_penalty(), decode_one_hot(), degree(), one_hot_energy() (+9 more)

### Community 11 - "pyscf_worker.py"
Cohesion: 0.11
Nodes (21): basis_and_pseudo_hashes(), build_cell(), _dispersion_model(), Evaluator, _host(), _initial_guess(), main(), parse_dispersion() (+13 more)

### Community 12 - "No-Agent Fixture Core"
Cohesion: 0.10
Nodes (43): Fixture acceptance criteria, finite_substitution_interaction_graph input mode, Fixture integration instructions for coding agent, Orbit canonicalization, dedup and cross-graph pooling, BDC / 2-amino-BDC linkers (1:1), Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A), MOF-5 / IRMOF-1 (Zn4O nodes), Physical case recipe: MOF-5 BDC/amino-BDC (+35 more)

### Community 13 - "Toy Framework Test Helpers"
Cohesion: 0.08
Nodes (30): _deep_merge(), sha(), spec_dict(), write_mof5_scheme_project(), base_spec(), formate_cif(), pyscf_dft_protocol(), write_pyscf_toy_project() (+22 more)

### Community 14 - "electronic_solvers.py"
Cohesion: 0.14
Nodes (16): _apply(), exact_diagonalization(), hamiltonian_matrix(), _np(), _problem(), pyscf_casci(), _recover(), _result() (+8 more)

### Community 15 - "test_agents.py"
Cohesion: 0.19
Nodes (15): a1(), a2(), a67(), run_agents(), test_a1_selects_topologies_from_the_brief_and_the_pipeline_analyses_only_those(), test_a2_validation_rejects_dropped_triplets_and_policy_changes(), codes(), test_agent_plan_requires_the_agent_policy() (+7 more)

### Community 16 - "packets.py"
Cohesion: 0.06
Nodes (30): build_a1_packet(), build_a2_packet(), build_a4_packet(), build_a67_packet(), candidate_quality(), candidate_rows(), compilation_options(), _composition_feasible() (+22 more)

### Community 17 - "Physical Intake Validation Tests"
Cohesion: 0.11
Nodes (25): validate_project(), test_fixture_project_validates(), test_runtime_agents_enabled_blocks_run(), test_milestone_c_spec_errors_block_at_intake(), test_pipeline_quantum_benchmark_with_quadratization(), codes(), test_cif_parse_expands_symmetry_and_keeps_provenance(), test_construction_failure_is_reported_never_an_energy() (+17 more)

### Community 18 - "contract.py"
Cohesion: 0.08
Nodes (18): assign_folds(), candidate_models(), _cluster_prefix(), evaluate_holdout(), expand_tokens(), feature_degree(), feature_polynomial(), feature_value() (+10 more)

### Community 19 - "project_spec.py"
Cohesion: 0.16
Nodes (16): requested_cutoff(), tolerance_errors(), protocol_errors(), _block_errors(), _cell_label(), _err(), _get(), load_physical_project() (+8 more)

### Community 20 - "intake.py"
Cohesion: 0.12
Nodes (8): project.json / project_spec.template.json, is_known_feature(), agent_request_ceilings(), _case_from_fidelity(), ProjectSpec, runtime_agent_errors(), topology_checks(), validate_physical_project()

### Community 21 - "Framework Slot Lattice"
Cohesion: 0.09
Nodes (18): write_cif(), build_framework(), build_slot_lattice(), _centroid(), _components(), expand_supercell(), formula_counts(), _frac_close() (+10 more)

### Community 22 - "Ground State Evaluation Stage"
Cohesion: 0.18
Nodes (16): New QuMOF Pipeline Diagram, Agent A1: MOF Topology Selector, Agent A2: QUBO Hamiltonian Constructor, Agent A3: Physical Correctness Checker, Agent A4: QUBO Hamiltonian Adjuster, Classical DFT, Confirmation Stage, Ground State Evaluation Stage (+8 more)

### Community 23 - "design.py"
Cohesion: 0.18
Nodes (8): compile_design(), feasible_states(), _feasible_states(), validate_design(), _weight(), design(), test_design_contract_rejects_invalid_or_constant_hamiltonians(), codes()

### Community 24 - "make_record"
Cohesion: 0.09
Nodes (18): select_pool(), make_record(), StageStatus, assemble_corrected_energy(), _blocked(), ClusterBackend, correct_pool(), _molecule_structure() (+10 more)

### Community 25 - "review_proposal"
Cohesion: 0.28
Nodes (7): review_proposal(), decide(), reject(), _proposal(), test_malformed_proposal(), test_replayed_proposals_are_validated_and_never_executed(), test_valid_proposal_is_accepted_but_not_executed_when_agents_enabled()

### Community 26 - "Intake Contract Tests"
Cohesion: 0.14
Nodes (20): codes(), _edit_topologies(), test_cif_input_mode_unsupported(), test_duplicate_label_rejected(), test_empty_energy_set_rejected(), test_graph_relabelled_as_physical_net_rejected(), test_incompatible_energy_records_rejected(), test_ingest_rejects_corrupted_labels() (+12 more)

### Community 27 - "DFT-fitted QUBO Hamiltonian (step 3)"
Cohesion: 0.05
Nodes (34): kang_control (paper weighting in term catalogue), Kang, Kim & Kim 2025: Quantum Computing Based Design of Multivariate Porous Materials, Classical exact fixed-composition baseline (924 states), MODEL_INADEQUATE error, Static provenance report (live literature NOT_RUN), UNSUPPORTED_HIGHER_ORDER_WITHOUT_QUADRATIZATION, core_pairwise case, Fixture data files (topologies, candidates, model_candidates, splits, literature_catalog) (+26 more)

### Community 28 - "design_bench.py"
Cohesion: 0.15
Nodes (17): assess(), _fmt(), kang_packet(), kang_spectrum(), main(), _mean(), random_baseline(), _ranks() (+9 more)

### Community 29 - "aiida_engine.py"
Cohesion: 0.10
Nodes (6): AiiDA workflow engine, Optional extras (agents, mlip, topology, qpu, aiida, gpu), PORMAKE, load_aiida(), MofPipeWorkChain, record_stage()

### Community 30 - "load_project"
Cohesion: 0.11
Nodes (25): load_project(), run_pipeline(), runs(), toy_run(), test_normal_run_makes_three_requests_and_reproduces_the_deterministic_result(), _state(), test_acceptance_reports_failure_instead_of_crashing(), test_failed_evaluator_job_never_becomes_energy() (+17 more)

### Community 31 - "lint.yml"
Cohesion: 0.18
Nodes (10): jobs, lint, runs-on, steps, name, on, run, uses (+2 more)

### Community 32 - "qumof/datasets.py"
Cohesion: 0.14
Nodes (6): exact(), ingest_labels(), normalize_cell_energy(), SyntheticFixtureBackend, configuration_id(), validate_occupation()

### Community 33 - "run_one"
Cohesion: 0.18
Nodes (3): work(), OpenRouterClient, transport_schema()

### Community 34 - "call_role"
Cohesion: 0.21
Nodes (6): AgentCallError, Cache, call_role(), check_schema(), Ledger, ask_design()

### Community 35 - "PipelineError"
Cohesion: 0.07
Nodes (11): SequentialGraph, names_for_token(), check_feature_symmetry(), PipelineError, check_energy_compatibility(), check_no_holdout(), check_snapshot_against_split(), freeze_physical_split() (+3 more)

### Community 36 - "math"
Cohesion: 0.17
Nodes (13): _apply(), build_catalogue(), cluster_polynomial(), cluster_value(), _frac_to_cart(), _ikey(), _norm(), pair_key() (+5 more)

### Community 37 - "PySCF Backend Tests"
Cohesion: 0.23
Nodes (13): evaluate(), run(), settings(), test_forces_and_stress_match_finite_differences(), energy_eV(), test_kpoint_mesh_equals_replicated_cell_at_folded_mesh(), test_pyscf_protocol_errors_block_at_intake(), test_relax_reaches_the_declared_force_tolerance() (+5 more)

### Community 38 - "report.py"
Cohesion: 0.15
Nodes (10): Backend, _agent_section(), build_report(), _embedding_section(), _md_table(), not_executed(), _physical_section(), _screening_section() (+2 more)

### Community 39 - "Encoding/Solver Tests & Conftest"
Cohesion: 0.23
Nodes (9): fixture_core(), cubic(), _hamiltonians(), pairwise(), test_cubic_model_rejected_by_qubo_only_target_but_retained_as_hubo(), test_exact_enumeration_matches_known_minima(), test_qubo_matches_fixture_reference_and_identity(), test_simulated_annealing_agrees_with_exact() (+1 more)

### Community 40 - "cif.py"
Cohesion: 0.14
Nodes (13): apply_symop(), cell_matrix(), cif_number(), _frac_distance(), _leading(), Loop, _loop_with(), parse_cif() (+5 more)

### Community 41 - "Controls: Datasets Config"
Cohesion: 0.13
Nodes (15): datasets, enabled, format, hdf5, id, index, kind, license (+7 more)

### Community 42 - "MUF-7 LLM Benchmark Figure"
Cohesion: 0.20
Nodes (15): MUF-7 LLM Benchmark Figure, A1: QUBO Hamiltonian Construction (NMAE), A2: QAOA QUBO Solution (correct output probability), A2: QAOA Raw Energy Prediction (MAE), A3: VQE Final Structure Prediction, DeepSeek V4 Flash, DeepSeek V4 Pro, Kang's [1] MUF-7 QUBO (+7 more)

### Community 43 - "agents/datasets.py"
Cohesion: 0.14
Nodes (12): candidate_descriptors(), _elements_from_formula(), gather_datasets(), _h5_array(), match_score(), project_descriptors(), ReferenceDataset, _sha256() (+4 more)

### Community 45 - "conftest.py"
Cohesion: 0.10
Nodes (24): learner_path(), _read_json(), _read_jsonl(), copy_fixture(), harness_json(), read_jsonl(), main(), test_holdout_label_smuggled_into_training_halts_run() (+16 more)

### Community 46 - "refinement.py"
Cohesion: 0.14
Nodes (11): feature_vector(), fit_and_select(), predict_exact(), StopReason, merge_snapshots(), assess_refinement(), _diagnose(), _labels_from_results() (+3 more)

### Community 47 - "Controls: Literature Config"
Cohesion: 0.15
Nodes (13): literature, enabled, extra_queries, local_papers_dir, max_passage_chars, max_passages, max_sources, references (+5 more)

### Community 48 - "literature.py"
Cohesion: 0.06
Nodes (23): _accept(), _clean(), gather_evidence(), LocalPapers, _paper_source(), _parse_tool_result(), query_templates(), references_from() (+15 more)

### Community 49 - "topology_builders.py"
Cohesion: 0.19
Nodes (6): lattice_info_for_builder(), choose_supercell(), _decoration_check(), generate_topologies(), protocol_errors(), _resolve_python()

### Community 50 - "Controls: OpenRouter Config"
Cohesion: 0.17
Nodes (12): openrouter, api_key, app_title, app_url, base_url, deadline_s, model, provider (+4 more)

### Community 51 - "repos"
Cohesion: 0.29
Nodes (6): args, id, repos, hooks, repo, rev

### Community 53 - "pathlib"
Cohesion: 0.12
Nodes (10): load_materials(), Builder, cluster_vqe_sqd(), log(), main(), score(), Relaxer, spearman() (+2 more)

### Community 54 - "Controls: Assessment & Cache"
Cohesion: 0.18
Nodes (10): assessment, required_checks, top_k_candidates, cache, dir, enabled, orchestration, engine (+2 more)

### Community 55 - "validation.py"
Cohesion: 0.15
Nodes (10): map_to_parent_slots(), _match(), min_interatomic_distance(), _relaxation_record(), _lengths_angles(), metal_coordination(), mofchecker_check(), _structure() (+2 more)

### Community 56 - "evaluate.py"
Cohesion: 0.22
Nodes (6): check_run(), _close(), _acceptance(), _agent_metrics(), evaluate(), render()

### Community 57 - "optimization.py"
Cohesion: 0.11
Nodes (8): Composition-preserving QAOA, Exact enumeration (certified minima), complete_assignment(), _IntPoly, branch_and_bound(), exact_enumeration(), quantum_solver_status(), require_single_count()

### Community 58 - "geometry_match.py"
Cohesion: 0.17
Nodes (6): _close_pairs(), equivalence_classes(), equivalent(), fingerprint(), _lattice_params(), supercell_operations()

### Community 59 - "load_controls"
Cohesion: 0.14
Nodes (6): Controls, load_controls(), _merge(), normal_requests(), _redact(), test_controls_use_environment_secrets_and_never_expose_them()

### Community 60 - "__main__.py"
Cohesion: 0.17
Nodes (10): fetch(), check_connections(), _local_check(), run_pipeline_aiida(), run_electronic_benchmark(), solver_consistency(), _accept(), _agents() (+2 more)

### Community 61 - "acquisition.py"
Cohesion: 0.18
Nodes (9): acquisition_model(), _allocate(), bits_of(), _distance(), _normalise(), policy_errors(), _scores(), select_evaluation_batch() (+1 more)

### Community 62 - "CLAUDE.md"
Cohesion: 0.20
Nodes (8): 1. Think Before Coding, 2. Simplicity First, 3. Surgical Changes, 4. Goal-Driven Execution, Base rules, graphify, Linting & formatting (ruff), Type checking (pyright)

### Community 63 - "active_space.py"
Cohesion: 0.17
Nodes (7): integral_hash(), prepare_active_space(), problem_from_artifact(), read_fcidump(), _require(), test_electronic_solvers_agree_on_identical_tiny_hamiltonian(), test_vqe_refuses_generators_outside_the_closed_form()

### Community 65 - "parse_formula"
Cohesion: 0.40
Nodes (3): parse_formula(), spec_from_recipe(), test_recipe_inventory_is_parsed_from_blocks()

### Community 66 - "cut_region"
Cohesion: 0.10
Nodes (11): cut_region(), add(), position(), BuildFailure, _cart_to_frac(), frac_to_cart(), _norm(), ParentSubstitutionBuilder (+3 more)

### Community 67 - "Controls: Material Fields"
Cohesion: 0.25
Nodes (8): doi, formula, metals, mofid, name, record_id, topology, columns

### Community 71 - "cluster_worker.py"
Cohesion: 0.38
Nodes (4): compute(), main(), _scf(), energy()

### Community 72 - "validate.py"
Cohesion: 0.25
Nodes (8): _check_model_rows(), _coverage(), _error_state(), _ok_without_errors(), _result(), validate_hamiltonian_proposal(), validate_optimisation(), validate_setup()

### Community 73 - "test_milestone_d.py"
Cohesion: 0.27
Nodes (6): _hamiltonians(), test_branch_and_bound_agrees_and_reports_honest_gaps(), test_penalty_bound_sublattice_counts_and_one_hot(), test_qaoa_benchmark_agrees_with_exact_and_records_provenance(), test_qaoa_mixers_preserve_constraints_and_bit_order_errors_are_caught(), test_quadratized_cubic_model_reproduces_feasible_cost()

### Community 74 - "references.py"
Cohesion: 0.32
Nodes (4): least_squares_exact(), solve_exact(), evaluate_reference_mixtures(), mixture_balance()

### Community 75 - "Controls: MCP Valency"
Cohesion: 0.33
Nodes (6): mcp, valency, api_token, enabled, timeout_s, url

### Community 77 - "qpu_worker.py"
Cohesion: 0.48
Nodes (5): _device(), dicke(), main(), qaoa_circuit(), _scs()

### Community 78 - "controls"
Cohesion: 0.29
Nodes (4): controls(), FakeValency, test_langgraph_and_sequential_engines_take_the_same_route(), test_literature_resolves_aliases_strictly_and_ranks_local_full_text()

### Community 79 - "validate_assessment"
Cohesion: 0.47
Nodes (6): _allowed_verdicts(), validate_assessment(), _a67_packet(), test_a67_cannot_upgrade_checks_or_cite_unsupplied_evidence(), codes(), physical()

### Community 80 - "render_assessment"
Cohesion: 0.40
Nodes (5): _record_line(), render_assessment(), number(), ref(), _source_line()

### Community 81 - "mock_mlip.py"
Cohesion: 0.47
Nodes (3): energy(), main(), mirror_pw()

### Community 85 - "Controls: Budget"
Cohesion: 0.50
Nodes (4): budget, allow_extra_request, allow_model_expansion, max_llm_requests

### Community 86 - "Controls: HF Source"
Cohesion: 0.50
Nodes (4): hf, files, repo, revision

### Community 87 - "Controls: Agent Token Limits"
Cohesion: 0.50
Nodes (4): A1, A2, A67, max_tokens

### Community 89 - "A3/A67 & MOF Databases"
Cohesion: 0.67
Nodes (3): Agent A3 / A67 (candidate assessment), CoRE MOF 2024 database, QMOF database

## Ambiguous Edges - Review These
- `refinement.py` → `Optimisation Feedback Loop`  [AMBIGUOUS]
  docs/new_pipeline.png · relation: references

## Knowledge Gaps
- **22 isolated node(s):** `qumof`, `Agent A1: MOF Topology Selector`, `Agent A3: Physical Correctness Checker`, `BDC / 2-amino-BDC linkers (1:1)`, `Agent A1 (topology selection)` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 644 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PipelineError` connect `PipelineError` to `Pipeline`, `structures.py`, `Milestone C/DFT Model Tests`, `dft.py`, `qaoa.py`, `contract.py`, `transfer.py`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `packets.py`, `contract.py`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `make_record`, `Intake Contract Tests`, `aiida_engine.py`, `load_project`, `qumof/datasets.py`, `call_role`, `math`, `report.py`, `Encoding/Solver Tests & Conftest`, `cif.py`, `RunStore`, `conftest.py`, `refinement.py`, `topology_builders.py`, `optimization.py`, `load_controls`, `__main__.py`, `acquisition.py`, `active_space.py`, `TopologySpec`, `parse_formula`, `cut_region`, `cluster_worker.py`, `references.py`, `select_topologies`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `PipelineError` (e.g. with `SequentialGraph` and `compute()`) actually correct?**
  _`PipelineError` has 29 INFERRED edges - model-reasoned connections that need verification._
- **What connects `qumof`, `Agent A1: MOF Topology Selector`, `Agent A3: Physical Correctness Checker` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.09797979797979799 - nodes in this community are weakly interconnected._
- **Why does `make_record()` connect `make_record` to `Pipeline`, `structures.py`, `dft.py`, `qaoa.py`, `contract.py`, `transfer.py`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `Physical Intake Validation Tests`, `contract.py`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `review_proposal`, `qumof/datasets.py`, `PipelineError`, `report.py`, `RunStore`, `conftest.py`, `refinement.py`, `validation.py`, `optimization.py`, `__main__.py`, `acquisition.py`, `active_space.py`, `references.py`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `load_project()` (e.g. with `runs()` and `toy_run()`) actually correct?**
  _`load_project()` has 7 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `refinement.py` and `Optimisation Feedback Loop`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._