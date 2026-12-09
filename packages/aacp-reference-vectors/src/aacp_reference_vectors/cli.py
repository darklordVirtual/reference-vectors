# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import sys

from . import export, list_suites, verify


def main(argv: list[str] | None = None) -> int:
    a = sys.argv[1:] if argv is None else argv
    if a[:1] == ["list"]:
        print("\n".join(list_suites()))
    elif a[:1] == ["verify"]:
        verify()
        print("ok")
    elif a[:1] == ["export"] and len(a) == 2:
        export(a[1])
    else:
        print("usage: aacp-reference-vectors list|verify|export DIR", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
