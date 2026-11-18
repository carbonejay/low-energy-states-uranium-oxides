# Table schema

Column names and row counts are transcribed from the supplied CSVs. Exact reference states for relative-energy columns should be documented from the production analysis.

## UO2_diagonal_seeds_21.csv

21 data rows.

- seed_id
- seed_index
- seed_type
- occupied_basis_functions
- initial_diagonal_occupation
- f10
- f11
- f12
- f13
- f14
- f15
- f16

## UO2_frozen_basins_197.csv

197 data rows.

- magnetic_configuration
- basin_id
- basin_representative_seed
- basin_representative_seed_type
- released_energy_eV_cell
- delta_E_meV_fu
- delta_E_from_branch_min_meV_fu
- basin_hits
- basin_diag_hits
- basin_nd_hits
- basin_energy_span_meV_cell
- representative_spin_pattern
- basin_members

## UO2_high_accuracy_fixed_geometry.csv

5 data rows.

- state_id
- magnetic_configuration
- released_energy_eV_cell
- delta_E_from_high_accuracy_min_meV_cell
- delta_E_from_high_accuracy_min_meV_fu
- calculation_stage
- nupdown_constraint

## UO2_initial_search_213_states.csv

213 data rows.

- magnetic_configuration
- initial_spin_pattern
- seed_id
- seed_index
- seed_type
- occupied_basis_functions
- initial_diagonal_occupation
- released_energy_eV_cell
- delta_E_meV_fu
- basin_id
- basin_hits
- duplicate_basin
- basin_representative_seed
- m_U1_muB
- m_U2_muB
- m_U3_muB
- m_U4_muB
- mean_abs_U_moment_muB
- selected_high_accuracy

## UO2_ml_model_validation.csv

3 data rows.

- magnetic_configuration
- n_training_states
- n_symmetry_actions
- descriptor_dimension
- mean_auc
- auc_sd
- gate_auc
- average_precision
- prevalence
- brier_score
- constant_brier_score
- p_fwer
- regularization_C
- gate_status
- low_energy_threshold_eV_cell
- low_energy_threshold_meV_fu
- classifier

## UO2_ml_round4_pairs.csv

20 data rows.

- pair_id
- ml_state_id
- ml_internal_id
- control_state_id
- ml_candidate_index
- control_candidate_index
- ml_novelty_distance
- control_novelty_distance
- ml_released_energy_eV_cell
- control_released_energy_eV_cell
- delta_E_eV_cell
- delta_E_meV_cell
- delta_E_meV_fu
- ml_low_energy_hit
- control_low_energy_hit
- ml_normal_termination
- control_normal_termination
- ml_ediff_converged
- control_ediff_converged

## UO2_ml_rounds_R1_R3.csv

30 data rows.

- state_id
- internal_id
- round
- candidate_index
- selection_method
- magnetic_configuration
- pair_id
- predicted_probability
- novelty_distance
- released_energy_eV_cell
- delta_E_from_initial_AFM_min_meV_cell
- delta_E_from_initial_AFM_min_meV_fu
- low_energy_hit
- basin_id
- normal_termination
- ediff_converged

## UO2_nondiagonal_projectors_50.csv

50 data rows.

- seed_index
- seed_type
- afm_seed_id
- ferri_seed_id
- fm_seed_id
- basis_order
- P_f10_f10
- P_f10_f11
- P_f10_f12
- P_f10_f13
- P_f10_f14
- P_f10_f15
- P_f10_f16
- P_f11_f10
- P_f11_f11
- P_f11_f12
- P_f11_f13
- P_f11_f14
- P_f11_f15
- P_f11_f16
- P_f12_f10
- P_f12_f11
- P_f12_f12
- P_f12_f13
- P_f12_f14
- P_f12_f15
- P_f12_f16
- P_f13_f10
- P_f13_f11
- P_f13_f12
- P_f13_f13
- P_f13_f14
- P_f13_f15
- P_f13_f16
- P_f14_f10
- P_f14_f11
- P_f14_f12
- P_f14_f13
- P_f14_f14
- P_f14_f15
- P_f14_f16
- P_f15_f10
- P_f15_f11
- P_f15_f12
- P_f15_f13
- P_f15_f14
- P_f15_f15
- P_f15_f16
- P_f16_f10
- P_f16_f11
- P_f16_f12
- P_f16_f13
- P_f16_f14
- P_f16_f15
- P_f16_f16
