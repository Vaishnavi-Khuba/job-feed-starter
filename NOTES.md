Fixed city aliases and duplicate matching to ignore case; duplicate identity remains company, title, and city.
Experience ranges now use their lowest value, so `0-2 yrs` and `1-3 years` qualify as fresher posts.
Added `search(jobs, city=None, role_contains=None, fresher_only=True)` with normalized city and title filtering.
Search results are sorted newest first using the data's ISO-formatted `posted_on` values.
Added `GET /jobs` with `city` and `q` query parameters using only Python's standard library.
Run from the project directory with `python -m jobfeed.api`; the API defaults to fresher-only results.
No framework dependency or frontend was added; the requested scope was the backend track.
