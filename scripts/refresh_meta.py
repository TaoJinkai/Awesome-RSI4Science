#!/usr/bin/env python3
"""Keep the metadata that changes after a paper is listed up to date.

    python scripts/refresh_meta.py venues     # report preprints that have since appeared at a venue
    python scripts/refresh_meta.py authors    # fill data/authors.yaml for papers that lack authors

`venues` only reports; a maintainer checks each suggestion and edits the `venue`
field in data/papers.yaml by hand, keeping the list's own style ("NeurIPS 2025",
"ICLR 2026 (oral)", "Nature 2026"). Sources: OpenReview (decisions of ICLR,
NeurIPS, ICML, COLM and their workshops), and Semantic Scholar with DBLP keys and
DOIs (journals and other conferences).

`authors` looks up the author list of every paper not yet in data/authors.yaml,
from arXiv for arXiv links and from Crossref for DOIs, and writes the file back.
The build uses it for papers/papers.bib and papers/papers.json. An `authors` field
on an entry in data/papers.yaml takes precedence.
"""
import argparse
import concurrent.futures
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "papers.yaml"
AUTHORS = ROOT / "data" / "authors.yaml"
UA = {"User-Agent": "awesome-list-metadata/1.0"}
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf)/([^\s?#]+?)(?:v\d+)?(?:\.pdf)?$")
DOI = re.compile(r"doi\.org/(10\.\S+)$")
PREPRINT = re.compile(r"^(arXiv|bioRxiv|medRxiv|ChemRxiv|Research Square|SSRN)")


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def fetch(url, data=None, tries=5):
    headers = dict(UA, **({"Content-Type": "application/json"} if data else {}))
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as ex:
            if ex.code in (429, 500, 502, 503, 504) and k < tries - 1:
                time.sleep(5 * (k + 1))
                continue
            raise


def key(e):
    return str(e["paper"]).rstrip("/")


def arxiv_id(e):
    m = ARXIV.search(str(e["paper"]))
    return m.group(1) if m else None


def nature_doi(url):
    m = re.search(r"nature\.com/articles/(s\d{5}-\d{3}-\d{5}-\w)", url)
    return "10.1038/" + m.group(1) if m else None


def doi_of(e):
    u = str(e["paper"])
    m = DOI.search(u)
    if m:
        return urllib.parse.unquote(m.group(1))
    m = re.search(r"nber\.org/papers/(w\d+)", u)
    if m:
        return "10.3386/" + m.group(1)
    return nature_doi(u)


# --------------------------------------------------------------------------- venues

def openreview_venues(title):
    url = "https://api2.openreview.net/notes/search?" + urllib.parse.urlencode(
        {"term": title, "type": "terms", "content": "all", "source": "forum", "limit": 10})
    out = []
    for n in json.loads(fetch(url)).get("notes", []):
        c = n.get("content", {})
        t = c.get("title", {}).get("value") if isinstance(c.get("title"), dict) else c.get("title")
        v = c.get("venue", {}).get("value") if isinstance(c.get("venue"), dict) else c.get("venue")
        if norm(t) != norm(title) or not v:
            continue
        if re.search(r"Submitted to|Submission|Under review|^arXiv|CoRR|Withdrawn|Rejected|Desk", v):
            continue
        out.append(v)
    return out


def s2_records(ids):
    fields = "title,venue,journal,year,externalIds,publicationTypes"
    out = {}
    for i in range(0, len(ids), 100):
        chunk = ids[i:i + 100]
        body = json.dumps({"ids": ["arXiv:" + x for x in chunk]}).encode()
        recs = json.loads(fetch("https://api.semanticscholar.org/graph/v1/paper/batch?fields=" + fields, body, tries=8))
        out.update({x: r for x, r in zip(chunk, recs) if r})
        time.sleep(3)
    return out


def s2_venue(r):
    ext = r.get("externalIds") or {}
    dblp, doi = ext.get("DBLP") or "", ext.get("DOI") or ""
    venue = (r.get("venue") or "").strip()
    if dblp.startswith("conf/"):
        return "%s %s (DBLP %s)" % (venue, r.get("year"), dblp)
    if doi and not doi.startswith(("10.48550", "10.2139", "10.1101", "10.26434", "10.21203")):
        return "%s (DOI %s)" % ((r.get("journal") or {}).get("name") or venue, doi)
    return None


def venues(args):
    entries = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    todo, seen = [], set()
    for e in entries:
        if PREPRINT.match(e["venue"]) and key(e) not in seen:
            seen.add(key(e))
            todo.append(e)
    ids = [arxiv_id(e) for e in todo if arxiv_id(e)]
    try:
        s2 = s2_records(ids)
    except Exception as ex:  # Semantic Scholar rate-limits shared IPs; OpenReview still runs
        print("Semantic Scholar unavailable: %s" % ex, file=sys.stderr)
        s2 = {}
    def check(e):
        found = []
        try:
            found += ["%s (OpenReview)" % v for v in openreview_venues(e["title"])]
        except Exception as ex:
            print("OpenReview failed for %s: %s" % (e["name"], ex), file=sys.stderr)
        r = s2.get(arxiv_id(e))
        if r and s2_venue(r):
            found.append(s2_venue(r) + " (Semantic Scholar)")
        time.sleep(args.pause)
        return found

    results = []
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        for n, found in enumerate(pool.map(check, todo), 1):
            results.append(found)
            if n % 25 == 0:
                print("checked %d of %d" % (n, len(todo)), file=sys.stderr, flush=True)
    rows = ["| %s | %s | %s |" % (e["name"], e["venue"], "<br>".join(dict.fromkeys(f)))
            for e, f in zip(todo, results) if f]
    report = ["## Preprints that may have appeared at a venue", "",
              "%d preprints checked; %d have a candidate venue. Check each before editing `venue` in data/papers.yaml." % (len(todo), len(rows)), "",
              "| Entry | Listed as | Found |", "|---|---|---|"] + rows
    text = "\n".join(report) + "\n"
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(text)


# --------------------------------------------------------------------------- authors

def arxiv_authors(ids):
    out = {}
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": ",".join(chunk), "max_results": len(chunk)})
        root = ET.fromstring(fetch(url))
        for entry in root.findall(ATOM + "entry"):
            aid = re.sub(r"v\d+$", "", entry.findtext(ATOM + "id").rsplit("/abs/", 1)[1])
            out[aid] = [re.sub(r"\s+", " ", a.findtext(ATOM + "name")).strip() for a in entry.findall(ATOM + "author")]
        time.sleep(3)
    return out


def crossref_authors(doi):
    msg = json.loads(fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    names = []
    for a in msg.get("author", []):
        if a.get("family"):
            names.append(("%s %s" % (a.get("given", ""), a["family"])).strip())
        elif a.get("name"):
            names.append(a["name"])
    return names


def authors(args):
    entries = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    have = yaml.safe_load(AUTHORS.read_text(encoding="utf-8")) if AUTHORS.exists() else {}
    have = have or {}
    todo = {key(e): e for e in entries if key(e) not in have and not e.get("authors")}
    ids = {arxiv_id(e): k for k, e in todo.items() if arxiv_id(e)}
    for aid, names in arxiv_authors(list(ids)).items():
        if aid in ids and names:
            have[ids[aid]] = names
    for k, e in todo.items():
        d = doi_of(e)
        if k in have or not d:
            continue
        try:
            names = crossref_authors(d)
        except Exception as ex:
            print("Crossref failed for %s: %s" % (e["name"], ex), file=sys.stderr)
            continue
        if names:
            have[k] = names
        time.sleep(1)
    missing = [e["name"] for k, e in todo.items() if k not in have]
    AUTHORS.write_text(
        "# Author lists, keyed by paper link. Written by scripts/refresh_meta.py authors;\n"
        "# used for papers/papers.bib and papers/papers.json. Edit by hand if a lookup is wrong.\n"
        + yaml.safe_dump(dict(sorted(have.items())), allow_unicode=True, sort_keys=False, width=1000),
        encoding="utf-8")
    print("%d papers with authors; %d still without (no arXiv or DOI link): %s"
          % (len(have), len(missing), ", ".join(missing)))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("venues")
    v.add_argument("--out", help="also write the report to this file")
    v.add_argument("--pause", type=float, default=0.5, help="seconds each worker waits between OpenReview queries")
    v.add_argument("--workers", type=int, default=4)
    sub.add_parser("authors")
    args = ap.parse_args()
    {"venues": venues, "authors": authors}[args.cmd](args)


if __name__ == "__main__":
    main()
