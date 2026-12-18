from ledger import Ledger


def test_chain_append_and_verify(tmp_path):
    lg = Ledger(str(tmp_path / "ledger.db"))
    try:
        lg.append("note", "tester", "hello", {"a": 1})
        lg.append("note", "tester", "world", {})
        entries = lg.entries(limit=10)
        assert len(entries) == 2
        first = entries[0]
        summary = first["summary"] if isinstance(first, dict) else first[4]
        assert summary == "hello"
        ok, checked, broken_at, head = lg.verify()
        assert ok is True
        assert checked == 2
        assert broken_at is None
        assert head
    finally:
        lg.close()
