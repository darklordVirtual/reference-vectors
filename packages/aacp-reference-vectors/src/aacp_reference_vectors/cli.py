# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import sys

from . import export, list_suites, verify

USAGE = "usage: aacp-reference-vectors list|verify|export DIR"


def main(argv: list[str] | None = None) -> int:
    a = sys.argv[1:] if argv is None else argv
    if a[:1] in (["-h"], ["--help"], ["help"]):
        print(USAGE)
    elif a == ["list"]:
        print("\n".join(list_suites()))
    elif a == ["verify"]:
        try:
            verify()
        except (OSError, ValueError, KeyError) as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 1
        print("ok")
    elif a[:1] == ["export"] and len(a) == 2:
        try:
            export(a[1])
        except FileExistsError:
            print(f"aacp-reference-vectors: {a[1]} already exists; choose a new directory", file=sys.stderr)
            return 1
        except OSError as e:
            print(f"aacp-reference-vectors: cannot export to {a[1]}: {e.strerror or e}", file=sys.stderr)
            return 1
    else:
        print(USAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
