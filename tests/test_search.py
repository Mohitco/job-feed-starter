from jobfeed.feed import load, search, fresher_feed

def job(i, title, city, exp, day, company="Acme Labs"):
    return {"id": i, "company": company, "title": title, "city": city, "experience": exp,
            "posted_on": f"2026-11-{day:02d}", "url": f"https://x/{i}"}

def test_search_filters_and_sorts_newest_first():
    jobs = [job(1, "Data Analyst", "PUNE", "0-2 yrs", 3), job(2, "Senior Analyst", "Pune", "5+ years", 9),
            job(3, "Business Analyst", "pune", "Fresher", 7), job(4, "Data Analyst", "Mumbai", "Fresher", 8)]
    assert [j["id"] for j in search(jobs, city="pune", role_contains="ANALYST")] == [3, 1]
    assert [j["id"] for j in search(jobs, city="Pune", fresher_only=False)] == [2, 3, 1]
    assert [j["id"] for j in search(jobs, city="bangalore")] == []

def test_senior_twin_does_not_hide_fresher_post():
    jobs = [job(1, "Designer", "Delhi", "5+ years", 1), job(2, "Designer", "New Delhi", "Fresher", 2)]
    assert [j["id"] for j in fresher_feed(jobs)] == [2]

def test_real_data_has_no_seniors_or_duplicates():
    feed = fresher_feed(load())
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in feed]
    assert len(keys) == len(set(keys)) and all(j["experience"] not in ("2+ years", "3-5 years", "5+ years") for j in feed)
