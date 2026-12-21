
import json
from pathlib import Path
from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parent

schema_path = root / "schema" / "theme-manifest.schema.json"
manifest_path = root / "packages" / "norse" / "manifest.json"

with schema_path.open(encoding="utf-8") as f:
    schema = json.load(f)

with manifest_path.open(encoding="utf-8") as f:
    manifest = json.load(f)

Draft202012Validator.check_schema(schema)

validator = Draft202012Validator(schema)
errors = sorted(
    validator.iter_errors(manifest),
    key=lambda error: list(error.absolute_path)
)

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        location = ".".join(str(x) for x in error.absolute_path)
        print(f"- {location or '<root>'}: {error.message}")
    raise SystemExit(1)

print("VALIDATION PASSED")
print("Theme manifest conforms to the Scrinium Theme Manifest schema.")
