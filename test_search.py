from jobfeed.feed import load, search, fresher_feed, min_years, normalize_city


def test_search_sorted_newest_first():
    r = search(load())
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)


def test_search_city_and_role_case_insensitive():
    r = search(load(), city="pune", role_contains="ANALYST")
    assert r and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)


def test_search_city_alias():
    assert search(load(), city="Bangalore") == search(load(), city="Bengaluru")


def test_fresher_only_flag():
    assert len(search(load(), fresher_only=False)) > len(search(load()))
    assert all(min_years(j["experience"]) <= 1 for j in search(load()))


def test_search_matches_fresher_feed_when_no_filters():
    assert {j["id"] for j in search(load())} == {j["id"] for j in fresher_feed(load())}


def test_min_years_formats():
    assert min_years("0 to 1 year") == 0 and min_years("Freshers welcome") == 0 and min_years("2+ years") == 2
