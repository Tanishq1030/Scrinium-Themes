
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

VALIDATORS = [
    "validate_manifest.py",
    "validate_tokens.py",
    "validate_package.py",
]


def run_command(label, command):
    print(f"\n{'=' * 55}")
    print(label)
    print("=" * 55, flush=True)

    result = subprocess.run(
        command,
        cwd=ROOT,
        check=False
    )

    if result.returncode != 0:
        print(f"\nFAILED: {label}")
        return False

    print(f"\nPASSED: {label}")
    return True


def main():
    print("=" * 55)
    print("SCRINIUM THEMES — COMPLETE VALIDATION SUITE")
    print("=" * 55)

    # Stage 1: Validate manifest, tokens, and package integrity.
    for validator in VALIDATORS:
        validator_path = ROOT / validator

        if not validator_path.is_file():
            print(f"\nFAILED: Missing validator: {validator}")
            return 1

        success = run_command(
            f"STAGE 1 — {validator}",
            [sys.executable, str(validator_path)]
        )

        if not success:
            return 1

    # Stage 2: Run negative tests.
    tests_dir = ROOT / "tests"

    if not tests_dir.is_dir():
        print("\nFAILED: Missing tests directory.")
        return 1

    success = run_command(
        "STAGE 2 — NEGATIVE TEST SUITE",
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v",
        ]
    )

    if not success:
        return 1

    print("\n" + "=" * 55)
    print("ALL VALIDATION STAGES PASSED")
    print("=" * 55)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
