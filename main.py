#!/usr/bin/env python3
"""Write the reusable one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. Resolves the output path relative to this script's location,
with an OUTPUT_DIR env override (defaults to /output) for local testing.
"""

import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] on [STACK] in one pass: "
    "no questions, no TODOs. STRICT TYPING (non-negotiable): "
    "`strict: true`; no `any`, no `@ts-ignore`/`@ts-expect-error`, no `!` "
    "assertions, no `as unknown as X`. Type every input/output/error; use "
    "`unknown` + narrowing and discriminated unions. ERRORS: every failure "
    "returns typed `Result<T,E>` or a named error; no empty `catch`, no "
    "swallowed promises; validate external input with a schema (zod) at the "
    "boundary. TESTS: unit tests for every public function + one happy- and "
    "one failure-path test per feature; all pass. VERIFY BEFORE SHIPPING: "
    "run `npm run typecheck && npm run lint && npm run test && npm run "
    "build` -- all four must exit 0. Then show proof: commands run, their "
    "pass output, and a 3-line summary (built/tested/untested). If any gate "
    "fails, fix and re-run the whole loop; never ship a failing gate. "
    "VARIANTS: [MINIMAL] skip tests for throwaways; [STRICT] full branch "
    "coverage, no `console.log` in prod code."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    path = output_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
