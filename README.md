# Meridian — Sri Lanka News Aggregator

Pulls headlines from 20 major Sri Lankan news sites, filters them down to
a specific set of topics/keywords, and publishes the result as both:

- a standard RSS feed (`feed.xml`), and
- a styled webpage (`index.html`) for browsing in a browser.

Everything refreshes automatically once a day via GitHub Actions.

## ⚠️ Read this first — the #1 way this setup breaks

**GitHub's web "drag and drop" uploader frequently drops the `.github`
folder** (because it starts with a dot). Without `.github/workflows/aggregate.yml`
actually present, nothing ever runs and `feed.xml` never gets created —
this is almost certainly why previous attempts didn't work.

**Most reliable method — use git from a terminal (recommended):**
```bash
git clone https://github.com/<you>/<repo-name>.git
cd <repo-name>
# copy all files from this folder into the cloned repo folder, then:
git add .
git commit -m "Initial setup"
git push
```
This preserves every file and folder exactly, no exceptions.

**If you must use the GitHub website:**
Don't drag-and-drop the whole folder. Instead, upload the plain files
first (`aggregate.py`, `sources.py`, `filters.py`, `requirements.txt`,
`index.html`, `.nojekyll`), then create the workflow file **separately**
using **Add file → Create new file**, and type this exact path into the
filename box (the slashes make GitHub auto-create the folders):
```
.github/workflows/aggregate.yml
```
Paste in the contents of `aggregate.yml` from this package, then commit.
Afterwards, go to your repo's file list and manually confirm you can
click into `.github` → `workflows` → see `aggregate.yml` sitting there.
If you can't see it, it didn't save — try again.

## How it works

For each source in `sources.py`, the script:
1. **Tries to auto-discover a real RSS/Atom feed** — checks the page's
   `<link rel="alternate">` tags, then tries common paths like `/feed/`,
   `/rss/`, `/rss.xml`, etc.
2. If found, pulls items from it directly (title, link, summary,
   published date — all accurate).
3. **If no feed exists**, falls back to lightweight scraping of
   headline-like links from the homepage.
4. Every item is checked against the keyword list in `filters.py` — only
   matches are kept. (Currently set to tea/rubber/plantation-industry
   terms — edit this file to track something else, or empty the list
   to keep everything.)
5. Everything is merged, sorted by date, and written to `feed.xml`.
6. `index.html` reads `feed.xml` live in the browser and displays it.

## Files in this package

| File | Purpose |
|---|---|
| `aggregate.py` | Main script |
| `sources.py` | The 20 source sites |
| `filters.py` | Keyword include/exclude list |
| `index.html` | Styled homepage |
| `requirements.txt` | Python dependencies |
| `.github/workflows/aggregate.yml` | Daily automation — **see warning above** |
| `.nojekyll` | Stops GitHub Pages from processing files through Jekyll |

## Setup — new repository, step by step

1. **Create a new GitHub repository** (public).
2. **Upload every file, preserving the `.github/workflows/` structure**
   — see the warning section above for the reliable way to do this.
3. **Settings → Actions → General → Workflow permissions** → "Read and
   write permissions" → Save.
4. **Settings → Pages** → Source: "Deploy from a branch" → `main` /
   `/ (root)` → Save.
5. **Actions tab** → confirm "Update aggregated RSS feed" is listed. If
   it's not listed, the workflow file isn't in place — go back to step 2.
6. Click into it → **Run workflow** → wait for a green checkmark.
7. Confirm `feed.xml` now appears in your repo's file list.
8. Visit `https://<your-username>.github.io/<repo-name>/`

## Running locally (optional, good for testing before relying on Actions)

```bash
pip install -r requirements.txt
python aggregate.py --out feed.xml --per-source 20 --workers 10
```
Add `--no-filter` to see everything unfiltered.

## Tuning

- **Topics tracked** → `INCLUDE_KEYWORDS` / `EXCLUDE_KEYWORDS` in `filters.py`
- **Sources** → `SOURCES` list in `sources.py`
- **Schedule** → `cron:` line in `.github/workflows/aggregate.yml`
- **Items pulled per source before filtering** → `--per-source` flag

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Actions tab says "Get started with GitHub Actions" | Workflow file missing/misplaced | Recheck `.github/workflows/aggregate.yml` exists on `main` |
| Page loads, stuck on "Reading the log…" | JS error (rare) or feed genuinely has 0 items | Check browser console (F12); check feed.xml directly |
| Page says "No entries match" | Feed loaded fine but has zero items | Keyword filter too narrow, or sources returned nothing — check Action logs |
| Visiting `.../feed.xml` gives 404 | File was never generated | Workflow hasn't run successfully yet — check Actions tab |
| Homepage shows README instead of styled page | `index.html` missing from repo root, or Pages hasn't rebuilt yet | Confirm file location; wait ~1-2 min after commit |

## Important notes

- **Not live-tested against every source** — some sites with JS-rendered
  content or anti-bot protection may return zero items via scraping.
  Run once, check the Action's log (it reports per-source status), and
  add confirmed feed URLs to `KNOWN_FEEDS` in `sources.py` as you find them.
- Respect each site's `robots.txt` and terms of use.
