
import json
from pathlib import Path
from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parent

schema_path = root / "schema" / "theme-tokens.schema.json"

token_files = [
    root / "packages" / "norse" / "themes" / "colored" / "tokens.json",
    root / "packages" / "norse" / "themes" / "monochrome" / "tokens.json",
]

with schema_path.open(encoding="utf-8") as f:
    schema = json.load(f)

Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)

failed = False

for token_file in token_files:
    print(f"\nChecking: {token_file.relative_to(root)}")

    with token_file.open(encoding="utf-8") as f:
        tokens = json.load(f)

    errors = sorted(
        validator.iter_errors(tokens),
        key=lambda error: list(error.absolute_path)
    )

    if errors:
        failed = True
        print("FAILED")
        for error in errors:
            location = ".".join(str(x) for x in error.absolute_path)
            print(f"- {location or '<root>'}: {error.message}")
    else:
        print("PASSED")

if failed:
    raise SystemExit(1)

print("\nALL TOKEN FILES VALIDATED SUCCESSFULLY.")
