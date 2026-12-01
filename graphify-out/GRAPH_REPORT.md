# Graph Report - qumof  (2026-12-02)

## Corpus Check
- 120 files · ~122,367 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: .jsonl 10, (none) 6, .xyz 1)

## Summary
- 1829 nodes · 4724 edges · 117 communities (91 shown, 26 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 274 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0bed445b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Pipeline
- structures.py
- scheme.py
- Milestone C/DFT Model Tests
- test_agents.py
- aiida_engine.py
- contract.py
- PySCFAdapter
- screening.py
- encoding.py
- pyscf_worker.py
- json
- Subtractive embedding at metal nodes
- electronic_solvers.py
- AgentRun
- packets.py
- Physical Intake Validation Tests
- cluster_polynomial
- project_spec.py
- TopologySpec
- Framework Slot Lattice
- candidates.py
- optimization.py
- make_record
- literature.py
- pytest
- test_milestone_e.py
- review_proposal
- Kang et al. design benchmark (agents-design-bench)
- load_project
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
- agents/datasets.py
- RunStore
- json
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
- active_space.py
- acquisition.py
- CLAUDE.md
- parse_formula
- controls
- cut_region
- Controls: Material Fields
- intake.py
- validate.py
- Model M1 (M0 + distance-two pairs)
- configuration_model.py
- Controls: MCP Valency
- select_topologies
- math
- DFT-fitted QUBO Hamiltonian (step 3)
- toy_framework.py
- math
- test_milestone_d.py
- test_encoding_and_solvers.py
- runner.py
- design_bench.py
- PeriodicDFTBackend
- Controls: HF Source
- transfer.py
- A3/A67 & MOF Databases
- random_baseline
- LocalPapers
- Package Metadata
- Next Steps
- __main__.py
- _IntPoly
- QuantumEspressoAdapter
- BuildFailure
- hashlib
- Fixture adapter into existing interfaces
- vqe_simulation
- dft_protocol_errors
- aiida_engine.py
- protocol_errors
- dft.py
- test_refinement_and_gateway.py
- run_embedding_benchmark
- ReplayClient
- Deterministic Hamiltonian selection
- validate_assessment
- ProjectSpec
- validate_physical_project
- test_scheme_pipeline.py
- max_tokens
- protocol_fingerprint

## God Nodes (most connected - your core abstractions)
1. `PipelineError` - 161 edges
2. `make_record()` - 85 edges
3. `load_project()` - 82 edges
4. `Pipeline` - 51 edges
5. `content_hash()` - 50 edges
6. `StageStatus` - 48 edges
7. `run_pipeline()` - 48 edges
8. `RunStore` - 42 edges
9. `validate_project()` - 32 edges
10. `AgentRun` - 30 edges

## Surprising Connections (you probably didn't know these)
- `test_job_restart_reuses_successful_work()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `test_physical_pipeline_completes_with_dft_ranking()` --uses--> `RunStore`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/store.py
- `failing()` --calls--> `make_record()`  [INFERRED]
  tests/test_physical_dft_and_model.py → src/qumof/contract.py
- `Deterministic agent-free mode (qumof run)` --semantically_similar_to--> `Fixture adapter into existing interfaces`  [INFERRED] [semantically similar]
  README.md → mof_no_agent_fixture/AGENT_INSTRUCTIONS.md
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

## Communities (117 total, 26 thin omitted)

### Community 0 - "Pipeline"
Cohesion: 0.09
Nodes (7): hamiltonian_from_grouped_selection(), electronic_stage_status(), Pipeline, StageOutcome, rank_candidates(), ranking_order_changed(), validate_structures()

### Community 2 - "structures.py"
Cohesion: 0.13
Nodes (14): _endpoint(), generate_seed_decorations(), take(), build_framework(), check_candidate_file(), configuration_id(), decode_species(), define_decoration_space() (+6 more)

### Community 3 - "scheme.py"
Cohesion: 0.18
Nodes (7): _models_for(), scripted_a1(), scripted_a2(), scripted_a4(), scripted_a67(), scripted_policies(), test_a4_revises_an_inadequate_hamiltonian_and_the_second_pass_succeeds()

### Community 4 - "Milestone C/DFT Model Tests"
Cohesion: 0.07
Nodes (19): load_artifacts(), _state(), test_acquisition_is_seeded_and_favours_the_undersampled_uncertain_topology(), test_reference_competition_never_certifies_with_missing_references(), test_refinement_acquires_only_unlabelled_orbits_with_reasons(), test_relaxed_geometry_equivalence_uses_structure_not_energy(), test_rerun_and_interrupted_refinement_reuse_every_dft_job(), test_structure_validation_reports_tools_and_catches_overlaps() (+11 more)

### Community 5 - "test_agents.py"
Cohesion: 0.24
Nodes (12): a1(), a2(), a67(), run_agents(), test_a1_selects_topologies_from_the_brief_and_the_pipeline_analyses_only_those(), test_by_default_an_inadequate_family_is_not_re_proposed(), test_cached_rerun_makes_no_requests_and_reuses_the_pipeline(), test_inadequate_family_uses_the_single_expansion_request() (+4 more)

### Community 7 - "contract.py"
Cohesion: 0.08
Nodes (7): energy_fields(), JobState, StopReason, Backend, evaluate_reference_mixtures(), evaluate_reference_mixtures(), mixture_balance()

### Community 9 - "screening.py"
Cohesion: 0.23
Nodes (4): MLPotentialBackend, calibrate(), _mixing(), screen()

### Community 10 - "encoding.py"
Cohesion: 0.14
Nodes (15): compile_encoding(), compile_one_hot(), count_constraints(), count_penalty(), decode_one_hot(), degree(), one_hot_energy(), penalty_polynomial() (+7 more)

### Community 11 - "pyscf_worker.py"
Cohesion: 0.11
Nodes (21): basis_and_pseudo_hashes(), build_cell(), _dispersion_model(), Evaluator, _host(), _initial_guess(), main(), parse_dispersion() (+13 more)

### Community 12 - "json"
Cohesion: 0.09
Nodes (42): Fixture acceptance criteria, Fixture integration instructions for coding agent, Orbit canonicalization, dedup and cross-graph pooling, Correction modes (none, constant, topology_dependent), Synthetic no-agent MOF fixture, Synthetic ground-truth energy formula, prism6 (hexagonal prism graph), ring12 (12-site cycle graph) (+34 more)

### Community 13 - "Subtractive embedding at metal nodes"
Cohesion: 0.25
Nodes (9): CASCI, CCSD, H2 STO-3G electronic benchmark (Szabo & Ostlund), Keto/enol HF-to-CCSD embedding benchmark, Periodic DFT ranking (step 5), PySCF, SQD (sample-based quantum diagonalization), Toy frameworks with mock DFT (+1 more)

### Community 14 - "electronic_solvers.py"
Cohesion: 0.17
Nodes (9): problem_from_artifact(), exact_diagonalization(), _problem(), pyscf_casci(), _recover(), _result(), sector_determinants(), sqd_hardware() (+1 more)

### Community 16 - "packets.py"
Cohesion: 0.09
Nodes (27): build_a1_packet(), build_a2_packet(), build_a4_packet(), build_a67_packet(), candidate_quality(), candidate_rows(), compilation_options(), _composition_feasible() (+19 more)

### Community 17 - "Physical Intake Validation Tests"
Cohesion: 0.15
Nodes (21): validate_project(), codes(), test_cif_parse_expands_symmetry_and_keeps_provenance(), test_construction_failure_is_reported_never_an_energy(), test_invalid_connector_declaration_caught(), test_invalid_structural_inputs_caught_before_any_calculation(), test_known_parent_gives_checked_slot_lattice(), test_physical_policy_fields_block_with_field_path() (+13 more)

### Community 19 - "project_spec.py"
Cohesion: 0.17
Nodes (15): requested_cutoff(), tolerance_errors(), lattice_info_for_builder(), protocol_errors(), _block_errors(), _cell_label(), _err(), _get() (+7 more)

### Community 21 - "Framework Slot Lattice"
Cohesion: 0.09
Nodes (18): build_framework(), build_slot_lattice(), _centroid(), _components(), deconstruct(), expand_supercell(), formula_counts(), _frac_close() (+10 more)

### Community 22 - "candidates.py"
Cohesion: 0.25
Nodes (3): deduplicate_candidates(), select_pool(), table_from_result()

### Community 23 - "optimization.py"
Cohesion: 0.09
Nodes (10): Composition-preserving QAOA, Exact enumeration (certified minima), complete_assignment(), branch_and_bound(), exact_enumeration(), quantum_solver_status(), simulated_annealing(), qaoa_benchmark() (+2 more)

### Community 24 - "make_record"
Cohesion: 0.11
Nodes (12): hamiltonian_from_selection(), make_record(), difference_convergence_study(), assemble_corrected_energy(), _blocked(), ClusterBackend, correct_pool(), _molecule_structure() (+4 more)

### Community 25 - "literature.py"
Cohesion: 0.15
Nodes (11): _accept(), _clean(), gather_evidence(), _paper_source(), _parse_tool_result(), query_templates(), references_from(), _resolve_calls() (+3 more)

### Community 26 - "pytest"
Cohesion: 0.20
Nodes (16): codes(), _edit_topologies(), test_cif_input_mode_unsupported(), test_duplicate_label_rejected(), test_empty_energy_set_rejected(), test_graph_relabelled_as_physical_net_rejected(), test_incompatible_energy_records_rejected(), test_ingest_rejects_corrupted_labels() (+8 more)

### Community 27 - "test_milestone_e.py"
Cohesion: 0.12
Nodes (10): answer(), status(), test_assembly_blocks_missing_terms_incomplete_coverage_foreign_geometry_and_overlap(), code(), test_embedding_benchmark_reproduces_the_independent_full_ccsd(), test_unvalidated_corrections_stay_benchmark_artifacts_and_ranking_stays_dft_only(), test_validated_correction_feeds_the_ranking_and_a_constant_correction_changes_nothing(), unvalidated() (+2 more)

### Community 28 - "review_proposal"
Cohesion: 0.28
Nodes (7): review_proposal(), decide(), reject(), _proposal(), test_malformed_proposal(), test_replayed_proposals_are_validated_and_never_executed(), test_valid_proposal_is_accepted_but_not_executed_when_agents_enabled()

### Community 29 - "Kang et al. design benchmark (agents-design-bench)"
Cohesion: 0.27
Nodes (8): kang_control (paper weighting in term catalogue), Kang, Kim & Kim 2025: Quantum Computing Based Design of Multivariate Porous Materials, Static provenance report (live literature NOT_RUN), Fixture data files (topologies, candidates, model_candidates, splits, literature_catalog), Agent A2 (Hamiltonian model design), Cu-THQ-HHTP, Kang et al. design benchmark (agents-design-bench), Py-MV-DBA-COF

### Community 30 - "load_project"
Cohesion: 0.12
Nodes (26): load_project(), run_pipeline(), runs(), toy_run(), test_agent_plan_requires_the_agent_policy(), test_normal_run_makes_three_requests_and_reproduces_the_deterministic_result(), test_fixture_project_validates(), _state() (+18 more)

### Community 31 - "lint.yml"
Cohesion: 0.18
Nodes (10): jobs, lint, runs-on, steps, name, on, run, uses (+2 more)

### Community 32 - "Fixture integration instructions for coding agent"
Cohesion: 0.33
Nodes (4): MUF-7, OpenRouter, Qwen 3.8 models (flash, max), Results on MUF-7

### Community 33 - "contracts.py"
Cohesion: 0.14
Nodes (5): OpenRouterClient, _bound(), limits(), transport_schema(), test_every_prompt_states_the_bounds_the_response_format_drops()

### Community 34 - "content_hash"
Cohesion: 0.10
Nodes (13): AgentCallError, Cache, cache_key(), call_role(), check_schema(), Ledger, retry_delay(), role_reasoning() (+5 more)

### Community 35 - "test_design_bench.py"
Cohesion: 0.31
Nodes (6): kang_packet(), design(), test_a_rejected_design_is_repaired_and_the_ledger_says_why(), test_design_contract_rejects_invalid_or_constant_hamiltonians(), codes(), test_model_designs_are_compiled_solved_and_scored_against_the_experimental_arrangement()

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

### Community 45 - "json"
Cohesion: 0.14
Nodes (14): copy_fixture(), harness_json(), read_jsonl(), test_holdout_label_smuggled_into_training_halts_run(), test_acceptance_reports_failure_instead_of_crashing(), test_failed_evaluator_job_never_becomes_energy(), test_decoration_space_and_orbit_quotient(), test_feature_polynomials_match_counts() (+6 more)

### Community 46 - "refinement.py"
Cohesion: 0.08
Nodes (17): names_for_token(), exact(), PipelineError, check_energy_compatibility(), check_no_holdout(), check_snapshot_against_split(), freeze_physical_split(), freeze_split() (+9 more)

### Community 47 - "Controls: Literature Config"
Cohesion: 0.15
Nodes (13): literature, enabled, extra_queries, local_papers_dir, max_passage_chars, max_passages, max_sources, references (+5 more)

### Community 48 - "os"
Cohesion: 0.19
Nodes (9): main(), _orb(), _relax(), _sha256(), _candidate_nets(), main(), _quiet(), run() (+1 more)

### Community 49 - "topology_builders.py"
Cohesion: 0.20
Nodes (5): choose_supercell(), _decoration_check(), generate_topologies(), protocol_errors(), _resolve_python()

### Community 50 - "Controls: OpenRouter Config"
Cohesion: 0.14
Nodes (14): max_tokens, openrouter, api_key, app_title, app_url, base_url, deadline_s, model (+6 more)

### Community 51 - "repos"
Cohesion: 0.29
Nodes (6): args, id, repos, hooks, repo, rev

### Community 52 - "run_one"
Cohesion: 0.29
Nodes (4): assess(), _qaoa(), run_one(), fake_device()

### Community 53 - "run_muf7_full.py"
Cohesion: 0.13
Nodes (8): Builder, cluster_vqe_sqd(), log(), main(), score(), Relaxer, spearman(), zn4o_cluster()

### Community 54 - "Controls: Assessment & Cache"
Cohesion: 0.12
Nodes (15): assessment, required_checks, top_k_candidates, budget, allow_extra_request, allow_model_expansion, max_llm_requests, max_optimisation_rounds (+7 more)

### Community 55 - "validation.py"
Cohesion: 0.14
Nodes (11): StageStatus, bond_graph(), map_to_parent_slots(), min_interatomic_distance(), _relaxation_record(), _lengths_angles(), metal_coordination(), mofchecker_check() (+3 more)

### Community 56 - "test_milestone_f.py"
Cohesion: 0.24
Nodes (7): test_aiida_engine_reproduces_the_local_engine(), test_ml_screening_deprioritises_only_calibrated_gaps_and_narrows_the_run(), test_qaoa_on_fake_brisbane_matches_the_simulator_and_reports_noise(), test_store_rejects_a_concurrent_writer(), test_uncalibrated_or_failed_screening_keeps_every_topology(), _toy(), _venv_has()

### Community 57 - "qaoa.py"
Cohesion: 0.16
Nodes (14): qaoa_probabilities(), expectation(), predict(), one_hot_states(), rec(), apply_mixer(), evolve(), exchange_pairs() (+6 more)

### Community 58 - "geometry_match.py"
Cohesion: 0.16
Nodes (7): _close_pairs(), equivalence_classes(), equivalent(), fingerprint(), _lattice_params(), supercell_operations(), test_close_pairs_finds_every_image_in_cells_narrower_than_the_cutoff()

### Community 59 - "load_controls"
Cohesion: 0.11
Nodes (11): controls_for(), Controls, load_controls(), _merge(), normal_requests(), _redact(), _deep_merge(), test_a_reasoning_override_replaces_the_setting() (+3 more)

### Community 60 - "active_space.py"
Cohesion: 0.19
Nodes (6): integral_hash(), prepare_active_space(), read_fcidump(), _require(), test_electronic_solvers_agree_on_identical_tiny_hamiltonian(), test_vqe_refuses_generators_outside_the_closed_form()

### Community 61 - "acquisition.py"
Cohesion: 0.18
Nodes (9): acquisition_model(), _allocate(), bits_of(), _distance(), _normalise(), policy_errors(), _scores(), select_evaluation_batch() (+1 more)

### Community 62 - "CLAUDE.md"
Cohesion: 0.20
Nodes (8): 1. Think Before Coding, 2. Simplicity First, 3. Surgical Changes, 4. Goal-Driven Execution, Base rules, graphify, Linting & formatting (ruff), Type checking (pyright)

### Community 63 - "parse_formula"
Cohesion: 0.40
Nodes (3): parse_formula(), spec_from_recipe(), test_recipe_inventory_is_parsed_from_blocks()

### Community 64 - "controls"
Cohesion: 0.12
Nodes (6): controls(), FakeValency, test_literature_resolves_aliases_strictly_and_ranks_local_full_text(), test_openrouter_request_follows_the_guide(), post(), test_reasoning_can_be_set_per_role()

### Community 66 - "cut_region"
Cohesion: 0.15
Nodes (8): cut_region(), add(), position(), frac_to_cart(), _norm(), ParentSubstitutionBuilder, species_delta(), _sub()

### Community 67 - "Controls: Material Fields"
Cohesion: 0.25
Nodes (8): doi, formula, metals, mofid, name, record_id, topology, columns

### Community 71 - "intake.py"
Cohesion: 0.13
Nodes (7): agent_request_ceilings(), _case_from_fidelity(), learner_path(), _read_json(), _read_jsonl(), runtime_agent_errors(), protocol_errors()

### Community 72 - "validate.py"
Cohesion: 0.12
Nodes (18): candidate_labels(), _check_model_rows(), _coverage(), _error_state(), filled_rows(), _ok_without_errors(), _record_line(), render_assessment() (+10 more)

### Community 73 - "Model M1 (M0 + distance-two pairs)"
Cohesion: 0.28
Nodes (7): Classical exact fixed-composition baseline (924 states), UNSUPPORTED_HIGHER_ORDER_WITHOUT_QUADRATIZATION, core_pairwise case, higher_order case, Model M0 (constant + unlike NN pairs), Model M1 (M0 + distance-two pairs), Model M2 (M1 + all-B path triples, cubic)

### Community 74 - "configuration_model.py"
Cohesion: 0.08
Nodes (23): assign_folds(), candidate_models(), check_feature_symmetry(), _cluster_prefix(), evaluate_holdout(), expand_tokens(), feature_degree(), feature_polynomial() (+15 more)

### Community 75 - "Controls: MCP Valency"
Cohesion: 0.33
Nodes (6): mcp, valency, api_token, enabled, timeout_s, url

### Community 77 - "math"
Cohesion: 0.18
Nodes (9): write_cif(), _device(), dicke(), main(), qaoa_circuit(), _scs(), energy(), main() (+1 more)

### Community 78 - "DFT-fitted QUBO Hamiltonian (step 3)"
Cohesion: 0.20
Nodes (9): BDC / 2-amino-BDC linkers (1:1), Postsynthetic modification of mixed-linker MOFs for ethylene oligomerization (doi:10.1039/C4RA10605A), MOF-5 / IRMOF-1 (Zn4O nodes), Physical case recipe: MOF-5 BDC/amino-BDC, Agent A1 (topology selection), ML-potential screening (orb-v3 + D3BJ), Multivariate MOFs (MTV-MOFs), QuMOF pipeline (+1 more)

### Community 79 - "toy_framework.py"
Cohesion: 0.11
Nodes (18): base_spec(), formate_cif(), pyscf_dft_protocol(), write_pyscf_toy_project(), test_milestone_c_spec_errors_block_at_intake(), test_round_cap_before_stability_is_budget_exhausted_not_converged(), test_topologies_keep_their_own_cell_counts(), test_engine_identity_is_part_of_the_fidelity() (+10 more)

### Community 80 - "math"
Cohesion: 0.27
Nodes (3): main(), main(), namelist_value()

### Community 81 - "test_milestone_d.py"
Cohesion: 0.27
Nodes (6): _hamiltonians(), test_branch_and_bound_agrees_and_reports_honest_gaps(), test_penalty_bound_sublattice_counts_and_one_hot(), test_qaoa_benchmark_agrees_with_exact_and_records_provenance(), test_qaoa_mixers_preserve_constraints_and_bit_order_errors_are_caught(), test_quadratized_cubic_model_reproduces_feasible_cost()

### Community 82 - "test_encoding_and_solvers.py"
Cohesion: 0.23
Nodes (9): fixture_core(), cubic(), _hamiltonians(), pairwise(), test_cubic_model_rejected_by_qubo_only_target_but_retained_as_hubo(), test_exact_enumeration_matches_known_minima(), test_qubo_matches_fixture_reference_and_identity(), test_simulated_annealing_agrees_with_exact() (+1 more)

### Community 83 - "runner.py"
Cohesion: 0.10
Nodes (7): _acceptance(), _agent_metrics(), evaluate(), render(), AgentInput, build_graph(), SequentialGraph

### Community 84 - "design_bench.py"
Cohesion: 0.21
Nodes (10): _fmt(), load_materials(), main(), controls_for(), _mean(), render(), rescore(), run_benchmark() (+2 more)

### Community 85 - "PeriodicDFTBackend"
Cohesion: 0.26
Nodes (4): evaluate_geometry(), formula_units(), PeriodicDFTBackend, failed()

### Community 86 - "Controls: HF Source"
Cohesion: 0.50
Nodes (4): hf, files, repo, revision

### Community 87 - "transfer.py"
Cohesion: 0.18
Nodes (10): bit_string(), canonical_bits(), orbit_id(), is_replica(), _key(), native_states(), replicate(), replication_report() (+2 more)

### Community 89 - "A3/A67 & MOF Databases"
Cohesion: 0.67
Nodes (3): Agent A3 / A67 (candidate assessment), CoRE MOF 2024 database, QMOF database

### Community 90 - "random_baseline"
Cohesion: 0.18
Nodes (12): kang_spectrum(), random_baseline(), _ranks(), spectrum_agreement(), bitstring(), compile_design(), evaluate_polynomial(), feasible_states() (+4 more)

### Community 95 - "__main__.py"
Cohesion: 0.17
Nodes (10): fetch(), check_connections(), _local_check(), run_pipeline_aiida(), run_electronic_benchmark(), solver_consistency(), _accept(), _agents() (+2 more)

### Community 96 - "_IntPoly"
Cohesion: 0.25
Nodes (3): _ancilla_coefficients(), _IntPoly, verify_encoding()

### Community 99 - "hashlib"
Cohesion: 0.24
Nodes (4): _resolve(), sha(), spec_dict(), write_mof5_scheme_project()

### Community 100 - "Fixture adapter into existing interfaces"
Cohesion: 0.33
Nodes (4): finite_substitution_interaction_graph input mode, Qiskit FakeBrisbane noisy device, Limitations, project.json / project_spec.template.json

### Community 101 - "vqe_simulation"
Cohesion: 0.27
Nodes (8): _apply(), hamiltonian_matrix(), _np(), _uccsd_generators(), vqe_simulation(), energy(), gradient(), states()

### Community 103 - "aiida_engine.py"
Cohesion: 0.20
Nodes (4): AiiDA workflow engine, Optional extras (agents, mlip, topology, qpu, aiida, gpu), PORMAKE, load_aiida()

### Community 106 - "test_refinement_and_gateway.py"
Cohesion: 0.40
Nodes (7): _al(), pipeline(), _refinement(), _small_training_fixture(), test_active_learning_recovers_cubic_model_from_sparse_start(), test_budget_exhaustion_is_not_convergence(), test_more_labels_cannot_fix_missing_interaction_term()

### Community 107 - "run_embedding_benchmark"
Cohesion: 0.31
Nodes (5): compute(), main(), _scf(), run_embedding_benchmark(), energy()

### Community 108 - "ReplayClient"
Cohesion: 0.25
Nodes (4): ReplayClient, test_langgraph_and_sequential_engines_take_the_same_route(), test_transient_failures_wait_before_the_retry(), ask()

### Community 110 - "validate_assessment"
Cohesion: 0.47
Nodes (6): _allowed_verdicts(), validate_assessment(), _a67_packet(), test_a67_cannot_upgrade_checks_or_cite_unsupplied_evidence(), codes(), physical()

### Community 112 - "validate_physical_project"
Cohesion: 0.40
Nodes (3): is_known_feature(), is_transferable(), validate_physical_project()

### Community 113 - "test_scheme_pipeline.py"
Cohesion: 0.16
Nodes (7): scheme_trace(), write_scheme_trace(), scheme_project(), scheme_run(), test_every_scheme_box_runs_and_leaves_evidence(), test_scripted_run_uses_one_request_per_role_call_and_records_it(), embedding_protocol()

### Community 114 - "max_tokens"
Cohesion: 0.50
Nodes (4): A1, A2, A67, max_tokens

## Ambiguous Edges - Review These
- `refinement.py` → `Optimisation Feedback Loop`  [AMBIGUOUS]
  docs/new_pipeline.png · relation: references

## Knowledge Gaps
- **22 isolated node(s):** `qumof`, `PySCF`, `Toy frameworks with mock DFT`, `Agent A1: MOF Topology Selector`, `Agent A3: Physical Correctness Checker` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 658 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PipelineError` connect `refinement.py` to `Pipeline`, `structures.py`, `Milestone C/DFT Model Tests`, `contract.py`, `PySCFAdapter`, `screening.py`, `encoding.py`, `electronic_solvers.py`, `project_spec.py`, `TopologySpec`, `Framework Slot Lattice`, `candidates.py`, `optimization.py`, `make_record`, `pytest`, `test_milestone_e.py`, `load_project`, `content_hash`, `math`, `cif.py`, `RunStore`, `topology_builders.py`, `validation.py`, `test_milestone_f.py`, `qaoa.py`, `load_controls`, `active_space.py`, `acquisition.py`, `parse_formula`, `cut_region`, `intake.py`, `configuration_model.py`, `select_topologies`, `test_encoding_and_solvers.py`, `runner.py`, `PeriodicDFTBackend`, `transfer.py`, `__main__.py`, `QuantumEspressoAdapter`, `hashlib`, `vqe_simulation`, `aiida_engine.py`, `dft.py`, `run_embedding_benchmark`, `protocol_fingerprint`?**
  _High betweenness centrality (0.159) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `PipelineError` (e.g. with `compute()` and `fit_and_select()`) actually correct?**
  _`PipelineError` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `qumof`, `PySCF`, `Toy frameworks with mock DFT` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.08843537414965986 - nodes in this community are weakly interconnected._
- **Why does `make_record()` connect `make_record` to `Pipeline`, `structures.py`, `contract.py`, `screening.py`, `encoding.py`, `json`, `electronic_solvers.py`, `Physical Intake Validation Tests`, `project_spec.py`, `Framework Slot Lattice`, `candidates.py`, `optimization.py`, `review_proposal`, `load_project`, `content_hash`, `report.py`, `RunStore`, `refinement.py`, `validation.py`, `qaoa.py`, `active_space.py`, `acquisition.py`, `intake.py`, `configuration_model.py`, `runner.py`, `PeriodicDFTBackend`, `transfer.py`, `__main__.py`, `_IntPoly`, `dft.py`, `run_embedding_benchmark`, `validate_physical_project`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `load_project()` (e.g. with `runs()` and `toy_run()`) actually correct?**
  _`load_project()` has 7 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `refinement.py` and `Optimisation Feedback Loop`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._