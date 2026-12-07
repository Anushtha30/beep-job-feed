# job-feed-starter (practice repo for a hiring task)

# Job Feed (Beep hiring task, backend track)

A small Python job feed that cleans 325 fictional job posts into a fresher-only feed, with a search function and a JSON API.

**Live API:** `<your-render-url>/jobs?city=Pune&q=analyst`

## What I did

- **Fixed 3 bugs** in `jobfeed/feed.py` so all the original tests pass, without editing them:
  - `normalize_city` was case-sensitive, so "Bangalore" and "PUNE" skipped the alias map.
  - `min_years` used the last number, so "0-2 yrs" was read as 2. It now uses the first.
  - `dedupe` compared raw strings. It now ignores case and city aliases.
- **Added `search(jobs, city=None, role_contains=None, fresher_only=True)`**. It ignores case, understands city aliases (`bangalore` finds Bengaluru), and returns jobs newest first.
- **Added a Flask API** (`app.py`) that serves `search()`.
- **Added tests** for `search()` in `tests/test_search.py`.

See `NOTES.md` for what broke, what I threw away, and known limits.

## API

`GET /jobs`

| Param | Meaning | Default |
|---|---|---|
| `city` | City filter, case-insensitive, aliases supported | all cities |
| `q` | Text to look for in the job title, case-insensitive | no filter |
| `fresher_only` | `true` or `false` | `true` |

Response:

```json
{
  "count": 1,
  "jobs": [
    {
      "id": "J156",
      "title": "Data Analyst",
      "company": "Acme Labs",
      "city": "Pune",
      "experience": "0-2 yrs",
      "posted_on": "2026-11-13",
      "url": "https://jobs.example.com/156"
    }
  ]
}
```

Other routes: `GET /health` returns `{"status": "ok"}`, and `GET /` returns a short hint.

Examples:

```
/jobs?city=Pune&q=analyst
/jobs?city=bangalore
/jobs?fresher_only=false
```

## Run locally

```bash
pip install -r requirements.txt pytest
python -m pytest -q     # 9 tests should pass
python app.py           # http://127.0.0.1:5000
```

## Project layout

```
app.py              Flask API
jobfeed/feed.py     load, clean, filter and search logic
data/jobs.json      325 fictional job posts
tests/              original tests + search tests
NOTES.md            what broke / changed / threw away
```

## Known limits

- `dedupe` runs before the fresher filter and keys on company + title + city, so 12 fresher posts in this data are hidden by an earlier senior post with the same key. I kept the documented behaviour.
- No pagination, authentication or rate limiting.
- Data is loaded once at startup from `data/jobs.json`.

*Pehla Kadam is a fictional company made up for this task. All data is made up.*