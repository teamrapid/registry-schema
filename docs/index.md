# RAPID Registry Schema

A [LinkML](https://linkml.io) data model for the rare disease patient-registry
data aggregated under RAPID Technical Area 1, built from the
[RAPID TA1 Registries & Data Inventory](https://github.com/teamrapid/registry-schema/blob/main/RAPID_TA1_Registries_Data_Inventory.xlsx)
and modelled on the
[BioData Catalyst Harmonized Model](https://rtiinternational.github.io/NHLBI-BDC-DMC-HM/),
the [LinkML Core Model for Clinical Data Collection](https://linkml.io/cmdr)
and the rare disease common data model [RD-CDM](https://github.com/BIH-CEI/rd-cdm)
behind [RareLink](https://github.com/BIH-CEI/RareLink).

**Status:** draft, version 0.1.0, for review by the RAPID TA1 teams.

## Where to start

- **[Schema reference](elements/index.md)** — every class, slot and value set,
  with diagrams and its bindings to ontologies.
- **[Terminologies](terminology.md)** — which vocabulary each value uses and how
  codes are checked.
- **[Survey alignment](survey-alignment.md)** — the GRDR common data elements,
  GenomeConnect and RARE-X surveys aligned to the schema as worked examples.
- **[RareLink and RD-CDM](rarelink-alignment.md)** — how all 79 RD-CDM elements
  map to the schema.
- **[Governance metadata](governance.md)** — Data Inventory entries, the
  program-wide patient index and consent status.

## Downloads

- Schema source (YAML): [rapid_registry.yaml](https://github.com/teamrapid/registry-schema/blob/main/src/rapid_registry_schema/schema/rapid_registry.yaml)
- Generated JSON Schema: [rapid_registry.schema.json](rapid_registry.schema.json)
- Generated OWL: [rapid_registry.owl.ttl](rapid_registry.owl.ttl)
- Source and issues: [github.com/teamrapid/registry-schema](https://github.com/teamrapid/registry-schema)
