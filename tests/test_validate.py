import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from validate import load, validate

def test_seed_file_is_valid():
    rows = load(os.path.join(os.path.dirname(__file__), "..", "data", "seed_questions.jsonl"))
    assert validate(rows) == []

def test_review_fields_present():
    rows = load(os.path.join(os.path.dirname(__file__), "..", "data", "seed_questions.jsonl"))
    assert all(r["status"] == "reviewed_language_only" and r["reviewed_by"] for r in rows)

def test_detects_missing_language():
    rows = [{"id":"a","concept":"c","language":"en","question":"q","reference_points":["x"],"harm_if_wrong":"h","status":"s","reviewed_by":None}]
    assert any("lacks languages" in e for e in validate(rows))
