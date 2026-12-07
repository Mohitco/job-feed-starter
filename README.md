# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## API
`python app.py` (stdlib only, port from `$PORT`, default 8000) then `GET /jobs?city=Pune&q=analyst`. Optional `fresher_only=false`.
