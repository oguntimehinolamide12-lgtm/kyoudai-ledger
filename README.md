# Kyoudai Ledger

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

The hash-chained, tamper-evident ledger from Kyoudai: append-only SQLite entries where each row's hash covers the previous hash, kind, actor, summary, payload, config hash, model, and timestamp.

- **Commit-before-act**: callers record intents before executing them
- `append(kind, actor, summary, payload, ...)` → chained entry
- `verify()` recomputes the whole chain and returns `(ok, checked, broken_at, head_hash)` — tampering, reordering, or payload edits break the chain at the exact sequence
- HMAC key cutover with legacy tolerance (pre-normalization entries still verify over every other field)

`protocol.py` (canonical encoding + hashing helpers) is bundled. Stdlib only (sqlite3), Python ≥3.11. Extracted from Kyoudai.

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

## License

MIT — see [LICENSE](LICENSE).
