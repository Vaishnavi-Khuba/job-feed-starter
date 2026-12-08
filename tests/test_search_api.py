import json
import threading
from http.server import ThreadingHTTPServer
from urllib.request import urlopen

from jobfeed import api
from jobfeed.feed import search


def test_search_filters_freshers_and_sorts_newest_first():
    jobs = [
        {
            "title": "Data Analyst",
            "company": "Acme",
            "city": "PUNE",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-01",
        },
        {
            "title": "Senior Analyst",
            "company": "Beta",
            "city": "Pune",
            "experience": "3-5 years",
            "posted_on": "2026-11-30",
        },
        {
            "title": "Junior Analyst",
            "company": "Gamma",
            "city": "Pune",
            "experience": "1-3 years",
            "posted_on": "2026-11-10",
        },
    ]

    results = search(jobs, city="pune", role_contains="ANALYST")

    assert [job["title"] for job in results] == ["Junior Analyst", "Data Analyst"]


def test_search_can_include_non_fresher_jobs():
    jobs = [
        {
            "title": "Senior Analyst",
            "company": "Beta",
            "city": "Pune",
            "experience": "3-5 years",
            "posted_on": "2026-11-30",
        }
    ]

    assert search(jobs, fresher_only=False) == jobs


def test_jobs_endpoint_maps_city_and_q_to_search(tmp_path, monkeypatch):
    jobs_path = tmp_path / "jobs.json"
    jobs_path.write_text(
        json.dumps(
            [
                {
                    "title": "Data Analyst",
                    "company": "Acme",
                    "city": "PUNE",
                    "experience": "Fresher",
                    "posted_on": "2026-11-01",
                },
                {
                    "title": "Data Analyst",
                    "company": "Beta",
                    "city": "Mumbai",
                    "experience": "Fresher",
                    "posted_on": "2026-11-30",
                },
                {
                    "title": "Senior Analyst",
                    "company": "Gamma",
                    "city": "Pune",
                    "experience": "5+ years",
                    "posted_on": "2026-11-10",
                },
            ]
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(api, "JOBS_PATH", jobs_path)
    server = ThreadingHTTPServer(("127.0.0.1", 0), api.JobsHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    try:
        with urlopen(
            "http://127.0.0.1:{}/jobs?city=Pune&q=analyst".format(
                server.server_port
            )
        ) as response:
            results = json.load(response)
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

    assert [job["company"] for job in results] == ["Acme"]
