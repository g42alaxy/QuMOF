# Graph Report - qumof  (2026-12-01)

## Corpus Check
- 120 files · ~121,466 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: .jsonl 10, (none) 6, .xyz 1)

## Summary
- 1811 nodes · 4689 edges · 114 communities (89 shown, 25 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 283 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f5c32f45`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Pipeline
- structures.py
- scheme.py
- Milestone C/DFT Model Tests
- dft.py
- qaoa.py
- orchestrator.py
- PySCFAdapter
- screening.py
- encoding.py
- pyscf_worker.py
- verify_fixture.py
- Physical case recipe: MOF-5 BDC/amino-BDC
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
- literature.py
- __main__.py
- aiida_engine.py
- run_pipeline
- lint.yml
- Agents make judgement calls only (schema-validated)
- contracts.py
- content_hash
- protocol_errors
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
- make_record
- Controls: Literature Config
- os
- content_hash
- Controls: OpenRouter Config
- repos
- hashlib
- run_muf7_full.py
- Controls: Assessment & Cache
- validation.py
- test_milestone_f.py
- optimization.py
- geometry_match.py
- load_controls
- LocalPapers
- acquisition.py
- CLAUDE.md
- test_milestone_d.py
- TopologySpec
- ._physical_refinement
- cut_region
- Controls: Material Fields
- .physical_spec
- validate.py
- Model M1 (M0 + distance-two pairs)
- configuration_model.py
- Controls: MCP Valency
- select_topologies
- qpu_worker.py
- Kang et al. design benchmark (agents-design-bench)
- json
- sys
- verify_mixer_preserves_constraints
- run_benchmark
- runner.py
- design_bench.py
- Controls: Budget
- Controls: HF Source
- ._physical_structures
- A3/A67 & MOF Databases
- test_design_bench.py
- protocol_errors
- Package Metadata
- Next Steps
- store.py
- feature_vector
- Subtractive embedding at metal nodes
- candidates.py
- DFT-fitted QUBO Hamiltonian (step 3)
- build_framework
- _IntPoly
- dft_protocol_errors
- test_pipeline_end_to_end.py
- fit_diagnostics
- deconstruct
- Deterministic Hamiltonian selection
- render_assessment
- model_features
- reasoning
- PormakeBuilder
- leading_sets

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
- `test_vqe_refuses_generators_outside_the_closed_form()` --calls--> `prepare_active_space()`  [INFERRED]
  tests/test_milestone_d.py → src/qumof/active_space.py
- `MOF-5 / IRMOF-1 (Zn4O nodes)` --conceptually_related_to--> `MUF-7 full-scheme run (approximate)`  [INFERRED]
  mof_no_agent_fixture/physical_case/README.md → README.md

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

## Communities (114 total, 25 thin omitted)

### Community 0 - "Pipeline"
Cohesion: 0.20
Nodes (3): Pipeline, StageOutcome, validate_structures()

### Community 2 - "structures.py"
Cohesion: 0.11
Nodes (15): build_framework(), canonical_bits(), check_candidate_file(), configuration_id(), decode_species(), make_decoration(), orbit_id(), screen_topologies() (+7 more)

### Community 3 - "scheme.py"
Cohesion: 0.14
Nodes (10): _models_for(), _row(), scheme_trace(), scripted_a1(), scripted_a2(), scripted_a4(), scripted_a67(), scripted_policies() (+2 more)

### Community 4 - "Milestone C/DFT Model Tests"
Cohesion: 0.05
Nodes (28): take(), load_artifacts(), answer(), _state(), test_acquisition_is_seeded_and_favours_the_undersampled_uncertain_topology(), test_reference_competition_never_certifies_with_missing_references(), test_refinement_acquires_only_unlabelled_orbits_with_reasons(), test_relaxed_geometry_equivalence_uses_structure_not_energy() (+20 more)

### Community 5 - "dft.py"
Cohesion: 0.13
Nodes (6): difference_convergence_study(), evaluate_geometry(), formula_units(), PeriodicDFTBackend, failed(), protocol_fingerprint()

### Community 6 - "qaoa.py"
Cohesion: 0.16
Nodes (12): qaoa_probabilities(), complete_assignment(), one_hot_states(), rec(), apply_mixer(), evolve(), exchange_pairs(), nelder_mead() (+4 more)

### Community 7 - "orchestrator.py"
Cohesion: 0.11
Nodes (6): energy_fields(), JobState, StageStatus, electronic_stage_status(), evaluate_reference_mixtures(), mixture_balance()

### Community 8 - "PySCFAdapter"
Cohesion: 0.11
Nodes (5): _carts(), _kmesh(), PySCFAdapter, QuantumEspressoAdapter, stress_tolerance_kbar()

### Community 9 - "screening.py"
Cohesion: 0.17
Nodes (6): MLPotentialBackend, calibrate(), _endpoint(), generate_seed_decorations(), _mixing(), screen()

### Community 10 - "encoding.py"
Cohesion: 0.13
Nodes (15): compile_encoding(), compile_one_hot(), count_constraints(), count_penalty(), decode_one_hot(), degree(), one_hot_energy(), penalty_polynomial() (+7 more)

### Community 11 - "pyscf_worker.py"
Cohesion: 0.11
Nodes (21): basis_and_pseudo_hashes(), build_cell(), _dispersion_model(), Evaluator, _host(), _initial_guess(), main(), parse_dispersion() (+13 more)

### Community 12 - "verify_fixture.py"
Cohesion: 0.10
Nodes (41): Fixture acceptance criteria, finite_substitution_interaction_graph input mode, Fixture integration instructions for coding agent, Orbit canonicalization, dedup and cross-graph pooling, Static provenance report (live literature NOT_RUN), Correction modes (none, constant, topology_dependent), Synthetic no-agent MOF fixture, Fixture data files (topologies, candidates, model_candidates, splits, literature_catalog) (+33 more)

### Community 13 - "Physical case recipe: MOF-5 BDC/amino-BDC"
Cohesion: 0.18
Nodes (9): BDC / 2-amino-BDC linkers (1:1), Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A), MOF-5 / IRMOF-1 (Zn4O nodes), Physical case recipe: MOF-5 BDC/amino-BDC, Agent A1 (topology selection), AiiDA workflow engine, ML-potential screening (orb-v3 + D3BJ), Optional extras (agents, mlip, topology, qpu, aiida, gpu) (+1 more)

### Community 14 - "electronic_solvers.py"
Cohesion: 0.09
Nodes (25): problem_from_artifact(), read_fcidump(), compute(), main(), _scf(), _apply(), exact_diagonalization(), hamiltonian_matrix() (+17 more)

### Community 15 - "AgentRun"
Cohesion: 0.15
Nodes (3): AgentRun, AgentState, scheme_run()

### Community 16 - "packets.py"
Cohesion: 0.13
Nodes (22): build_a1_packet(), build_a2_packet(), build_a4_packet(), build_a67_packet(), candidate_rows(), compilation_options(), _composition_feasible(), constraint_policy_id() (+14 more)

### Community 17 - "Physical Intake Validation Tests"
Cohesion: 0.11
Nodes (23): validate_project(), test_agent_plan_requires_the_agent_policy(), test_fixture_project_validates(), test_milestone_c_spec_errors_block_at_intake(), test_pipeline_quantum_benchmark_with_quadratization(), codes(), test_construction_failure_is_reported_never_an_energy(), test_invalid_connector_declaration_caught() (+15 more)

### Community 19 - "project_spec.py"
Cohesion: 0.13
Nodes (18): requested_cutoff(), tolerance_errors(), protocol_errors(), _block_errors(), _cell_label(), _err(), _get(), load_physical_project() (+10 more)

### Community 20 - "intake.py"
Cohesion: 0.10
Nodes (11): project.json / project_spec.template.json, is_known_feature(), is_transferable(), agent_request_ceilings(), learner_path(), ProjectSpec, _read_json(), _read_jsonl() (+3 more)

### Community 21 - "Framework Slot Lattice"
Cohesion: 0.12
Nodes (13): build_slot_lattice(), _centroid(), expand_supercell(), _frac_close(), _fraction(), _ratio(), slot_graph(), _slot_key() (+5 more)

### Community 22 - "test_refinement_and_gateway.py"
Cohesion: 0.19
Nodes (14): review_proposal(), decide(), reject(), _al(), pipeline(), _proposal(), _refinement(), _small_training_fixture() (+6 more)

### Community 23 - "PipelineError"
Cohesion: 0.17
Nodes (4): PipelineError, check_no_holdout(), SyntheticFixtureBackend, validate_occupation()

### Community 24 - "make_record"
Cohesion: 0.16
Nodes (7): assemble_corrected_energy(), _blocked(), ClusterBackend, correct_pool(), plan_regions(), _structure(), validate_scheme()

### Community 25 - "conftest.py"
Cohesion: 0.23
Nodes (9): fixture_core(), cubic(), _hamiltonians(), pairwise(), test_cubic_model_rejected_by_qubo_only_target_but_retained_as_hubo(), test_exact_enumeration_matches_known_minima(), test_qubo_matches_fixture_reference_and_identity(), test_simulated_annealing_agrees_with_exact() (+1 more)

### Community 26 - "pytest"
Cohesion: 0.20
Nodes (16): codes(), _edit_topologies(), test_cif_input_mode_unsupported(), test_duplicate_label_rejected(), test_empty_energy_set_rejected(), test_graph_relabelled_as_physical_net_rejected(), test_incompatible_energy_records_rejected(), test_ingest_rejects_corrupted_labels() (+8 more)

### Community 27 - "literature.py"
Cohesion: 0.22
Nodes (9): _accept(), _clean(), gather_evidence(), _paper_source(), query_templates(), references_from(), _resolve_calls(), title_similarity() (+1 more)

### Community 28 - "__main__.py"
Cohesion: 0.14
Nodes (10): ReplayClient, fetch(), load_aiida(), run_pipeline_aiida(), _molecule_structure(), run_embedding_benchmark(), _accept(), _agents() (+2 more)

### Community 30 - "run_pipeline"
Cohesion: 0.10
Nodes (30): _case_from_fidelity(), load_project(), run_pipeline(), copy_fixture(), runs(), toy_run(), test_holdout_label_smuggled_into_training_halts_run(), _state() (+22 more)

### Community 31 - "lint.yml"
Cohesion: 0.18
Nodes (10): jobs, lint, runs-on, steps, name, on, run, uses (+2 more)

### Community 32 - "Agents make judgement calls only (schema-validated)"
Cohesion: 0.33
Nodes (4): MUF-7, OpenRouter, Qwen 3.8 models (flash, max), Results on MUF-7

### Community 33 - "contracts.py"
Cohesion: 0.20
Nodes (4): _bound(), limits(), transport_schema(), test_every_prompt_states_the_bounds_the_response_format_drops()

### Community 34 - "content_hash"
Cohesion: 0.11
Nodes (10): AgentCallError, Cache, cache_key(), call_role(), check_schema(), Ledger, role_reasoning(), ask_design() (+2 more)

### Community 36 - "math"
Cohesion: 0.17
Nodes (13): _apply(), build_catalogue(), cluster_value(), _frac_to_cart(), _ikey(), names_for_token(), _norm(), pair_key() (+5 more)

### Community 37 - "PySCF Backend Tests"
Cohesion: 0.15
Nodes (18): write_pyscf_toy_project(), evaluate(), run(), settings(), test_engine_identity_is_part_of_the_fidelity(), test_forces_and_stress_match_finite_differences(), energy_eV(), test_kpoint_mesh_equals_replicated_cell_at_folded_mesh() (+10 more)

### Community 38 - "report.py"
Cohesion: 0.19
Nodes (9): _agent_section(), build_report(), _embedding_section(), _md_table(), not_executed(), _physical_section(), _screening_section(), _topology_section() (+1 more)

### Community 39 - "Ground State Evaluation Stage"
Cohesion: 0.18
Nodes (16): New QuMOF Pipeline Diagram, Agent A1: MOF Topology Selector, Agent A2: QUBO Hamiltonian Constructor, Agent A3: Physical Correctness Checker, Agent A4: QUBO Hamiltonian Adjuster, Classical DFT, Confirmation Stage, Ground State Evaluation Stage (+8 more)

### Community 40 - "cif.py"
Cohesion: 0.13
Nodes (15): apply_symop(), cell_matrix(), cif_number(), _frac_distance(), _leading(), Loop, _loop_with(), parse_cif() (+7 more)

### Community 41 - "Controls: Datasets Config"
Cohesion: 0.13
Nodes (15): datasets, enabled, format, hdf5, id, index, kind, license (+7 more)

### Community 42 - "MUF-7 LLM Benchmark Figure"
Cohesion: 0.20
Nodes (15): MUF-7 LLM Benchmark Figure, A1: QUBO Hamiltonian Construction (NMAE), A2: QAOA QUBO Solution (correct output probability), A2: QAOA Raw Energy Prediction (MAE), A3: VQE Final Structure Prediction, DeepSeek V4 Flash, DeepSeek V4 Pro, Kang's [1] MUF-7 QUBO (+7 more)

### Community 43 - "test_agents.py"
Cohesion: 0.06
Nodes (34): candidate_descriptors(), _elements_from_formula(), gather_datasets(), _h5_array(), match_score(), project_descriptors(), ReferenceDataset, _sha256() (+26 more)

### Community 45 - "test_model_and_symmetry.py"
Cohesion: 0.22
Nodes (8): harness_json(), read_jsonl(), test_decoration_space_and_orbit_quotient(), test_feature_polynomials_match_counts(), test_feature_symmetry_and_swap_reachability(), test_model_selection_and_untouched_holdout(), test_split_partitions_orbits_without_leakage(), test_split_with_leak_rejected()

### Community 46 - "make_record"
Cohesion: 0.09
Nodes (16): exact(), make_record(), StopReason, check_energy_compatibility(), check_snapshot_against_split(), freeze_physical_split(), freeze_split(), ingest_labels() (+8 more)

### Community 47 - "Controls: Literature Config"
Cohesion: 0.15
Nodes (13): literature, enabled, extra_queries, local_papers_dir, max_passage_chars, max_passages, max_sources, references (+5 more)

### Community 48 - "os"
Cohesion: 0.29
Nodes (5): _candidate_nets(), main(), _quiet(), run(), _substituent_rule()

### Community 49 - "content_hash"
Cohesion: 0.10
Nodes (11): integral_hash(), prepare_active_space(), _require(), content_hash(), _resolve(), _python(), choose_supercell(), _decoration_check() (+3 more)

### Community 50 - "Controls: OpenRouter Config"
Cohesion: 0.13
Nodes (15): A1, A2, A67, openrouter, api_key, app_title, app_url, base_url (+7 more)

### Community 51 - "repos"
Cohesion: 0.29
Nodes (6): args, id, repos, hooks, repo, rev

### Community 52 - "hashlib"
Cohesion: 0.53
Nodes (3): sha(), spec_dict(), write_mof5_scheme_project()

### Community 53 - "run_muf7_full.py"
Cohesion: 0.10
Nodes (15): load_materials(), main(), controls_for(), Builder, cluster_vqe_sqd(), log(), main(), score() (+7 more)

### Community 54 - "Controls: Assessment & Cache"
Cohesion: 0.18
Nodes (10): assessment, required_checks, top_k_candidates, cache, dir, enabled, orchestration, engine (+2 more)

### Community 55 - "validation.py"
Cohesion: 0.16
Nodes (10): map_to_parent_slots(), _match(), min_interatomic_distance(), _relaxation_record(), _lengths_angles(), metal_coordination(), mofchecker_check(), _structure() (+2 more)

### Community 56 - "test_milestone_f.py"
Cohesion: 0.32
Nodes (5): test_ml_screening_deprioritises_only_calibrated_gaps_and_narrows_the_run(), test_store_rejects_a_concurrent_writer(), test_uncalibrated_or_failed_screening_keeps_every_topology(), _toy(), _venv_has()

### Community 57 - "optimization.py"
Cohesion: 0.12
Nodes (11): Composition-preserving QAOA, Exact enumeration (certified minima), predict(), bit_string(), branch_and_bound(), exact_enumeration(), quantum_solver_status(), simulated_annealing() (+3 more)

### Community 58 - "geometry_match.py"
Cohesion: 0.19
Nodes (5): _close_pairs(), equivalence_classes(), equivalent(), fingerprint(), _lattice_params()

### Community 59 - "load_controls"
Cohesion: 0.17
Nodes (3): Controls, normal_requests(), _redact()

### Community 61 - "acquisition.py"
Cohesion: 0.18
Nodes (11): acquisition_model(), _allocate(), bits_of(), _distance(), _normalise(), policy_errors(), _scores(), select_evaluation_batch() (+3 more)

### Community 62 - "CLAUDE.md"
Cohesion: 0.20
Nodes (8): 1. Think Before Coding, 2. Simplicity First, 3. Surgical Changes, 4. Goal-Driven Execution, Base rules, graphify, Linting & formatting (ruff), Type checking (pyright)

### Community 63 - "test_milestone_d.py"
Cohesion: 0.24
Nodes (7): _hamiltonians(), test_branch_and_bound_agrees_and_reports_honest_gaps(), test_penalty_bound_sublattice_counts_and_one_hot(), test_qaoa_benchmark_agrees_with_exact_and_records_provenance(), test_qaoa_mixers_preserve_constraints_and_bit_order_errors_are_caught(), test_quadratized_cubic_model_reproduces_feasible_cost(), test_vqe_refuses_generators_outside_the_closed_form()

### Community 66 - "cut_region"
Cohesion: 0.12
Nodes (10): cut_region(), add(), position(), BuildFailure, _cart_to_frac(), frac_to_cart(), _norm(), ParentSubstitutionBuilder (+2 more)

### Community 67 - "Controls: Material Fields"
Cohesion: 0.25
Nodes (8): doi, formula, metals, mofid, name, record_id, topology, columns

### Community 72 - "validate.py"
Cohesion: 0.18
Nodes (14): _allowed_verdicts(), _check_model_rows(), _coverage(), _error_state(), _ok_without_errors(), _result(), validate_assessment(), validate_hamiltonian_proposal() (+6 more)

### Community 73 - "Model M1 (M0 + distance-two pairs)"
Cohesion: 0.28
Nodes (7): Classical exact fixed-composition baseline (924 states), UNSUPPORTED_HIGHER_ORDER_WITHOUT_QUADRATIZATION, core_pairwise case, higher_order case, Model M0 (constant + unlike NN pairs), Model M1 (M0 + distance-two pairs), Model M2 (M1 + all-B path triples, cubic)

### Community 74 - "configuration_model.py"
Cohesion: 0.10
Nodes (13): assign_folds(), candidate_models(), evaluate_holdout(), fit_and_select(), fit_and_select_grouped(), hamiltonian_from_selection(), independent_columns(), least_squares_exact() (+5 more)

### Community 75 - "Controls: MCP Valency"
Cohesion: 0.33
Nodes (6): mcp, valency, api_token, enabled, timeout_s, url

### Community 77 - "qpu_worker.py"
Cohesion: 0.43
Nodes (5): _device(), dicke(), main(), qaoa_circuit(), _scs()

### Community 78 - "Kang et al. design benchmark (agents-design-bench)"
Cohesion: 0.36
Nodes (6): kang_control (paper weighting in term catalogue), Kang, Kim & Kim 2025: Quantum Computing Based Design of Multivariate Porous Materials, Agent A2 (Hamiltonian model design), Cu-THQ-HHTP, Kang et al. design benchmark (agents-design-bench), Py-MV-DBA-COF

### Community 79 - "json"
Cohesion: 0.10
Nodes (22): _merge(), _deep_merge(), base_spec(), formate_cif(), pyscf_dft_protocol(), test_round_cap_before_stability_is_budget_exhausted_not_converged(), test_validated_correction_feeds_the_ranking_and_a_constant_correction_changes_nothing(), scheme_project() (+14 more)

### Community 80 - "sys"
Cohesion: 0.23
Nodes (6): main(), _orb(), _relax(), _sha256(), main(), namelist_value()

### Community 82 - "run_benchmark"
Cohesion: 0.33
Nodes (3): run_benchmark(), work(), OpenRouterClient

### Community 83 - "runner.py"
Cohesion: 0.14
Nodes (6): _parse_tool_result(), ValencyMCP, build_graph(), check_connections(), _local_check(), SequentialGraph

### Community 84 - "design_bench.py"
Cohesion: 0.16
Nodes (16): assess(), _fmt(), kang_packet(), kang_spectrum(), _mean(), random_baseline(), _ranks(), render() (+8 more)

### Community 85 - "Controls: Budget"
Cohesion: 0.40
Nodes (5): budget, allow_extra_request, allow_model_expansion, max_llm_requests, max_optimisation_rounds

### Community 86 - "Controls: HF Source"
Cohesion: 0.50
Nodes (4): hf, files, repo, revision

### Community 87 - "._physical_structures"
Cohesion: 0.27
Nodes (6): all_model_features(), check_feature_symmetry(), define_decoration_space(), feasible_states(), states_of(), swap_graph_connected()

### Community 89 - "A3/A67 & MOF Databases"
Cohesion: 0.67
Nodes (3): Agent A3 / A67 (candidate assessment), CoRE MOF 2024 database, QMOF database

### Community 90 - "test_design_bench.py"
Cohesion: 0.15
Nodes (9): compile_design(), fake_device(), feasible_states(), _feasible_states(), validate_design(), _weight(), design(), test_design_contract_rejects_invalid_or_constant_hamiltonians() (+1 more)

### Community 95 - "store.py"
Cohesion: 0.20
Nodes (7): check_run(), _close(), _acceptance(), _agent_metrics(), evaluate(), render(), main()

### Community 96 - "feature_vector"
Cohesion: 0.24
Nodes (7): _cluster_prefix(), feature_polynomial(), feature_value(), feature_vector(), _orbit_sites(), plan_next_batch(), novelty()

### Community 97 - "Subtractive embedding at metal nodes"
Cohesion: 0.39
Nodes (6): CASCI, CCSD, H2 STO-3G electronic benchmark (Szabo & Ostlund), Keto/enol HF-to-CCSD embedding benchmark, SQD (sample-based quantum diagonalization), VQE

### Community 98 - "candidates.py"
Cohesion: 0.25
Nodes (3): deduplicate_candidates(), select_pool(), table_from_result()

### Community 99 - "DFT-fitted QUBO Hamiltonian (step 3)"
Cohesion: 0.29
Nodes (6): Multivariate MOFs (MTV-MOFs), Periodic DFT ranking (step 5), PySCF, QuMOF pipeline, Simulated annealing, Toy frameworks with mock DFT

### Community 100 - "build_framework"
Cohesion: 0.25
Nodes (4): write_cif(), build_framework(), formula_counts(), geometry_hashes()

### Community 101 - "_IntPoly"
Cohesion: 0.29
Nodes (3): _ancilla_coefficients(), _IntPoly, verify_encoding()

### Community 103 - "test_pipeline_end_to_end.py"
Cohesion: 0.36
Nodes (4): test_acceptance_against_harness_and_reference(), test_bookkeeping_and_provenance(), test_constant_correction_preserves_full_order(), test_topology_dependent_correction_flips_winner()

### Community 104 - "fit_diagnostics"
Cohesion: 0.29
Nodes (4): candidate_quality(), fit_diagnostics(), _spearman(), spearman()

### Community 105 - "deconstruct"
Cohesion: 0.29
Nodes (4): bond_graph(), _components(), deconstruct(), lattice_info_for_builder()

### Community 107 - "render_assessment"
Cohesion: 0.40
Nodes (5): _record_line(), render_assessment(), number(), ref(), _source_line()

### Community 108 - "model_features"
Cohesion: 0.33
Nodes (3): expand_tokens(), model_features(), site_orbits()

### Community 110 - "reasoning"
Cohesion: 0.40
Nodes (5): max_tokens, max_tokens, reasoning, A1, A2

## Ambiguous Edges - Review These
- `refinement.py` → `Optimisation Feedback Loop`  [AMBIGUOUS]
  docs/new_pipeline.png · relation: references

## Knowledge Gaps
- **22 isolated node(s):** `qumof`, `BDC / 2-amino-BDC linkers (1:1)`, `PySCF`, `Toy frameworks with mock DFT`, `Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A)` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 655 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PipelineError` connect `PipelineError` to `Pipeline`, `structures.py`, `Milestone C/DFT Model Tests`, `dft.py`, `qaoa.py`, `orchestrator.py`, `PySCFAdapter`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `packets.py`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `make_record`, `conftest.py`, `pytest`, `__main__.py`, `aiida_engine.py`, `run_pipeline`, `content_hash`, `math`, `cif.py`, `RunStore`, `make_record`, `content_hash`, `run_muf7_full.py`, `test_milestone_f.py`, `optimization.py`, `acquisition.py`, `TopologySpec`, `._physical_refinement`, `cut_region`, `configuration_model.py`, `select_topologies`, `json`, `runner.py`, `._physical_structures`, `feature_vector`, `candidates.py`, `deconstruct`, `store.py`?**
  _High betweenness centrality (0.176) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `PipelineError` (e.g. with `compute()` and `fit_and_select()`) actually correct?**
  _`PipelineError` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `qumof`, `BDC / 2-amino-BDC linkers (1:1)`, `PySCF` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `structures.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10591133004926108 - nodes in this community are weakly interconnected._
- **Why does `make_record()` connect `make_record` to `structures.py`, `dft.py`, `qaoa.py`, `orchestrator.py`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `Physical Intake Validation Tests`, `project_spec.py`, `intake.py`, `Framework Slot Lattice`, `test_refinement_and_gateway.py`, `PipelineError`, `make_record`, `__main__.py`, `run_pipeline`, `content_hash`, `report.py`, `RunStore`, `content_hash`, `validation.py`, `optimization.py`, `acquisition.py`, `._physical_refinement`, `.physical_spec`, `configuration_model.py`, `runner.py`, `._physical_structures`, `store.py`, `candidates.py`, `build_framework`, `_IntPoly`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `load_project()` (e.g. with `runs()` and `toy_run()`) actually correct?**
  _`load_project()` has 7 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `refinement.py` and `Optimisation Feedback Loop`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._