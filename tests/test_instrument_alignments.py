"""Instrument alignments (examples/instruments) validate and point at real schema targets."""

from pathlib import Path

import pytest
import yaml
from linkml.validator import validate_file
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "src" / "rapid_registry_schema" / "schema" / "rapid_registry.yaml"
ALIGNMENTS = sorted((ROOT / "examples" / "instruments").glob("*.yaml"))
SV = SchemaView(str(SCHEMA))


def _targets(doc):
    for q in doc.get("questionnaires", []):
        for t in q.get("maps_to", []):
            yield q["id"], t
        for item in q.get("items", []):
            for t in item.get("maps_to", []):
                yield f"{q['id']}#{item['link_id']}", t


@pytest.mark.parametrize("path", ALIGNMENTS, ids=lambda p: p.name)
def test_alignment_validates(path):
    report = validate_file(path, SCHEMA, "RegistryDataset")
    assert not report.results, [r.message for r in report.results]


@pytest.mark.parametrize("path", ALIGNMENTS, ids=lambda p: p.name)
def test_alignment_targets_exist(path):
    doc = yaml.safe_load(path.read_text())
    bad = []
    for where, target in _targets(doc):
        cls, _, slot = target.partition(".")
        if cls not in SV.all_classes() or (slot and slot not in SV.class_slots(cls)):
            bad.append(f"{where}: {target}")
    assert not bad, bad


def test_third_party_instruments_list_no_items():
    """Third-party instruments are named and counted, never itemised."""
    for path in ALIGNMENTS:
        for q in yaml.safe_load(path.read_text()).get("questionnaires", []):
            if q.get("third_party_owned"):
                assert not q.get("items"), f"{path.name}: {q['id']} lists items"
