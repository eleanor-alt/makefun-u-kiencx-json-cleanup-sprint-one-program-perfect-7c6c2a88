"""Write the JSON cleanup Node.js program to /output/entry.txt.

The entry text is the source code of a Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps the
first record for each id, sorts the survivors by ascending numeric id,
and writes the resulting JSON array to stdout with every field intact.
"""

import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
const fs = require('node:fs');

const input = fs.readFileSync(0, 'utf8').trim();
const records = input ? JSON.parse(input) : [];

// One pass: the Map retains the first record seen for each id;
// later duplicates, whatever their data, are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Explicit numeric comparison: negatives and large safe
// integers order by value, never as strings.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Records pass through untouched, so every field, nested
// value, and field order is preserved in the output.
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
