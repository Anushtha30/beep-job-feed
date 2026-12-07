# NOTES
**What broke:** (1) `normalize_city` was case-sensitive, so "Bangalore"/"PUNE" skipped the alias map. (2) `min_years` used the LAST number, so "0-2 yrs" became 2 and freshers vanished; it now uses the first. (3) `dedupe` compared raw strings, so case and "Bangalore" vs "Bengaluru" hid duplicates. Plain `pytest -q` also couldn't import `jobfeed` (added an empty root `conftest.py`).
**What I changed:** fixed the three functions above; added `search()` (works on raw or cleaned jobs, city aliases and case ignored, newest first), a Flask `GET /jobs?city=&q=&fresher_only=` in `app.py`, and `tests/test_search.py`. Existing tests untouched.
**Judgment call (not fixed):** `dedupe` runs before the fresher filter and keys on company+title+city (as documented). So a fresher post can be dropped if an earlier senior post shares that key (12 fresher posts in this data). Filtering first would keep them; I kept the documented behaviour.
**Threw away:** URL-based dedupe (not in the spec) and a frontend page (picked backend only).
**Not done:** pagination, input limits, auth. Deployment: <add your URL or say "not deployed">.
