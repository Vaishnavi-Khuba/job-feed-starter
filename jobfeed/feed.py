"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not isinstance(experience, str):
        return None
    e = experience.casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            str(j.get("company", "")).strip().casefold(),
            str(j.get("title", "")).strip().casefold(),
            normalize_city(str(j.get("city", ""))).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(str(job.get("city", ""))))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title, returning newest posts first."""
    cleaned = (
        fresher_feed(jobs)
        if fresher_only
        else [dict(job, city=normalize_city(job.get("city", ""))) for job in dedupe(jobs)]
    )
    target_city = normalize_city(city) if city and city.strip() else None
    target_role = (
        role_contains.strip().casefold()
        if role_contains and role_contains.strip()
        else None
    )

    matches = [
        job
        for job in cleaned
        if (
            target_city is None
            or job.get("city", "").casefold() == target_city.casefold()
        )
        and (
            target_role is None
            or target_role in str(job.get("title", "")).casefold()
        )
    ]
    return sorted(matches, key=lambda job: str(job.get("posted_on") or ""), reverse=True)
