#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt."""

import os

FORMULA = """You are a senior TypeScript engineer. Build [APP] in one pass: stack [STACK], features [FEATURES]. No questions, no partial work — ship it complete.

HARD RULES (non-negotiable):
- strict mode on; no `any`, no `as` casts, no `@ts-ignore` / `@ts-expect-error`, no `// eslint-disable`.
- Every error handled: no silent catches, no empty catch blocks; every failure path returns a typed error.
- Unit tests for every public function: happy path, edge cases, failure cases. All green.
- Gate: `tsc --noEmit`, `eslint .`, and `npm test` must all pass, zero warnings.

VERIFY BEFORE DONE:
1. Re-read your full diff for type holes and unhandled errors.
2. Run the full gate; fix every failure; rerun until green.
3. Paste the gate output (tsc, lint, test counts) in your final message. Never claim done while any check fails.

VARIANTS: Minimal — smoke tests only, gate unchanged. Strict — add `exactOptionalPropertyTypes` and 100% branch coverage."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote {path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
