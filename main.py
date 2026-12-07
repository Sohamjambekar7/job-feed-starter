from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from jobfeed.feed import dedupe, load, normalize_city, search

app = FastAPI()

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
JOBS = [dict(j, city=normalize_city(j["city"])) for j in dedupe(load(DATA_PATH))]


@app.get("/")
def root():
    return RedirectResponse(url="/jobs")


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = True,
):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return sorted(results, key=lambda j: j.get("posted_on", ""), reverse=True)
