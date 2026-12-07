# NOTES
1. **Broke:** `min_years` took the *last* number (`"0-2 yrs"` -> 2), so 0-2 / 1-3 / "0 to 1 year" posts were dropped. Fixed: take the first (lowest) number.
2. **Broke:** `normalize_city` looked up aliases case-sensitively (`"Bangalore"`, `"Gurgaon"` missed). Fixed: lookup on `c.lower()`.
3. **Broke:** `dedupe` keyed on raw case-sensitive fields (`pune`/`PUNE`, `Delhi`/`New Delhi` = different). Fixed: key on lowercased company/title + `normalize_city`.
4. **Found, not in tests:** `fresher_feed` deduped *before* filtering, so a senior post with the same company+title+city (e.g. Kite Finance designer intern, Fresher vs 5+ years) hid the fresher one. Now filter first. Net: fresher feed 132 -> 176 posts.
5. **Found:** bare `pytest -q` could not import `jobfeed` (no rootdir on sys.path); added `pytest.ini` with `pythonpath = .`. Tests untouched.
6. **Added:** `search(jobs, city, role_contains, fresher_only)` + `app.py` (stdlib `http.server`, no deps): `GET /jobs?city=Pune&q=analyst[&fresher_only=false]`, JSON newest first. Extra tests in `tests/test_search.py`.
7. **Threw away:** Flask/FastAPI (no need for a dep), stripping `utm_` from URLs (dedupe key never used the URL), pagination, caching.
8. **Limits:** same company+title+city with different URLs is treated as one post (per the docstring), keeping the first seen, which may not be the newest. Titles like "Senior Software Engineer" tagged "Fresher" are kept: data says fresher, I did not second-guess it. "Remote" is treated as a city.
