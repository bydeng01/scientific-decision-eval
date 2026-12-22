# Case index

The paper compares models on the ten groups marked **Model + code**. Models
select a relation for each Choice using the supplied evidence and candidates.
Deterministic rules written for the prepared passages make the selections for
the other ten groups. In both
settings, code computes the scientific outputs and claim labels.

The 20 groups contain 40 scientific Choices and 25 claims. The evidence comes
from 21 source records. Three share one NIST handbook and two describe one
cloud-seeding trial, which leaves 18 distinct sources. A separate test, D01-O,
uses the D01 evidence with one answer option removed. It is excluded from
the scientific totals.

| Case group | Choice IDs | Method | Source IDs | Additional source check |
|---|---|---|---|---|
| [D01](../s2-nonbio-v1/CASES.md#d01) · Concrete mixing batches and test prisms | D01.unit, D01.membership, D01-O.omitted_unit | Rules | U | No |
| [D02](../s2-nonbio-v1/CASES.md#d02) · Titanium specimens and manufacturing builds | D02.unit, D02.membership | Rules | A | No |
| [D03](../s2-nonbio-v1/CASES.md#d03) · Water-bath runs and specimen assignments | D03.treatment_level, D03.run_boundary, D03.specimen_assignment | Rules | U | No |
| [C01](../s2-nonbio-v1/CASES.md#c01) · Treatment units for copper strips | C01-T.unit, C01-A.unit | Rules | N | No |
| [H01](../s2-nonbio-v1/CASES.md#h01) · Laser settings and heat treatments | H01-L.unit, H01-T.unit, H01-T.membership | Rules | H | No |
| [C02](../s2-nonbio-v1/CASES.md#c02) · Repeated scans of wear scars | C02.unit, C02.identifier | Rules | J | No |
| [E001](../s2-nonbio-expansion/batch-001/CASES.md#e001) · Wafer regrouping between processing stages | E001-Q01, E001-Q02 | Rules | N-STRIP | No |
| [E002](../s2-nonbio-expansion/batch-001/CASES.md#e002) · Wind turbine controller switches | E002-Q01, E002-Q02 | Rules | WIND-2021 | Yes |
| [E003](../s2-nonbio-expansion/batch-001/CASES.md#e003) · Catalyst reuse across reaction cycles | E003-Q01 | Rules | CAT-2020 | Yes |
| [E004](../s2-nonbio-expansion/batch-001/CASES.md#e004) · Powder reuse in additive manufacturing | E004-Q01, E004-Q02 | Model + code | POW-2023 | No |
| [E005](../s2-nonbio-expansion/batch-001/CASES.md#e005) · Stress assignment in staircase fatigue tests | E005-Q01, E005-Q02 | Model + code | FAT-2022 | No |
| [E006](../s2-nonbio-expansion/batch-001/CASES.md#e006) · Paired-fixed cosmological simulations | E006-Q01, E006-Q02 | Model + code | COS-2018 | Yes |
| [E007](../s2-nonbio-expansion/batch-001/CASES.md#e007) · Biomass-burning protocols in climate simulations | E007-Q01, E007-Q02 | Model + code | LENS2-DOC | Yes |
| [E008](../s2-nonbio-expansion/batch-001/CASES.md#e008) · Treatment replication in a foldover design | E008-Q01 | Rules | FOLD-2025, N-FOLD | Yes |
| [E009](../s2-nonbio-expansion/batch-001/CASES.md#e009) · Shared calibration standards across laboratories | E009-Q01, E009-Q02 | Model + code | MET-2016 | No |
| [E010](../s2-nonbio-expansion/batch-001/CASES.md#e010) · Cloud seeding across paired mountain ranges | E010-Q01, E010-Q02 | Model + code | CLOUD-2018, CLOUD-2014 | Yes |
| [B001](../s2-biology-expansion/batch-001/CASES.md#b001) · Prenatal exposure across generations | B001-Q01, B001-Q02 | Model + code | BIO-EXP-2012 | Yes |
| [B002](../s2-biology-expansion/batch-001/CASES.md#b002) · Independent cultures and colony counts | B002-Q01, B002-Q02 | Model + code | BIO-LD-1943 | Yes |
| [B003](../s2-biology-expansion/batch-001/CASES.md#b003) · Biological replication in pooled RNA samples | B003-Q01, B003-Q02 | Model + code | BIO-RNA-2015 | Yes |
| [B004](../s2-biology-expansion/batch-001/CASES.md#b004) · Mosaic founders and germline inheritance | B004-Q01, B004-Q02 | Model + code | BIO-TYR-2014 | Yes |

One author reviewed all reference answers. An additional source check covered
18 Choices in ten groups, including 14 of the 20 Choices answered by models.
The other six belong to E004, E005 and E009.
