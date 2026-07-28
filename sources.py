# List of source sites to aggregate.
# For each: (Friendly Name, URL to check/scrape)
# The aggregator will try to auto-discover a real RSS/Atom feed for each
# URL first. If none is found, it falls back to lightweight scraping.
#
# If a source already has a known/working feed URL, put it directly in
# KNOWN_FEEDS below to skip discovery (faster + more reliable).

SOURCES = [
    ("Daily Mirror", "https://www.dailymirror.lk/"),
    ("Daily FT", "https://www.ft.lk/"),
    ("Daily News", "https://www.dailynews.lk/"),
    ("The Island", "https://island.lk/"),
    ("Ceylon Today", "https://ceylontoday.lk/"),
    ("The Morning", "https://www.themorning.lk/"),
    ("Sunday Observer", "https://www.sundayobserver.lk/"),
    ("Sunday Times", "https://www.sundaytimes.lk/"),
    ("Hiru News (English)", "https://www.hirunews.lk/english/"),
    ("Ada Derana", "https://www.adaderana.lk/"),
    ("Newswire.lk", "https://www.newswire.lk/"),
    ("News First (English)", "https://english.newsfirst.lk/"),
    ("EconomyNext", "https://economynext.com/"),
    ("Sri Lanka Mirror", "https://srilankamirror.com/"),
    ("Colombo Gazette", "https://colombogazette.com/"),
    ("Lanka News Web", "https://lankanewsweb.net/"),
    ("Asian Mirror", "https://asianmirror.lk/"),
    ("OnLanka", "https://www.onlanka.com/"),
    ("ColomboPage", "https://www.colombopage.com/"),
    ("Sri Lanka Guardian", "https://slguardian.org/"),
]

# Known-good direct feed URLs (skip auto-discovery for these — faster & reliable).
# The key must exactly match a name in SOURCES above.
# Fill in as you confirm ones that work. Example already confirmed:
KNOWN_FEEDS = {
    "Daily FT": "https://www.ft.lk/rss/top-story/26",
}
