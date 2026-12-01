# Rare disease surveys aligned to the schema

Several groups have already done careful work on what rare disease registries
should ask patients and families. This page shows how three of those survey
sets line up with the RAPID Registry Schema, as worked examples of the schema
in use. The alignments live in [`examples/instruments/`](https://github.com/teamrapid/registry-schema/tree/main/examples/instruments).

These alignments describe where each survey's answers would land in the
schema. They are not a request for anyone to change their surveys: RAPID
harmonizes data at intake, and registries keep collecting data the way that
works for their communities.

## At a glance

| Survey set | Maintained by | Aligned at | Coverage | File |
|---|---|---|---|---|
| GRDR Common Data Elements | NIH/NCATS Office of Rare Diseases Research | Element level | 57 of 76 entries map; the rest are mostly direct identifiers, deliberately not stored | `grdr-common-data-elements.yaml` |
| GenomeConnect | ClinGen | Module level | All four modules map | `genomeconnect.yaml` |
| RARE-X surveys | Global Genes | Survey level | All 77 surveys map: 31 RARE-X surveys and 46 third-party instruments | `rare-x-surveys.yaml` |

## Respecting each group's terms

Each set comes with its own terms, and the alignments follow them.

- **GRDR Common Data Elements.** Published by GRDR on
  [medical-data-models.org](https://medical-data-models.org/12573) under
  Creative Commons BY-NC 3.0. The alignment lists element IDs and short concept
  names with attribution, without question wording or answer lists, and the
  file carries the same licence.
- **GenomeConnect.** Site and survey content is copyright ClinGen's
  GenomeConnect, and reuse needs their written permission. The alignment
  describes each module in our own words, from the published papers, and
  reproduces no questions. An item-level alignment would follow their
  permission; a draft request is at the end of this page.
- **RARE-X.** The data dictionary was shared with RAPID and is not public, and
  46 of its 77 surveys are instruments owned by others (for example Vineland-3,
  CBCL, PEDI-CAT, Neuro-QoL, PROMIS, SF-36 and WHODAS 2.0). The committed file
  is survey-level only: each survey's name and the schema classes it fills.
  The data dictionary is not in this repository, and the field-by-field
  crosswalk is generated into the git-ignored `local/` folder by
  `scripts/align_rarex.py` for RAPID's own use.

A third-party instrument is marked `third_party_owned: true` and is never
itemized; a test enforces this.

## What each set taught the schema

**GRDR Common Data Elements.** GRDR's 2010–2017 work is the ancestor of much
rare disease registry practice, and most of its elements already had a home.
Two that did not were added: `Demography.household_size` and
`Participant.clinical_trial_participation`. A few remain outside RAPID's scope
for now and are noted item by item: nationality, birthplace below country
level, parents' education, reproductive history, and contact preferences.
Names, street address, email and phone are kept by the registries and the
Linkage Honest Broker, never in this model.

**GenomeConnect.** GenomeConnect asks patient-friendly questions organized by
body system and maps the answers to HPO terms behind the scenes, and its
genetic counselors curate uploaded test reports and share them with ClinVar
([Kirkpatrick et al. 2015](https://doi.org/10.1002/humu.22838);
[Savatt et al. 2018](https://doi.org/10.1002/humu.23633)). That is very close to
the pattern RAPID uses: lay-language answers stored as HPO-coded
`PhenotypicFeature` records, and curated results as `GeneticTest` and
`GeneticFinding`.

**RARE-X.** RARE-X uses the same two-level pattern: a Head-to-Toe screen,
followed by a survey for each body system flagged, each asking whether a
symptom is present, when it appeared and when it was diagnosed. Those map to
`PhenotypicFeature` (phenotype, age at onset) and `Condition`. Its Genetic
Curation form maps to `GeneticTest` and `GeneticFinding`, and its Diagnosis
Survey carries detailed family history that maps to `FamilyHistory`. Its many
standard instruments map to `QuestionnaireResponse`, and WHODAS 2.0 also feeds
`DisabilityAssessment`, since WHODAS is built on the ICF.

## Other survey sets

- **PRISM library.** A library of over 2,200 standardized rare disease
  registry questions, including all GRDR elements
  ([Richesson et al. 2012](https://doi.org/10.2196/ijmr.2107)). A useful source
  when a registry asks for a well-worded question; not aligned here.
- **NORD IAMRARE.** NORD's registry platform offers standardized surveys, but
  their content is not public. We would be glad to align them in the same way
  if NORD shares a data dictionary.

## Draft request to GenomeConnect

> Dear GenomeConnect team,
>
> We are building an open data model for RAPID, an ARPA-H rare disease
> program, to help bring patient registry data together. GenomeConnect's
> approach of plain-language, body-system questions mapped to HPO terms, with
> curated results shared to ClinVar, closely matches what we are aiming for,
> and we have cited your 2015 and 2018 papers as a model.
>
> At the moment we describe GenomeConnect only at the module level, in our own
> words. With your permission, we would like to align the General Health
> Survey item by item: each question's HPO mapping and where it would land in
> our schema. We would credit GenomeConnect, follow any wording or attribution
> you prefer, and share the result with you before publishing.
>
> Thank you for considering it, and for the work behind GenomeConnect.

Send to info@genomeconnect.org.

## Sources

- GRDR Common Data Elements form, medical-data-models.org: <https://medical-data-models.org/12573>
- Rubinstein YR, McInnes P. NIH/NCATS/GRDR Common Data Elements: a leading force for standardized data collection. *Contemp Clin Trials* 2015;42:78-80. <https://doi.org/10.1016/j.cct.2015.03.003>
- Kirkpatrick BE et al. GenomeConnect: matchmaking between patients, clinical laboratories and researchers to improve genomic knowledge. *Hum Mutat* 2015;36(10):974-978. <https://doi.org/10.1002/humu.22838>
- Savatt JM et al. ClinGen's GenomeConnect Registry Enables Patient-Centered Data Sharing. *Hum Mutat* 2018;39(11):1668-1676. <https://doi.org/10.1002/humu.23633>
- GenomeConnect terms and conditions: <https://www.genomeconnect.org/en/terms-conditions.html>
- Richesson RL, Shereff D, Andrews JE. Standardization of Questions in Rare Disease Registries: The PRISM Library Project. *Interact J Med Res* 2012;1(2):e10. <https://doi.org/10.2196/ijmr.2107>
- NCATS Rare Diseases Registry Program (RaDaR): <https://registries.ncats.nih.gov/?p=171>
- RARE-X data dictionary, Global Genes (shared with RAPID; not public and not in this repository)
