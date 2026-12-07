"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

_DEFAULT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")


def load(path=None):
    # Default resolves from the repo, not the current directory, so it also works when deployed.
    with open(path or _DEFAULT_PATH) as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join(city.split()).lower()          # trim, collapse spaces, ignore case
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None        # FIRST number is the minimum ("0-2 yrs" -> 0)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case."""
    seen, out = set(), []
    for j in jobs:
        k = (
            " ".join(j["company"].split()).lower(),
            " ".join(j["title"].split()).lower(),
            normalize_city(j["city"]).lower(),   # so 'Bangalore' and 'bengaluru' collide too
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and return jobs newest first.

    Works on raw or already-cleaned jobs (cleaning is idempotent).
    city: matched after normalising, so 'bangalore' finds 'Bengaluru'.
    role_contains: case-insensitive substring of the job title.
    """
    results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if fresher_only:
        results = [j for j in results if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city)
        results = [j for j in results if j["city"] == want]
    if role_contains and role_contains.strip():
        needle = role_contains.strip().lower()
        results = [j for j in results if needle in j["title"].lower()]
    # newest first; id breaks ties so the order is stable
    return sorted(results, key=lambda j: (j["posted_on"], j["id"]), reverse=True)
