from auditor import audit
def test_audit_live_proofs():
    import json
    report = audit(json.load(open("entries.json")))
    assert report["all_ok"] and len(report["rows"]) == 2
