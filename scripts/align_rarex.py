"""Align the RARE-X data dictionary to the RAPID Registry Schema.

The RARE-X data dictionary (Global Genes) was shared with RAPID and is not
public, and many of its surveys are third-party instruments. So this script
writes two outputs:

* examples/instruments/rare-x-surveys.yaml (committed): one Questionnaire per
  survey, with whether it is a third-party instrument and the schema classes
  or slots its answers populate. Survey-level only: no field names, wording
  or item counts. The dictionary itself is never committed.
* local/rare-x-field-crosswalk.tsv (git-ignored): every exported column with
  its target. Shared only with the data dictionary's owner's agreement.

    uv run python scripts/align_rarex.py local/RAPID_RARE_X_Data_Dictionary_2026-11-24.xlsx
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import openpyxl
import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT_YAML = ROOT / "examples" / "instruments" / "rare-x-surveys.yaml"
OUT_TSV = ROOT / "local" / "rare-x-field-crosswalk.tsv"

# Columns repeated at the top of every sheet (export header) and the
# general-information blocks some sheets embed; counted once, not per survey.
SHARED_SURVEYS = {"General Information", "Device Data", "Symptoms and Activities"}

L2_TARGETS = ["PhenotypicFeature.phenotype", "PhenotypicFeature.age_at_onset", "Condition.condition_concept"]

# RARE-X-authored surveys: sheet name -> schema targets.
RAREX_SURVEYS: dict[str, list[str]] = {
    "General Info - Patients": [
        "Participant", "Person.date_of_birth", "Person.vital_status", "Death.age_at_death",
        "Demography.sex_at_birth", "Demography.gender_identity", "Demography.race",
        "Demography.ethnicity", "Demography.primary_language", "Demography.country_of_birth",
        "Demography.household_income_range", "Demography.insurance_type", "Address.country",
        "Address.postal_code", "Diagnosis.condition_concept", "Consent.consent_status",
        "FamilyRelationship",
    ],
    "Head to Toe": ["PhenotypicFeature.phenotype", "PhenotypicFeature.age_at_onset", "GeneticTest"],
    "Diagnosis Survey": [
        "Diagnosis.condition_concept", "Diagnosis.diagnosis_status", "Diagnosis.age_at_diagnosis",
        "FamilyHistory.relative_conditions", "FamilyHistory.relationship",
    ],
    "Genetic Curation": [
        "DocumentFile.document_type", "GeneticTest.test_type", "GeneticTest.is_curated",
        "GeneticTest.structural_variant_method", "GeneticFinding.gene", "GeneticFinding.hgvs_c",
        "GeneticFinding.hgvs_p", "GeneticFinding.zygosity", "GeneticFinding.acmg_classification",
    ],
    "Medical Encounters": ["Encounter.encounter_class", "Encounter.record_date", "Condition.condition_concept"],
    "Med-Supp Usage": [
        "DrugExposure.drug_name_as_reported", "DrugExposure.is_supplement", "DrugExposure.indication",
        "QuestionnaireResponse.items",
    ],
    "Interven-Med Diets": ["DrugExposure.is_supplement", "Procedure.procedure_concept"],
    "Burden of Illness": ["PhenotypicFeature.severity", "Observation.value_concept", "QuestionnaireResponse.items"],
    "Quality of Life": ["QuestionnaireResponse.items", "Observation.value_quantity"],
    "Loss": ["Person.vital_status", "Death.cause_of_death", "Death.age_at_death", "Specimen"],
    "Race Ethnicity": ["Demography.race", "Demography.ethnicity"],
    "L2 Mothers Pregnancy": ["Person.gestational_age_at_birth", "PhenotypicFeature.phenotype"],
}

# Third-party instruments: sheet-name prefix -> extra targets beyond the response.
THIRD_PARTY_EXTRA = {"WHODAS": ["DisabilityAssessment"]}


def targets_for(sheet: str) -> tuple[list[str], bool]:
    """Schema targets for a sheet, and whether it is a third-party instrument."""
    if sheet in RAREX_SURVEYS:
        return RAREX_SURVEYS[sheet], False
    if sheet.startswith("L2 "):
        return L2_TARGETS, False
    extra = next((v for k, v in THIRD_PARTY_EXTRA.items() if sheet.startswith(k)), [])
    return ["QuestionnaireResponse.items", *extra], True


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    wb = openpyxl.load_workbook(argv[1], read_only=True)
    questionnaires, crosswalk = [], []
    for ws in wb.worksheets:
        rows = [r for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)][1:]
        own = [r for r in rows if r[4] != "system export field"
               and (ws.title == "General Info - Patients" or r[1] not in SHARED_SURVEYS)]
        names = [r[1] for r in own if r[1] and r[1] != ws.title]
        full_name = max(set(names), key=names.count) if names else ws.title
        targets, third_party = targets_for(ws.title)
        q = {
            "id": f"rapid:instrument/rare-x-{slug(ws.title)}",
            "name": full_name,
            "instrument_type": "STANDARD_INSTRUMENT" if third_party else "CUSTOM_SURVEY_FORM",
            "publisher": "Global Genes, RARE-X" if not third_party else "Third party (administered on RARE-X)",
            "terms_of_use": (
                "Third-party instrument; its owner's terms govern use. Not reproduced here."
                if third_party else
                "RARE-X survey shared with RAPID; aligned at survey level only."),
            "third_party_owned": third_party,
            "maps_to": targets,
        }
        questionnaires.append(q)
        for r in rows:
            shared = r[4] == "system export field" or (ws.title != "General Info - Patients" and r[1] in SHARED_SURVEYS)
            crosswalk.append([ws.title, r[1], r[2], r[4], "shared export header" if shared else "; ".join(targets)])
    header = (
        "# Survey-level alignment of the RARE-X data dictionary (Global Genes) to the\n"
        "# RAPID Registry Schema, at survey level only. Generated by\n"
        "# scripts/align_rarex.py. Field names, question wording and item counts\n"
        "# are not included; third-party instruments are named only.\n"
    )
    OUT_YAML.write_text(header + yaml.safe_dump({"questionnaires": questionnaires},
                                                sort_keys=False, allow_unicode=True, width=100))
    OUT_TSV.parent.mkdir(exist_ok=True)
    with OUT_TSV.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["sheet", "survey", "export_column", "response_type", "rapid_target"])
        w.writerows(crosswalk)
    n_tp = sum(q["third_party_owned"] for q in questionnaires)
    print(f"{len(questionnaires)} surveys ({n_tp} third-party), {len(crosswalk)} columns -> {OUT_TSV}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
