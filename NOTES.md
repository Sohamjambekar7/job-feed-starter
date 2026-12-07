# Notes

- **What broke:** `pytest -q` failed with `ModuleNotFoundError` without `.` on `sys.path`; in `jobfeed/feed.py`, `normalize_city` and `dedupe` were case-sensitive, and `min_years` took `nums[-1]` (the max) instead of the lowest number.
- **What changed:** Lowercased alias/dedupe keys and switched `min_years` to `min(...)` in `jobfeed/feed.py`, added `search()`, created FastAPI `GET /jobs` (sorted newest first, `/` redirects to `/jobs`) in `main.py`, and added `pytest.ini`.
- **What was thrown away / limits:** Avoided URL-based deduplication because tracking params (`?utm_source=feed`) and separate URLs for duplicate postings exist in `data/jobs.json`. Did not build the optional frontend track page or add unit tests for `search`/`main.py` (verified via `TestClient` and the 3 existing tests).
