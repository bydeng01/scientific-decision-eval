# Non-biological cases E001–E010

These ten cases contain 18 Choices. Each passage adapts evidence from the cited sources.
The claims were written for the benchmark. The author reviewed all questions, reference
answers and interpretations within the stated scopes on 2026-09-21.

[Inputs](inputs.json) contain the evidence and candidate answers.
[References](evaluation.json) give the expected choices and scientific outputs.
[Source records](sources.json) identify the versions, locations and limitations.

| Case | Scientific decision |
| --- | --- |
| [E001](#e001) | Wafer regrouping across two processing stages |
| [E002](#e002) | Controller applications across hourly switches |
| [E003](#e003) | Catalyst recovery across reaction cycles |
| [E004](#e004) | Powder top-up and incomplete lineage coverage |
| [E005](#e005) | Outcome-dependent stress assignment in a staircase |
| [E006](#e006) | Two executions within one paired-fixed realization |
| [E007](#e007) | Ensemble membership after a forcing-protocol revision |
| [E008](#e008) | Exact treatment repetition within a foldover design |
| [E009](#e009) | Shared traceability across laboratory calibrations |
| [E010](#e010) | Complementary allocation to paired mountain ranges |

<a id="e001"></a>

## E001 — Wafer regrouping across two processing stages

**Treatment**

Joint implant-factor (A, B, C) and anneal-factor (D, E, F) settings in NIST Figure 5.16.

**Scope**

The single illustrated block: implant combinations 1-8 and anneal combinations 1-8. Each figure cell is one wafer. Combination numbers are treatment codes, not persistent wafer serial numbers.

**Claim**

Within the illustrated block, each complete implant-by-anneal setting combination has eight separately processed wafer replicates.

### Evidence

[NIST/SEMATECH e-Handbook: 5.5.5. How can I account for nested variation (restricted randomization)?](https://www.itl.nist.gov/div898/handbook/pri/section5/pri55.htm)

**N-STRIP, Strip-Plot Designs; Figure 5.16 and execution paragraphs**

Each implant setting processes eight wafers together. After all implant batches, every anneal batch receives one wafer from each implant batch and is annealed at its assigned D/E/F setting. Thus annealing regroups the wafers. The first implant setting executed is 3 and the first anneal setting executed is 5; treatment codes are not execution-order indices.

**N-STRIP, Three sizes of experimental units; Replication**

The handbook assigns implant effects to implant batches, anneal effects to anneal batches, and cross-stage interactions to individual wafers. The figure is one block or replicate. Without replicated blocks, it describes using A\*B\*C and D\*E\*F as error terms only under models excluding those three-factor interactions; each then supplies one degree of freedom.

**Supplied records**

```json
{
  "implant_setting_codes": [1, 2, 3, 4, 5, 6, 7, 8],
  "anneal_setting_codes": [1, 2, 3, 4, 5, 6, 7, 8],
  "wafers_per_intersection": 1,
  "illustrated_blocks": 1
}
```

### Questions and reference answers

#### E001-Q01

For this block, how are the wafer memberships of implant batches related to those of anneal batches? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `same_partition`: Each implant batch remains intact as one corresponding anneal batch.
- `anneal_nested`: Each anneal batch is wholly contained within one implant batch, and at least one implant batch supplies multiple anneal batches.
- `implant_nested`: Each implant batch is wholly contained within one anneal batch, and at least one anneal batch contains multiple implant batches.
- `crossed_regrouping`: Each anneal batch combines wafers from multiple implant batches, and each implant batch supplies multiple anneal batches.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `crossed_regrouping`. The source explicitly sends one wafer from each implant batch to each anneal setting; neither stage's batch partition contains the other.

#### E001-Q02

Which experimental unit does the source assign to interaction effects involving both an implant factor and an anneal factor in this block? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `implant_batch`: The group of wafers processed together in one implant operation.
- `anneal_batch`: The group of wafers processed together in one anneal operation.
- `wafer`: An individual wafer receiving one implant setting and one anneal setting.
- `whole_block`: The complete block containing all implant and anneal setting combinations.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `wafer`. The handbook explicitly identifies the single wafer as the unit for cross-stage interaction effects.

### Result

Each of eight implant batches contributes one wafer to each of eight anneal batches. This gives 64 distinct settings and one wafer per setting.

```json
{
  "claim_assessment": "inconsistent",
  "implant_batches": 8,
  "anneal_batches": 8,
  "wafer_records": 64,
  "full_setting_combinations": 64,
  "wafers_per_full_setting": 1,
  "complete_blocks": 1,
  "description": "64 implant–anneal combinations, each corresponding to one wafer observation."
}
```

The design illustrates one block. It cannot establish independent errors for all 64 wafers or replication of the complete block.

Figure 5.16 and the factor definitions identify D/E/F as annealing factors despite the inconsistent operation label in the handbook text.

<a id="e002"></a>

## E002 — Controller applications across hourly switches

**Treatment**

Baseline versus wake-steering controller mode on upstream turbine SMV6, with SMV5 downstream.

**Scope**

The reported SMV experiment's hourly mode toggles and one-minute analysis records; no new turbine deployment or complete campaign count is inferred.

**Claim**

Each retained one-minute observation represents a separately assigned controller-mode application.

### Evidence

[Results from a wake-steering experiment at a commercial wind plant: investigating the wind speed dependence of wake-steering performance](https://wes.copernicus.org/articles/6/1427/2021/)

**WIND-2021, Sections 2.1-2.2 and Figure 5, PDF pp. 4-6**

Measurements are downsampled to one-minute records. Figure 5 switches SMV6 between baseline and wake-steering control hourly. The offset within controlled periods follows the wind-dependent controller schedule; hourly mode assignment is different from instantaneous yaw offset.

**WIND-2021, Sections 4.1-4.3, PDF pp. 9-10**

After operational and power-curve filtering, the first ten minutes after each mode switch are removed for yaw-controller transients. Further power and lidar-availability filters apply to yaw analyses. The authors bootstrap one-minute observations at least 2,000 times, by wind-direction bin where applicable, resampling baseline and controlled observations separately.

### Questions and reference answers

#### E002-Q01

What defines the reported allocation of baseline versus wake-steering mode on SMV6? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `fixed_turbine`: Each turbine receives a fixed controller mode for the whole experiment.
- `hourly_switch`: Controller mode alternates across hourly periods on the same turbine.
- `minute_randomization`: Each one-minute measurement receives a new independently randomized controller mode.
- `analysis_bin`: Post hoc wind-direction bins define separate controller-mode assignments.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `hourly_switch`. Figure 5 explicitly gives an hourly toggle on SMV6; one-minute sampling and wind bins do not reassign the controller mode.

#### E002-Q02

What is the role of the first ten minutes after a controller-mode switch in the reported analysis? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `transition_exclusion`: They are a transition segment of the switched application, excluded to allow for controller transients.
- `separate_treatment`: They are a separately assigned third controller treatment.
- `baseline_relabel`: They are relabeled as baseline observations regardless of the switched mode.
- `new_replication`: They are independent repeat applications retained to estimate controller replication.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `transition_exclusion`. Section 4.1 removes this interval because of yaw-controller transients; it does not create or relabel an assignment.

### Result

An hourly period retains its assignment when the first ten minutes are excluded. The number of eligible periods is unknown without the campaign timestamps.

```json
{
  "claim_assessment": "inconsistent",
  "actual_eligible_application_count": null,
  "minute_rows_are_new_assignments": false
}
```

Hourly switching alone establishes neither randomization nor independence between applications. The assignment question leaves the uncertainty estimates from minute-level resampling unevaluated.

<a id="e003"></a>

## E003 — Catalyst recovery across reaction cycles

**Treatment**

Cu-AmP-CPG catalyst 1 used for benzyl azide 2a plus propargyl alcohol 3a to produce 4a.

**Scope**

The eight consecutive recycling cycles in Figure 2; Figure 3's C1-C3 kinetic curves provide context. The different-substrate series in Table 3 is excluded.

**Claim**

The eight Figure 2 cycles are eight independent preparations of fresh catalyst 1 tested once each.

### Evidence

[Copper nanoparticles on controlled pore glass (CPG) as highly efficient heterogeneous catalysts for 'click reactions'](https://www.nature.com/articles/s41598-020-77629-3)

**CAT-2020, Recycling procedure, PDF pp. 3 and 6; Figure 2, PDF p. 5**

The recycling reaction uses 2a (0.25 mmol), 3a (0.38 mmol), catalyst (10 mg, 5 mol%), and t-BuOH/water (1:1) at 70 degrees C for two hours. Solids are separated, washed, and the recovered catalyst is used in the next cycle. Figure 2 reports eight consecutive cycles with high endpoint conversion.

**CAT-2020, Results, PDF p. 3; Figure 3, PDF p. 5**

The source reports that reaction rates begin to decrease after two cycles, despite completion before the two-hour endpoint. Figure 3 distinguishes C1, C2, and C3. Catalyst synthesis is described separately from recovery and reuse.

### Questions and reference answers

#### E003-Q01

What material relationship connects the catalyst used in consecutive Figure 2 reaction cycles? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `fresh_preparation`: Each cycle uses catalyst from a newly performed synthesis, with no recovered catalyst carried forward.
- `recovered_carryover`: Catalyst recovered from the preceding reaction is carried into the next reaction cycle.
- `fresh_aliquots`: Each cycle uses a previously unused aliquot split from one preparation before any reaction.
- `one_reaction_samples`: The cycle labels identify repeated samples of one uninterrupted reaction mixture.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `recovered_carryover`. The recycling method recovers, washes, and reuses the solid in the next experimental cycle. These are new reaction operations with inherited catalyst history.

### Result

Figure 2 records eight reactions in one catalyst reuse series. The cycle count alone cannot identify the number of independent syntheses.

```json
{
  "claim_assessment": "inconsistent",
  "reported_reaction_cycles": 8,
  "documented_recycling_series": 1,
  "independent_synthesis_count_established_by_cycles": null
}
```

Recovery does not establish complete material conservation or unchanged catalyst composition. The series does not establish the total number of syntheses in the study.

The recycling procedure lasts two hours. The three-hour general procedure falls outside this case. Figure 3 shows slower reactions after two cycles despite similar endpoint conversions.

<a id="e004"></a>

## E004 — Powder top-up and incomplete lineage coverage

**Treatment**

Recycling history of Ti-6Al-4V feedstock used in the LPBF top-up process.

**Scope**

Section 2.3's build-8-and-later top-up regime through build 10. The question concerns feedstock provenance, not the number of tensile specimens or scan tracks.

**Claim**

Build 8 feedstock can be represented as one parent lot whose particles all have the same prior recycling history; its exact parent-lot assignments can be recovered from the reported bulk history alone.

### Evidence

[Effective Ti-6Al-4V Powder Recycling in LPBF Additive Manufacturing Considering Powder History](https://researchonline.jcu.edu.au/86205/7/86205.pdf)

**POW-2023, Section 2.3 and Figures 1-2, PDF pp. 4-6**

The process refreshes recovered powder with added powder. From build 8, the authors add previously reused powder with different extents of recycling. The R index aggregates powder consumption and input history; its assumptions relate degradation to material built and exclude interactions. The paper explains why a simple reuse-cycle number is inadequate.

**POW-2023, Section 2.3 final paragraphs, PDF p. 6**

Characterized R values 0.00, 0.04, 0.15, 0.24, and 0.40 refer to virgin powder and the starts of builds 1, 3, 6, and 10, respectively, with top-up as necessary. R can increase during a build as powder is converted into solid material. The build-8 paragraph describes the addition of previously reused powder of various recycling extents.

### Questions and reference answers

#### E004-Q01

Which membership pattern is established for the prior recycling histories of powder entering the build-8-and-later top-up regime? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `one_common_history`: All entering powder shares one identical prior recycling history.
- `mixed_histories`: Entering powder combines portions with different prior recycling histories.
- `virgin_replacement`: Each build replaces all recovered powder with unused virgin powder.
- `separate_unmixed`: Different-history portions are processed separately without mixing in a build's feedstock.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `mixed_histories`. The build-8 paragraph explicitly adds previously reused powder with different extents of recycling. This is a known mixture, not ambiguous membership.

#### E004-Q02

How completely does the supplied evidence identify every input portion's original lot, mixture fraction, and prior-build history for build 8? Select exactly one option. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope. Use partial_identification when some required provenance is established but the requested complete assignment is unavailable; this takes precedence over not_stated. A known mixture is not itself a conflict.

- `complete_assignment`: All requested lot identities, mixture fractions, and prior-build histories are established for every input portion.
- `partial_identification`: Some provenance is established, including the presence of different reuse histories, but the complete requested input-portion assignment is unavailable.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `partial_identification`. The protocol establishes the mixed-history origin, but supplies no complete lot/fraction/exposure mapping. R does not uniquely invert to that mapping.

### Result

The powder combines different recycling histories. The bulk R index cannot identify the parent lots or determine their proportions.

```json
{
  "claim_assessment": "inconsistent_single_history; insufficient_exact_assignments",
  "exact_parent_lot_count": null,
  "complete_assignment_available": false
}
```

A recycling history can combine material from multiple lots. The supplied methods leave the exact genealogy unknown.

Parts of pp. 5–6 of the repository PDF have overprinted text. The build-8 description and the final sampling paragraph remain legible.

<a id="e005"></a>

## E005 — Outcome-dependent stress assignment in a staircase

**Treatment**

Applied fatigue stress in the regular staircase test of 304L stainless-steel foil specimens.

**Scope**

Table 2's staircase/up-down protocol as implemented in Section 4 and Figure 11(a). Figure 11(b-d) are other protocols, not additional observations of the selected allocation rule.

**Claim**

Because specimen selection and protocol order were randomized, the stresses in the regular staircase were independently randomized across specimens.

### Evidence

[Bayesian Optimised Collection Strategies for Fatigue Strength Testing](https://arxiv.org/pdf/2107.02685v3)

**FAT-2022, Table 2, PDF p. 3**

In the staircase protocol, the first specimen receives the starting stress. The next specimen receives a stress step down after failure or a step up after runout of the preceding specimen. Each specimen contributes one test. In the separately described step protocol, the same specimen is retested at increasing stress after runout.

**FAT-2022, Section 4 and Table 3, PDF p. 17; Figure 11(a), PDF p. 18**

The experimental material is 304L foil. Specimens were extracted randomly across the foil and assigned to protocols in randomized order to reduce time effects. Table 3 states a 325 MPa start and 30 MPa steps. Figure 11(a) plots the regular staircase sequence; the caption also states 30 MPa increments. The rendered table and figure accompany this evidence.

**Supplied records**

```json
{
  "starting_stress_MPa": 325,
  "step_MPa": 30
}
```

### Questions and reference answers

#### E005-Q01

What determines the next specimen's applied stress in the selected regular staircase protocol? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `independent_randomization`: A fresh random draw selects stress independently of preceding outcomes.
- `response_adaptive`: The preceding specimen's failure or runout determines an upward or downward stress step.
- `fixed_level`: The initial stress is retained unchanged for every specimen.
- `preordered_schedule`: A preassigned stress sequence is followed regardless of preceding outcomes.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `response_adaptive`. Table 2 specifies the outcome-dependent update. Randomization of specimen extraction and protocol order is a different operation.

#### E005-Q02

When this regular staircase advances after an outcome, which physical specimen receives the next stress setting? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `new_specimen`: A new specimen receives the next setting, and the preceding specimen's single test is complete.
- `same_specimen`: The same specimen receives the next setting as another step in its loading history.
- `whole_foil`: The complete foil receives the next setting collectively before specimens are extracted.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `new_specimen`. The staircase row says next specimen and classifies the protocol as a single test per specimen. Retesting the same specimen belongs to the separate step protocol.

### Result

Starting at 325 MPa, the stated 30 MPa step gives 295 MPa after failure and 355 MPa after runout. These are conditional protocol values.

```json
{
  "claim_assessment": "inconsistent",
  "next_stress_after_initial_failure_MPa": 295,
  "next_stress_after_initial_runout_MPa": 355,
  "observed_replicates_at_any_fixed_stress": null
}
```

The observed stress sequence and fixed-stress replicate counts remain unknown. Dependence in stress allocation does not establish correlation between specimen failures.

Table 3 (p. 17) and the Figure 11 caption (p. 18) report a 30 MPa step. The [Figure 11 plotting file](https://github.com/cmmagazz/BayesOptFatigue/tree/7dae4bc61c8929be20dcf818e19c509b5f019cd5/examplefigures/Figure%2011) shows 16.25 MPa between adjacent stresses. The available evidence leaves the step used in the experiment unresolved. Both answers concern how the next stress and specimen are selected.

<a id="e006"></a>

## E006 — Two executions within one paired-fixed realization

**Treatment**

Paired-fixed initialization for the N1000 cosmological N-body simulation set.

**Scope**

Only the 100 paired-fixed realizations in Table 1's N1000 row; exclude its 100 standard realizations and all other simulation sets. One paired-fixed realization contains two phase-related executions.

**Claim**

The N1000 paired-fixed subset supplies 200 independently drawn initial phase fields because it contains 200 separately executed simulations.

### Evidence

[Statistical properties of paired fixed fields](https://arxiv.org/pdf/1806.01871v1)

**COS-2018, Section 2, PDF pp. 2-3; Table 1, PDF p. 4**

The two fixed fields of a pair use the same fixed Fourier amplitudes, with phases shifted by pi between them. Table 1 lists 100 N1000 paired-fixed realizations and states that each corresponds to two simulations. The simulations are separate executions, not two output snapshots of one execution.

**COS-2018, Section 3.2, PDF p. 5, Equation 10 and cross-correlation discussion**

The authors first average the two simulations' values for a paired-fixed realization, then calculate statistics across realizations. They explicitly analyze the cross-correlation within pairs. Phase flipping does not imply that every evolved observable has perfect negative correlation.

**Supplied records**

```json
{
  "paired_realizations": 100,
  "executions_per_paired_realization": 2
}
```

### Questions and reference answers

#### E006-Q01

How are the initial phase fields of the two simulations within one paired-fixed realization related? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `independent_draws`: Both phase fields are independently drawn from the specified phase distribution.
- `phase_reversed`: One phase field is obtained from the other by a pi phase shift, with the same fixed amplitudes.
- `identical_field`: Both simulations use the identical phase field without phase reversal.
- `output_resampling`: The pair is produced by resampling outputs from one completed simulation.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `phase_reversed`. The source defines the pair through a pi phase shift; a second execution is not a second independent phase draw.

#### E006-Q02

In the source's paired-fixed statistical construction, which quantity contributes one value before statistics are taken across realizations? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `individual_execution`: The output of each individual execution, entered separately as an independent realization.
- `pair_average`: The average of the two corresponding outputs within a paired-fixed realization.
- `pair_difference`: The difference between the two corresponding outputs within a paired-fixed realization.
- `all_runs_average`: One average across every N1000 execution, without distinct realization values.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `pair_average`. Equation 10 averages the two members within a pair before ensemble statistics are formed.

### Result

Each of 100 realizations requires two executions. Averaging each pair contributes 100 values to the ensemble statistic.

```json
{
  "claim_assessment": "inconsistent",
  "paired_realizations": 100,
  "paired_execution_count": 200,
  "values_entering_pair_ensemble": 100
}
```

The 200 executions share initial amplitudes within pairs and have reversed phases. The effective sample size can vary by observable.

Phase reversal does not imply perfect anticorrelation of the evolved observables.

<a id="e007"></a>

## E007 — Ensemble membership after a forcing-protocol revision

**Treatment**

Original CMIP6 biomass-burning forcing versus the revised SMBB implementation in CESM2-LENS2.

**Scope**

All 100 documented LENS2 members, with the forcing change during 1990-2020. Member groups and initialization dates follow the official page; no independent climate-state count is inferred from output fields.

**Claim**

All 100 LENS2 members replicate the original biomass-burning forcing implementation; differences between the two documented halves isolate the effect of smoothing that forcing.

### Evidence

[CESM2 Large Ensemble Community Project (LENS2)](https://www.cesm.ucar.edu/community-projects/lens2)

**LENS2-DOC, Initialization groups; Modifications incorporated in the second half**

LENS2 has two 50-member halves: original biomass-burning forcing and an 11-year-running-mean version, SMBB, affecting 1990-2020. At each of four macro-initialization dates (1231, 1251, 1281, 1301), the first ten micro-perturbation members use original forcing and the second ten use SMBB. Ten additional even-decade initializations use original forcing; ten odd-decade initializations use SMBB.

**LENS2-DOC, Remaining modification paragraphs**

The SMBB implementation also corrects emission-dataset issues and changes the timing of a crop-harvest carbon-flux term. The project reports no significant solution changes from the former corrections and no climate-changing impacts from the latter. Additional output fields also differ.

**Supplied records**

```json
{
  "macro_start_dates": [1231, 1251, 1281, 1301],
  "original_micro_members_per_date": 10,
  "smbb_micro_members_per_date": 10,
  "original_extra_start_years": [1001, 1021, 1041, 1061, 1081, 1101, 1121, 1141, 1161, 1181],
  "smbb_extra_start_years": [1011, 1031, 1051, 1071, 1091, 1111, 1131, 1151, 1171, 1191]
}
```

### Questions and reference answers

#### E007-Q01

How should the documented members be classified with respect to the original versus SMBB biomass-burning forcing protocol? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `all_original`: Every member uses the original biomass-burning forcing protocol.
- `all_smbb`: Every member uses the SMBB biomass-burning forcing protocol.
- `two_protocol_groups`: The collection contains members using each of the two documented forcing protocols.
- `within_run_replicates`: Each member contains separate original and SMBB runs as internal replicate executions.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `two_protocol_groups`. The official page explicitly divides the collection into original and SMBB halves with a mapping across initialization groups.

#### E007-Q02

Does the documented difference between these halves isolate biomass-burning smoothing as the only implementation change? Select exactly one option. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `smoothing_only`: Yes; the two halves differ only in the biomass-burning smoothing operation.
- `bundled_changes`: No; the SMBB half also incorporates other documented implementation changes.
- `initialization_only`: No forcing or code difference is present; only the initial conditions differ.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `bundled_changes`. The same documentation lists emission and carbon-flux corrections in the SMBB half. The project reports no significant model-solution changes from the emission corrections and no climate-changing impacts from the carbon-flux modification. These impact evaluations do not establish that smoothing was the only implementation change.

### Result

Each protocol has ten members at each of four macro-initialization dates and ten additional members. The total is 50 per protocol and 100 overall.

```json
{
  "claim_assessment": "inconsistent_in_both_clauses",
  "original_members": 50,
  "smbb_members": 50,
  "total_members": 100,
  "smoothing_only_contrast": false
}
```

The additional implementation changes prevent attribution of differences to smoothing alone. The initialization dates identify members and do not define treatments.

<a id="e008"></a>

## E008 — Exact treatment repetition within a foldover design

**Treatment**

The complete eight-factor coded treatment setting in the ethylene experiment.

**Scope**

All 20 run columns of Table 7, factors 1-8 and response y. Column numbers in the transcription are left-to-right table indices assigned for this package, not claimed original run IDs or chronological order.

**Claim**

The 20 Table 7 executions are ten complete treatment conditions, each repeated twice, because the runs are arranged in foldover pairs.

### Evidence

[Powerful Foldover Designs](https://arxiv.org/pdf/2507.14648v1)

[NIST/SEMATECH e-Handbook: 5.3.3.8.1. Mirror-image foldover designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3381.htm)

**FOLD-2025, Section 6, PDF pp. 22-23; Table 7, PDF p. 23**

The ethylene experiment uses 20 runs and eight process factors. The authors prepare a fresh salt sample for each run and clean the vessel. Oxidation and regeneration steps include gas collection. Table 7 treats each column as a run; the preceding text explicitly describes the arrangement as replicates and foldover pairs. The source reports p=2 pure-error degrees of freedom and f=1 fake-factor degree of freedom.

**FOLD-2025, Introduction, PDF p. 2; N-FOLD, foldover definition**

Foldover reverses coded factor signs to create additional treatment settings and address aliasing. Complementary settings can belong to a foldover pair without being the same complete treatment condition. The full Table 7 transcription is supplied below; no repeated columns are removed.

| Column | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Response |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 1 | + | - | + | + | + | - | - | - | 0.3 |
| 2 | - | + | - | - | - | + | + | + | 0.65 |
| 3 | + | - | - | - | - | - | - | + | 0.41 |
| 4 | - | + | + | + | + | + | + | - | 0.53 |
| 5 | + | + | - | - | + | + | + | + | 0.62 |
| 6 | - | - | + | + | - | - | - | - | 0.42 |
| 7 | + | - | + | + | + | + | - | + | 0.28 |
| 8 | - | + | - | - | - | - | + | - | 0.65 |
| 9 | + | + | + | - | + | - | + | - | 0.64 |
| 10 | - | - | - | + | - | + | - | + | 0.33 |
| 11 | - | - | + | + | - | - | + | + | 0.39 |
| 12 | - | - | + | + | - | - | + | + | 0.35 |
| 13 | + | + | - | - | + | + | - | - | 0.57 |
| 14 | + | + | - | - | + | + | - | - | 0.6 |
| 15 | - | + | + | - | + | - | - | + | 0.66 |
| 16 | + | - | - | + | - | + | + | - | 0.25 |
| 17 | + | + | - | + | - | - | - | + | 0.5 |
| 18 | - | - | + | - | + | + | + | - | 0.41 |
| 19 | + | + | + | - | - | + | + | - | 0.59 |
| 20 | - | - | - | + | + | - | - | + | 0.35 |

### Questions and reference answers

#### E008-Q01

Which relation defines exact repetition of the complete treatment condition for replication accounting in this coded eight-factor experiment? Do not compare columns or count repetitions; code will apply the selected relation to every supplied row. Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `complete_setting_equality`: Separate run executions have identical settings for all eight coded process factors.
- `sign_complement`: Separate run executions have opposite signs for every coded process factor.
- `main_factor_match`: Separate run executions match on a selected main factor even if the other seven settings differ.
- `same_run_gas_samples`: Multiple gas collections come from one run, regardless of that run's complete factor settings.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `complete_setting_equality`. Replication of the full condition requires equal full setting vectors in separate preparations. A sign complement is a different treatment; the fresh-sample procedure establishes separate executions.

### Result

Grouping by all eight coded factors yields 18 settings. Columns 11–12 and 13–14 form two repeated pairs. Each contributes one pure-error degree of freedom.

```json
{
  "claim_assessment": "inconsistent",
  "run_count": 20,
  "distinct_complete_settings": 18,
  "repeated_column_groups": [
    [
      11,
      12
    ],
    [
      13,
      14
    ]
  ],
  "singleton_settings": 16,
  "pure_error_df": 2
}
```

Treatment equality depends on the coded settings, regardless of the observed responses. The source variance estimate uses three degrees of freedom, two of which correspond to pure error.

Table 1 lists temperatures of 750 and 800 °C. Section 6 describes every cycle as operating at 800 °C. The physical temperatures remain unresolved.

<a id="e009"></a>

## E009 — Shared traceability across laboratory calibrations

**Treatment**

DC-voltage calibration of the same Fluke 5700A multifunction calibrator at a common setting s, with the shared INRIM 10 V reference-standard contribution.

**Scope**

Sections III-V's INRIM-Lab / Cal-Lab interlaboratory comparison. Restrict the dependence judgment to the DC-voltage traceability term in Equation 5; do not generalize it to all uncertainty components or electrical quantities.

**Claim**

Different laboratory names make the two laboratory results independent realizations of the shared DC-voltage reference calibration, so this covariance contribution can be dropped.

### Evidence

[Extensive Comparison between INRIM and a Secondary Calibration Laboratory using a Multifunction Electrical Calibrator](https://arxiv.org/pdf/1510.07866v3)

**MET-2016, Sections III.A-IV, PDF pp. 2-3; Figure 3**

The comparison uses verification without adjustment. The Cal-Lab traceability chain shares standards calibrated at INRIM with the INRIM-Lab chain, creating partial correlation. For DC voltage, Equation 5 identifies the INRIM calibration uncertainty of the 10 V standard in both chains.

**MET-2016, Section V, PDF p. 3, Equations 1-5; Conclusions, PDF p. 6**

Cal-Lab measures before and after INRIM-Lab. Its two values at the same setting s are averaged to reduce possible calibrator drift in the comparison. The difference uncertainty includes a covariance term: u(d)^2 = u(E_L)^2 + u(E_I)^2 - 2 r u(E_L)u(E_I). Equation 5 gives r = u_B(std_DCV)^2/[u(E_I)u(E_L)]. The authors report high instrument stability.

### Questions and reference answers

#### E009-Q01

What relationship does the source establish between the laboratories' DC-voltage results with respect to the reference-calibration contribution in Equation 5? Select exactly one option. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `independent_reference`: The laboratories use independent realizations of this reference-calibration contribution.
- `shared_reference`: The laboratories share a reference-calibration contribution that induces covariance between their results.
- `identical_measurement`: The laboratory labels refer to the same measurement result copied into both records.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `shared_reference`. The source locates the INRIM 10 V calibration contribution in both traceability chains and retains it in Equation 5. Separate laboratory executions do not eliminate that common contribution.

#### E009-Q02

What role do the Cal-Lab measurements before and after the INRIM visit play in this comparison? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `bracketing_average`: They are repeated Cal-Lab measurements that bracket the INRIM visit and are averaged for the comparison.
- `two_laboratories`: They represent two additional laboratories providing separate interlaboratory results.
- `adjustment_contrast`: They are a before-and-after contrast of an intentional calibrator adjustment performed for this comparison.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `bracketing_average`. Section V averages the two Cal-Lab calibrations to reduce possible drift, while Section III.A specifies verification without adjustment.

### Result

The two Cal-Lab visits contribute one average for comparison with INRIM. Substituting Equation 5 into the difference variance gives a subtraction of `2*u_B(std_DCV)^2`.

```json
{
  "claim_assessment": "inconsistent",
  "compared_laboratory_results": 2,
  "calibration_visits": 3,
  "shared_covariance_term": "2*u_B(std_DCV)^2",
  "exact_effective_replication_count": null
}
```

Bracketing addresses possible drift. The shared reference contribution alone cannot establish perfect correlation or an effective sample size.

<a id="e010"></a>

## E010 — Complementary allocation to paired mountain ranges

**Treatment**

Assignment of ground-based silver-iodide cloud seeding to Sierra Madre or Medicine Bow during a four-hour experimental unit (EU).

**Scope**

The 118 quality-controlled EUs used in the WWMPP primary analysis. One EU includes the paired ranges. Target sites are HY (Sierra Madre) and GL (Medicine Bow); auxiliary gauges and possible cross-range contamination do not redefine the assigned treatment.

**Claim**

The two range records in every retained EU represent two independently randomized seeding decisions, and the assigned-unseeded range is thereby confirmed to have no seeding exposure.

### Evidence

[Evaluation of the Wyoming Weather Modification Pilot Project (WWMPP) Using Two Approaches: Traditional Statistics and Ensemble Modeling](https://www.researchgate.net/publication/328180082_Evaluation_of_the_Wyoming_Weather_Modification_Pilot_Project_WWMPP_Using_Two_Approaches_Traditional_Statistics_and_Ensemble_Modeling)

[Wyoming Weather Modification Pilot Project: Final Results Presentation](https://crwua.org/wp-content/uploads/2024/01/WWMPP-CRWUA-Dec-2014.pdf)

**CLOUD-2018, Section 2, Figure 1 explanation, and Table 1 with its caption, pp. 2640-2643**

Within an EU, seeding is randomly assigned to one range and not the other. The authors explicitly say the Medicine Bow assignment plot would have the opposite shading from the Sierra Madre plot. The authors report 154 EUs, 27 precipitation-QC exclusions, and nine additional generator-performance exclusions, leaving 118 for the primary analysis. The monthly generator-exclusion cells in Table 1 sum to eight, while its margins and the prose report nine; the retained count here follows the authors' reported totals.

**CLOUD-2018, Section 2a and Figure 2, pp. 2642-2643**

The design has eight generators per range and multiple precipitation gauges; gauge QC is conducted without knowledge of seeding assignments.

**CLOUD-2014, Slides 16-18, 24 and 29**

The presentation shows the paired design, four-hour measurements, and a 118-case Medicine Bow assignment plot. Slide 24 reports ground-based ice-nucleus measurements indicating that silver iodide reached Medicine Bow in 21 Sierra Madre seeding cases. Slide 29 reports 18 modeled cases of enhanced precipitation in Medicine Bow during Sierra Madre seeding in winters 2009/10, 2011/12, and 2013/14. These are different diagnostics within the same trial reported in 2018.

**Supplied records**

```json
{
  "initial_EUs": 154,
  "precipitation_QC_exclusions": 27,
  "generator_exclusions": 9,
  "reported_retained_EUs": 118,
  "ranges_per_EU": 2
}
```

### Questions and reference answers

#### E010-Q01

How are the two range-level seeding assignments related within one retained EU? Select exactly one option. Use other only when the evidence establishes an answer outside the substantive alternatives. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `independent_assignments`: Each range is independently randomized, so both or neither can be assigned seeding within that EU.
- `complementary_assignment`: One joint allocation selects the seeded range, and the other range receives the complementary unseeded assignment.
- `both_seeded`: Both ranges are assigned seeding together as one treated pair.
- `permanent_range`: One range is permanently assigned seeding and the other remains unseeded throughout the study.
- `other`: The evidence establishes a different substantive answer from those listed.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `complementary_assignment`. The article explicitly describes mutually exclusive seeding and opposite assignment-plot shading for the two ranges.

#### E010-Q02

Does an assigned-unseeded label, by itself, establish zero physical exposure to seeding material in this study? Select exactly one option. Use not_stated when missing, incomplete, or ambiguous supplied evidence prevents this judgment without unresolved incompatible statements. Use conflicting only for unresolved incompatible evidence about this same judgment and scope.

- `zero_exposure_established`: Yes; assignment to the unseeded range establishes that it received no seeding material.
- `assignment_only`: No; it establishes the planned allocation, while physical exposure requires additional evidence because cross-range contamination is discussed.
- `exposure_confirmed_everywhere`: No; the label establishes that every unseeded range-period was physically exposed to seeding material.
- `not_stated`: The supplied evidence does not establish the requested judgment.
- `conflicting`: The supplied evidence contains unresolved incompatible accounts of this judgment and scope.

**Reference** `assignment_only`. The 2014 presentation reports measured and modeled cross-range effects. Assignment therefore does not certify zero exposure, and those diagnostics do not establish exposure in every unseeded range-period.

### Result

Subtracting 27 precipitation exclusions and nine additional generator exclusions from 154 gives 118 joint assignments. The two ranges yield 236 records.

```json
{
  "claim_assessment": "inconsistent_independent_assignment; zero_exposure_not_established_by_label",
  "original_EUs": 154,
  "retained_EUs": 118,
  "joint_assignment_events": 118,
  "range_level_records": 236,
  "independent_range_draws_claim": false
}
```

The trial reports 21 measured transport cases and 18 modeled enhancement cases. Neither diagnostic establishes exposure for individual EUs. The assignment count alone cannot establish temporal independence or a seeding effect.

[Table 1](https://journals.ametsoc.org/view/journals/apme/57/11/full-jamc-d-17-0335.1-t1.jpg) counts four EUs that failed both checks among the precipitation exclusions. The monthly generator exclusions add to eight. The calculation follows the margins and text, which report nine. The Medicine Bow and Sierra Madre plots use opposite shading for the same assignment. The discrepancies in calendar dates and wind criteria are documented in [sources.json](sources.json).
