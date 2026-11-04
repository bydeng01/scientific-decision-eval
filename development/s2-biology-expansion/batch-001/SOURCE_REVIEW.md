# Primary-source review

The evidence files preserve original articles, supplements, or primary manuscript text, together with extraction and page images where available. Numeric records were manually checked at the locations below. Source versions and file information are recorded in `sources.json`.

## BIO-EXP-2012

[Manikkam et al. (2012). Transgenerational Actions of Environmental Compounds on Reproductive Disease and Identification of Epigenetic Biomarkers of Ancestral Exposures. PLOS ONE 7(2): e31901.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0031901)

Published article and linked Supplemental Table S1 (.s007).

**Checked locations**

- Main PDF p. 2 Results: F0-only injection, breeding, and F0/F1/F2 developmental exposure explanation; visually checked.
- Main PDF p. 9 treatment and breeding methods; visually checked.
- Supplemental Table S1B p. 1 and S1C p. 2, Dioxin row; visually checked cell by cell.

**Inspection limits**

- No individual pedigree was reconstructed. Four F1 weaned litters are not treated as a complete register of all injected F0 dams.
- The source's mechanistic and toxicological claims are not benchmark reference conclusions. The generational classification concerns the original exposure window, not measured chemical absence.

**Source files**

- [evidence/exposure-2012.html](evidence/exposure-2012.html)
- [evidence/exposure-2012.pdf](evidence/exposure-2012.pdf)
- [evidence/exposure-2012.txt](evidence/exposure-2012.txt)
- [evidence/exposure-2012-p02.png](evidence/exposure-2012-p02.png)
- [evidence/exposure-2012-p09.png](evidence/exposure-2012-p09.png)
- [evidence/exposure-2012-tableS1.pdf](evidence/exposure-2012-tableS1.pdf)
- [evidence/exposure-2012-tableS1.txt](evidence/exposure-2012-tableS1.txt)
- [evidence/exposure-2012-tableS1-p01.png](evidence/exposure-2012-tableS1-p01.png)
- [evidence/exposure-2012-tableS1-p02.png](evidence/exposure-2012-tableS1-p02.png)

## BIO-LD-1943

[Luria and Delbrueck (1943). Mutations of Bacteria from Virus Sensitivity to Virus Resistance. Genetics 28: 491-511.](https://doi.org/10.1093/genetics/28.6.491)

Scan of the original 21-page article; public Pennsylvania State University mirror.

**Checked locations**

- Printed p. 493, mutation and descendant hypotheses; text checked.
- Printed p. 502, plating methods; text checked.
- Printed p. 503 Table 1, experiment 11a, all ten counts; visually checked.
- Printed p. 504 Table 2, experiment 11, all ten counts; visually checked.
- Printed pp. 496 and 507-508, clone definition and mutation-rate limitations; text checked.

**Inspection limits**

- OCR reading order is unreliable for the tables; the numeric transcription uses the rendered scan.
- No exact mutation-origin allocation, mutation-rate estimate, or new significance test is produced.

**Source files**

- `evidence/luria-delbruck-1943.pdf` (not distributed)
- [evidence/luria-delbruck-1943.txt](evidence/luria-delbruck-1943.txt)
- [evidence/luria-delbruck-1943-p03.png](evidence/luria-delbruck-1943-p03.png)
- [evidence/luria-delbruck-1943-p12.png](evidence/luria-delbruck-1943-p12.png)
- [evidence/luria-delbruck-1943-p13.png](evidence/luria-delbruck-1943-p13.png)
- [evidence/luria-delbruck-1943-p14.png](evidence/luria-delbruck-1943-p14.png)

## BIO-RNA-2015

[Rajkumar et al. (2015). Experimental validation of methods for differential gene expression analysis and sample pooling in RNA-seq. BMC Genomics 16:548.](https://link.springer.com/article/10.1186/s12864-015-1767-y)

Published article and original Additional file 10 (JPEG).

**Checked locations**

- Main PDF p. 6, RNA samples, RNA-seq analysis and DEG analyses; visually checked.
- Additional file 10, every pool label and contributor list; visually checked.
- Figure 2 caption and separate individual-sample comparison; text checked.

**Inspection limits**

- The study also provides individual libraries. Their existence is retained in the evidence; the benchmark claim is explicitly restricted to the pooled arm.
- No differential-expression analysis is rerun, and no general claim about pooling accuracy or scalar effective sample size is made.

**Source files**

- [evidence/pooling-2015.html](evidence/pooling-2015.html)
- [evidence/pooling-2015.pdf](evidence/pooling-2015.pdf)
- [evidence/pooling-2015.txt](evidence/pooling-2015.txt)
- [evidence/pooling-2015-p06.png](evidence/pooling-2015-p06.png)
- [evidence/pooling-2015-design.jpeg](evidence/pooling-2015-design.jpeg)

## BIO-TYR-2014

[Yen et al. (2014). Somatic mosaicism and allele complexity induced by CRISPR/Cas9 RNA injections in mouse zygotes. Developmental Biology 393(1):3-9.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4166609/)

NCBI BioC XML of PMC4166609 / NIHMS627582; primary author-manuscript text.

**Checked locations**

- Methods: RNA injections into mouse zygotes and Tyr mutation analysis.
- Results: Characterization of CRISPR/Cas9-induced Tyr mutations, including mouse #30 and the 23-founder aggregate.
- Results: Germ line transmission of targeted Tyr alleles.
- Discussion: Complete albinism and pigmentation mosaicism paragraph, explicitly stating why hybrid mosaics were not tested.
- Publisher Figure 3C, Mouse 30: deletion alleles 1-5 and insertion allele 6; visually checked on 2026-09-21. [Publisher Figure 3](https://ars.els-cdn.com/content/image/1-s2.0-S0012160614003133-gr3_lrg.jpg)

**Inspection limits**

- The archived NCBI BioC XML is author-manuscript text. Publisher Figure 3C was retrieved separately and visually inspected; the full publisher text/PDF remains unavailable for version comparison.
- The author-manuscript Results paragraph beginning A variety of mutations within exon 4 reports five mutant alleles in mouse #30 and also discusses allele 6. Publisher Figure 3C lists six #30 entries: alleles 1-5 under deletions and allele 6 under insertions. The exact count remains unresolved; both accounts support within-founder mosaicism. The figure column n counts sequenced clones per allele.
- The Results and Discussion contain inconsistent insertion/deletion or allele-effect wording for C57BL/6N mouse #14; that sequence-level interpretation is excluded.
- The 5% reporting threshold does not enumerate every allele or cell. No F1 sequence dataset was reanalysed.

**Source files**

- [evidence/mosaic-2014-bioc.xml](evidence/mosaic-2014-bioc.xml)
- [evidence/mosaic-2014-bioc.txt](evidence/mosaic-2014-bioc.txt)
