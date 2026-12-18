# makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/eleanor-alt/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/eleanor-alt/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

This entry is a single Node.js 22 program, using only the standard library, that cleans a JSON array of records: it keeps the first record for each `id`, drops every later duplicate, and sorts the survivors by ascending numeric `id`. The deduplication is one pass through the input with a `Map` keyed by `id` — a record is stored only when its id has not been seen, so the first occurrence always wins and no quadratic scanning ever happens. Sorting uses an explicit numeric comparison rather than subtraction or string ordering, so negative ids and large safe integers order by value.

Records are never rebuilt or filtered field by field: the objects parsed from stdin pass through untouched, which preserves every field, nested value, and field order exactly as parsed. The result is written to stdout as exactly the resulting JSON array, with no extra logging. An empty input array yields an empty output array.

## Run it

```sh
python3 main.py
node /output/entry.txt <<<'[{"id":3,"v":"c"},{"id":1,"v":"a"},{"id":3,"v":"dup"},{"id":-2,"v":"n"}]'
# [{"id":-2,"v":"n"},{"id":1,"v":"a"},{"id":3,"v":"c"}]
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mfztwn6d&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)</sub>
