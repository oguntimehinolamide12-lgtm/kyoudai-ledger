# Kyoudai Ledger

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An append-only, hash-chained ledger from Kyoudai, stored in SQLite. Each entry's hash covers the previous hash, kind, actor, summary, payload, config hash, model and timestamp.

- commit-before-act: callers record an intent before running the action
- `append(kind, actor, summary, payload, ...)` adds a chained entry
- `verify()` recomputes the chain and returns `(ok, checked, broken_at, head_hash)`. Edits, reordering or payload changes break the chain at the sequence where it happened.
- HMAC key cutover with tolerance for legacy entries

`protocol.py` has the canonical encoding and hash helpers. Python 3.11+, standard library only. Extracted from Kyoudai.

## Quickstart

```python
from ledger import Ledger

ledger = Ledger("/path/to/ledger.db")
ledger.append("note", "tester", "hello", {"a": 1})
ok, checked, broken_at, head = ledger.verify()
assert ok and checked == 1
```

## Tests

```sh
python3 -m pytest tests -q
```

## How this was built

I build with AI coding agents. A model drafts code; I review the result, fix what is broken, run the tests, and decide what ships. The public history is squashed because the repo was extracted from Kyoudai after it was working.

## License

MIT. See [LICENSE](LICENSE).
