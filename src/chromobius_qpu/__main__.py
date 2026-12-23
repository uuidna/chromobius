"""JSON command line: python -m chromobius_qpu metadata | steane_correction [p] | repetition_code <p> [shots] [seed]."""

from __future__ import annotations

import json
import sys

from .adapter import quantumlib_metadata, repetition_code, steane_correction


def main(argv: list[str]) -> int:
    try:
        if argv[:1] == ["metadata"] and len(argv) == 1:
            result = quantumlib_metadata()
        elif argv[:1] == ["steane_correction"] and len(argv) <= 2:
            result = steane_correction(*map(float, argv[1:]))
        elif argv[:1] == ["repetition_code"] and 2 <= len(argv) <= 4:
            result = repetition_code(float(argv[1]), *map(int, argv[2:]))
        else:
            raise ValueError("usage: metadata | steane_correction [p] | repetition_code <p> [shots] [seed]")
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
