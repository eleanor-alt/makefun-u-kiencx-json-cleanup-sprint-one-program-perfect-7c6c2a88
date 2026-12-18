"""Write the JSON cleanup Node.js program to /output/entry.txt.

The entry text is the source code of a Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps the
first record for each id, sorts the survivors by ascending numeric id,
and writes the resulting JSON array to stdout with every field intact.
"""

import os

ENTRY = """// JSON cleanup (Node 22, stdlib only): stdin JSON array in,
// stdout JSON array out. First record per id wins; sort by numeric id.
// Dedupe O(n); sort O(n log n).
const fs = require('node:fs');

const input = fs.readFileSync(0, 'utf8').trim();
const records = input ? JSON.parse(input) : [];
if (!Array.isArray(records)) throw new Error('expected a JSON array');

// One pass: Map keeps the first record per id; later duplicates drop.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric comparison (not subtraction/string order), so negatives
// and large safe integers order strictly by value.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Records pass through untouched: fields, nesting, order preserved.
process.stdout.write(JSON.stringify(cleaned));
"""


def validate(entry: str) -> None:
    """Fail loudly (not via assert, which -O strips) on a bad entry."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry length {len(entry)} out of range 1..1000")
    if not entry.endswith("\n"):
        raise ValueError("entry must end with a newline")


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
