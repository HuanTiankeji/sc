#!/usr/bin/env python3
"""sc.py - 简单的文本统计脚本：行数 / 词数 / 字符数。"""

from __future__ import annotations

import sys
from pathlib import Path


def stats(text: str) -> dict[str, int]:
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "chars": len(text),
    }


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        path = Path(argv[1])
        text = path.read_text(encoding="utf-8")
        name = str(path)
    else:
        text = sys.stdin.read()
        name = "<stdin>"

    result = stats(text)
    print(f"{name}: {result['lines']} 行, {result['words']} 词, {result['chars']} 字符")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
