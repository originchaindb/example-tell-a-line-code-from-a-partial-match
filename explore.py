"""Compare a ranked word search with the structured conditions in run.py."""
from originchain import Client
from run import TABLE, read_sample
import sys

term = " ".join(sys.argv[1:]) or "line"
with Client.from_env() as db:
    for row in read_sample():
        db.fts.index(TABLE, "body", row["id"], row["body"])
    hits = db.fts.search(TABLE, "body", term, mode="bm25", k=5).hits
    for hit in hits:
        rows = db.sql.run(f"SELECT * FROM {TABLE} WHERE id = $1", [hit.doc_id]).rows
        print(hit.doc_id, "score", round(hit.score, 4), rows)
    if not hits:
        print("No indexed words matched. Try another term.")
