
import json
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
PACKAGE_ROOT = ROOT / "packages" / "norse"
MANIFEST_PATH = PACKAGE_ROOT / "manifest.json"

MAX_JSON_SIZE = 1024 * 1024  # 1 MiB


def fail(message):
    print(f"PACKAGE VALIDATION FAILED: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_json(path):
    try:
        if not path.is_file():
            fail(f"Missing file: {path}")

        if path.stat().st_size > MAX_JSON_SIZE:
            fail(f"JSON file exceeds 1 MiB limit: {path}")

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        fail(f"Invalid JSON in {path}: {error}")

    except (OSError, UnicodeError) as error:
        fail(f"Cannot read {path}: {error}")


def resolve_package_path(value, label):
    if not isinstance(value, str) or not value.strip():
        fail(f"{label} must be a non-empty relative path.")

    if "\\" in value or "\x00" in value:
        fail(f"{label} contains an invalid path: {value!r}")

    relative = PurePosixPath(value)

    if relative.is_absolute() or ".." in relative.parts:
        fail(f"{label} contains an unsafe path: {value}")

    if re.match(r"^[A-Za-z]:", value):
        fail(f"{label} contains a drive-qualified path: {value}")

    try:
        package_root = PACKAGE_ROOT.resolve(strict=True)
        target = (PACKAGE_ROOT / Path(*relative.parts)).resolve(strict=True)
        target.relative_to(package_root)

        if not target.is_file():
            fail(f"{label} is not a file: {value}")

        return target

    except FileNotFoundError:
        fail(f"{label} points to a missing file: {value}")

    except ValueError:
        fail(f"{label} escapes the package directory: {value}")

    except OSError as error:
        fail(f"Cannot resolve {label}: {error}")


def main():
    manifest = load_json(MANIFEST_PATH)

    if not isinstance(manifest, dict):
        fail("Manifest root must be a JSON object.")

    variants = manifest.get("variants")

    if not isinstance(variants, dict) or not variants:
        fail("Manifest must contain at least one variant.")

    default_variant = manifest.get("defaultVariant")

    if not isinstance(default_variant, str):
        fail("defaultVariant must be a string.")

    if default_variant not in variants:
        fail(f"Default variant '{default_variant}' is not defined.")

    checked_files = []

    for variant_id, variant in variants.items():
        if not isinstance(variant, dict):
            fail(f"Variant '{variant_id}' must be an object.")

        tokens_path = resolve_package_path(
            variant.get("tokens"),
            f"Variant '{variant_id}' tokens"
        )

        tokens = load_json(tokens_path)

        if not isinstance(tokens, dict):
            fail(f"Variant '{variant_id}' tokens must be a JSON object.")

        checked_files.append(tokens_path)

        for optional_field in ("styles", "preview"):
            value = variant.get(optional_field)

            if value is not None:
                target = resolve_package_path(
                    value,
                    f"Variant '{variant_id}' {optional_field}"
                )
                checked_files.append(target)

    renderer = manifest.get("renderer")

    if renderer is not None:
        if not isinstance(renderer, dict):
            fail("Renderer declaration must be an object.")

        renderer_id = renderer.get("id")

        if (
            not isinstance(renderer_id, str)
            or not re.fullmatch(
                r"[a-z][a-z0-9]*(?:[.-][a-z0-9]+)*",
                renderer_id
            )
        ):
            fail("Renderer ID has an invalid format.")

        print(f"Renderer requested: {renderer_id}")
        print("Note: actual renderer authorization belongs to Scrinium Core.")

    print("PACKAGE VALIDATION PASSED")
    print(f"Package: {manifest.get('name', PACKAGE_ROOT.name)}")
    print(f"Default variant: {default_variant}")
    print(f"Variants checked: {len(variants)}")

    for path in checked_files:
        print(f"  OK: {path.relative_to(ROOT)}")

    print("\nAll package references resolve successfully.")


if __name__ == "__main__":
    main()
