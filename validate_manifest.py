"""Validate fictional manifest shape only; no real memory or device data."""
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA_PATH = Path(__file__).resolve().parent / "schema" / "brain-package-manifest.schema.json"

def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result

def reject_constant(value):
    raise ValueError(f"Invalid JSON number: {value}")

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_keys, parse_constant=reject_constant)

def validate_manifest(manifest):
    schema = read_json(SCHEMA_PATH)
    Draft202012Validator.check_schema(schema)
    return not list(Draft202012Validator(schema).iter_errors(manifest))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        valid = validate_manifest(read_json(args.manifest))
    except (OSError, ValueError):
        valid = False
    print(json.dumps({"valid": valid, "scope": "synthetic-manifest-shape-only"}))
    return 0 if valid else 1

if __name__ == "__main__":
    sys.exit(main())
