#!/usr/bin/env python3
"""Check every link in data/papers.yaml (and, for other links, data/orgs.yaml).

    python scripts/verify_links.py            # arXiv titles + HTTP status of all other links
    python scripts/verify_links.py --arxiv    # arXiv only (fast, no rate-limit trouble)

For arXiv links the title on arXiv is compared with the `title` field, and the
first-version month with the `date` field, so a wrong ID cannot slip in.
"""
import argparse
import difflib
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "awesome-list-link-checker/1.0"}
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/([^\s?#]+?)(?:v\d+)?(?:\.pdf)?$")


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def arxiv_meta(ids):
    out = {}
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"id_list": ",".join(chunk), "max_results": len(chunk)})
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            root = ET.fromstring(r.read())
        for entry in root.findall(ATOM + "entry"):
            aid = entry.find(ATOM + "id").text.rsplit("/abs/", 1)[-1]
            aid = re.sub(r"v\d+$", "", aid)
            title = " ".join(entry.find(ATOM + "title").text.split())
            out[aid] = (title, entry.find(ATOM + "published").text[:7])
        time.sleep(3)
    return out


def http_ok(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == "GET":
                return e.code
        except Exception as e:  # noqa: BLE001
            if method == "GET":
                return type(e).__name__
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arxiv", action="store_true", help="only check arXiv links")
    ap.add_argument("file", nargs="?", default=str(ROOT / "data" / "papers.yaml"), help="YAML file to check")
    args = ap.parse_args()
    entries = [e for e in yaml.safe_load(pathlib.Path(args.file).read_text(encoding="utf-8")) if isinstance(e, dict)]
    problems = 0

    ax = {}
    for e in entries:
        m = ARXIV_RE.search(str(e.get("paper", "")))
        if m:
            ax[m.group(1)] = e
    meta = arxiv_meta(sorted(ax))
    for aid, e in sorted(ax.items(), key=lambda kv: kv[1]["name"].lower()):
        if aid not in meta:
            print("MISSING  %-22s arXiv:%s not found" % (e["name"], aid))
            problems += 1
            continue
        title, first = meta[aid]
        ratio = difflib.SequenceMatcher(None, norm(title), norm(e["title"])).ratio()
        if ratio < 0.9:
            print("TITLE    %-22s arXiv:%s\n         yaml : %s\n         arXiv: %s" % (e["name"], aid, e["title"], title))
            problems += 1
        if first != str(e["date"]):
            print("DATE     %-22s arXiv:%s yaml %s, arXiv v1 %s" % (e["name"], aid, e["date"], first))
            problems += 1
    print("checked %d arXiv links" % len(ax))

    if not args.arxiv:
        urls = []
        for e in entries:
            for k in ("paper", "code"):
                u = e.get(k)
                if u and not ARXIV_RE.search(str(u)):
                    urls.append((e["name"], k, u))
        orgs = ROOT / "data" / "orgs.yaml"
        if args.file == str(ROOT / "data" / "papers.yaml") and orgs.exists():
            for o in yaml.safe_load(orgs.read_text(encoding="utf-8")) or []:
                urls.append((o["org"][:22], "home", o["home"]))
                urls += [(o["org"][:22], "link", l["url"]) for l in o.get("links") or []]
        for name, k, u in urls:
            status = http_ok(u)
            if status not in (200, 301, 302, 403, 429):  # 403/429: publishers that block or rate-limit bots
                print("HTTP     %-22s %s %s -> %s" % (name, k, u, status))
                problems += 1
        print("checked %d other links" % len(urls))

    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
