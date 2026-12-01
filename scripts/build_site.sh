#!/usr/bin/env bash
# Build the documentation site into site/ (published to the gh-pages branch).
set -euo pipefail
cd "$(dirname "$0")/.."
SCHEMA=src/rapid_registry_schema/schema/rapid_registry.yaml
rm -rf docs/elements site docs/rapid_registry.schema.json docs/rapid_registry.owl.ttl
uv run gen-doc -d docs/elements --diagram-type mermaid_class_diagram --include-top-level-diagram "$SCHEMA"
python3 -I scripts/fix_gendoc.py docs/elements
uv run gen-json-schema "$SCHEMA" > docs/rapid_registry.schema.json
uv run gen-owl "$SCHEMA" > docs/rapid_registry.owl.ttl 2>/dev/null
uv run mkdocs build --strict
touch site/.nojekyll
