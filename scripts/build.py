#!/usr/bin/env python3
"""Build the paper lists, venue pages, statistics and figures from data/papers.yaml
(and the organizations section from data/orgs.yaml).

    python scripts/build.py          # rewrite README.md, README_zh.md, papers/ and assets/*.svg
    python scripts/build.py --check  # exit 1 if any generated file is out of date (used in CI)

Only the regions between <!-- BEGIN:key --> and <!-- END:key --> markers in the
READMEs are generated. Everything else in the READMEs is hand-written prose.
"""
import argparse
import collections
import html
import json
import math
import pathlib
import re
import sys
import unicodedata

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "papers.yaml"
ORGS = ROOT / "data" / "orgs.yaml"
AUTHORS = ROOT / "data" / "authors.yaml"
READMES = {"en": ROOT / "README.md", "zh": ROOT / "README_zh.md"}
ASSETS = ROOT / "assets"
REPO = "TaoJinkai/Awesome-RSI4Science"

# --------------------------------------------------------------------------- schema

SYSTEM_SECTIONS = ["l1", "l2", "l3", "l4", "meta"]
SECTIONS = SYSTEM_SECTIONS + ["surveys", "precursors", "theory", "benchmarks", "risks"]
ORDERS = [0, 1, 2]
IMPROVES = ["Artifact", "Weights", "Memory", "Skills", "Code", "Prompt", "Verifier", "WorldModel"]
VERIFIERS = ["L1", "L2", "L3", "L4"]
LOOPS = ["open", "partial", "closed"]
DOMAINS = ["Math", "CS/ML", "Physics", "Chem", "Bio", "Materials", "Medicine", "Earth", "Finance", "Economics", "General"]
EVIDENCE = ["green", "yellow", "audit"]

# sub-sections of the longest sections, in display order: key, English, Chinese
THEMES = {
    "l2": [("math", "Mathematical discovery", "数学发现"),
           ("programs", "Program and algorithm search", "程序与算法搜索"),
           ("ml", "Machine-learning research", "机器学习研究"),
           ("science", "Natural sciences and data analysis", "自然科学与数据分析")],
    "benchmarks": [("rounds", "Improvement across rounds", "跨轮次的改进"),
                   ("science", "Scientific discovery", "科学发现"),
                   ("ml", "Machine learning and algorithms", "机器学习与算法")],
    "risks": [("hacking", "Reward hacking and evaluator gaming", "奖励作弊与评估器博弈"),
              ("claims", "Overstated gains and research integrity", "被高估的收益与科研诚信"),
              ("drift", "Drift in self-modifying systems", "自我修改系统的漂移"),
              ("control", "Sabotage, control and laboratory policies", "破坏、控制与实验室政策")],
}
LANDMARK = "★"

REQUIRED = {
    "system": ["name", "title", "date", "paper", "section", "order", "improves", "verifier",
               "loop", "domain", "evidence", "key_result"],
    "surveys": ["name", "title", "date", "paper", "section", "focus"],
    "precursors": ["name", "title", "date", "paper", "section", "why"],
    "benchmarks": ["name", "title", "date", "paper", "section", "measures", "verifier", "rounds"],
    "risks": ["name", "title", "date", "paper", "section", "key_result"],
    "theory": ["name", "title", "date", "paper", "section", "key_result"],
}

# table encodings: plain text and two glyphs, no emoji
EVIDENCE_MARK = {"green": "●", "yellow": "○", "audit": "?"}
# where in the paper the evidence for a rating is: "Table 2", "Fig. 3b; Table 1", "Extended Data Fig. 4"
EVIDENCE_AT = r"((Extended Data|Supplementary) )?(Fig\. \w+|Table \w+)|Sec\. \d[\w.]*|App\. \w+"
LOOP_WORD = {"en": {"open": "open", "partial": "partial", "closed": "closed"},
             "zh": {"open": "开环", "partial": "半闭环", "closed": "闭环"}}

T = {
    "en": {
        "date": "Date", "paper": "Paper", "order": "Order", "improves": "Improves",
        "verifier": "Verifier", "loop": "Loop", "domain": "Domain", "evidence": "Evidence",
        "focus": "Focus", "why": "Why it matters", "benchmark": "Benchmark", "measures": "Measures",
        "graded": "Graded by", "rounds": "Across rounds", "documents": "What it documents",
        "work": "Work", "yes": "yes", "no": "–", "code": "code", "project": "project", "blog": "blog",
        "order_n": "Order %d (%s)", "improves_is": "Improves: %s", "verifier_is": "Verifier: %s", "loop_is": "Loop: %s",
        "evidence_is": "Evidence %s", "graded_is": "Graded by %s", "rounds_is": "Across rounds: %s", "no_word": "no",
        "open_slot": "_No entries yet. Suggestions are welcome._",
    },
    "zh": {
        "date": "日期", "paper": "论文", "order": "阶", "improves": "改进对象",
        "verifier": "验证器", "loop": "闭环", "domain": "领域", "evidence": "证据",
        "focus": "主题", "why": "意义", "benchmark": "基准", "measures": "测量内容",
        "graded": "评判方式", "rounds": "跨轮次", "documents": "记录的问题",
        "work": "工作", "yes": "是", "no": "–", "code": "代码", "project": "主页", "blog": "博客",
        "order_n": "%d 阶（%s）", "improves_is": "改进：%s", "verifier_is": "验证器：%s", "loop_is": "%s",
        "evidence_is": "证据 %s", "graded_is": "评判：%s", "rounds_is": "跨轮次：%s", "no_word": "否",
        "open_slot": "_暂无条目，欢迎补充。_",
    },
}

DOMAIN_ZH = {"Math": "数学", "CS/ML": "CS/ML", "Physics": "物理", "Chem": "化学", "Bio": "生物",
             "Materials": "材料", "Medicine": "医学", "Earth": "地球", "Finance": "金融", "Economics": "经济学", "General": "通用"}
IMPROVES_ZH = {"Artifact": "产物", "Weights": "权重", "Memory": "记忆", "Skills": "技能/工具",
               "Code": "代码/框架", "Prompt": "提示/策略", "Verifier": "验证器", "WorldModel": "世界模型"}

# short verifier names, used in figures and the map table
VNAME = {"en": {"L1": "Proof", "L2": "Execution", "L3": "Experiment", "L4": "Judgment"},
         "zh": {"L1": "证明", "L2": "执行", "L3": "实验", "L4": "判断"}}
ONAME = {"en": {2: "improver", 1: "agent", 0: "artifact"},
         "zh": {2: "改进者", 1: "智能体", 0: "产物"}}


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def validate(entries):
    seen, venues = set(), {}
    for i, e in enumerate(entries):
        where = "entry #%d (%s)" % (i + 1, e.get("name", "?"))
        sec = e.get("section")
        if sec not in SECTIONS:
            fail("%s: section must be one of %s, got %r" % (where, SECTIONS, sec))
        kind = "system" if sec in SYSTEM_SECTIONS else sec
        for k in REQUIRED[kind]:
            if e.get(k) in (None, "", []):
                fail("%s: missing required key %r" % (where, k))
        if not re.fullmatch(r"\d{4}-\d{2}", str(e["date"])):
            fail("%s: date must be YYYY-MM, got %r" % (where, e["date"]))
        e["date"] = str(e["date"])
        key = (sec, str(e["paper"]).rstrip("/").lower())  # a paper may appear once per section
        if key in seen:
            fail("%s: duplicate paper link %s in section %s" % (where, e["paper"], sec))
        seen.add(key)
        for k in ("code", "project", "blog"):
            if e.get(k) and not re.match(r"https?://\S+$", str(e[k])):
                fail("%s: %s must be a URL, got %r" % (where, k, e[k]))
        if not e.get("venue"):
            fail("%s: missing required key 'venue' (e.g. \"arXiv\", \"ICML 2026\")" % where)
        first = venues.setdefault(str(e["paper"]).rstrip("/").lower(), e["venue"])
        if first != e["venue"]:
            fail("%s: venue %r differs from %r given for the same paper in another section" % (where, e["venue"], first))
        checks = [("improves", IMPROVES), ("verifier", VERIFIERS), ("domain", DOMAINS)]
        for field, allowed in checks:
            for v in as_list(e.get(field)):
                if v not in allowed:
                    fail("%s: %s value %r not in %s" % (where, field, v, allowed))
        keys = [k for k, _, _ in THEMES.get(sec, [])]
        if keys and e.get("theme") not in keys:
            fail("%s: section %s needs a theme, one of %s; got %r" % (where, sec, keys, e.get("theme")))
        if not keys and e.get("theme"):
            fail("%s: section %s has no themes; remove 'theme'" % (where, sec))
        if e.get("landmark") not in (None, True, False):
            fail("%s: landmark must be true or false" % where)
        if kind == "system":
            if e["order"] not in ORDERS:
                fail("%s: order must be 0, 1 or 2" % where)
            if e["loop"] not in LOOPS:
                fail("%s: loop must be one of %s" % (where, LOOPS))
            if e["evidence"] not in EVIDENCE:
                fail("%s: evidence must be one of %s" % (where, EVIDENCE))
        if e.get("evidence_at") is not None:
            for part in str(e["evidence_at"]).split("; "):
                if not re.fullmatch(EVIDENCE_AT, part):
                    fail("%s: evidence_at must look like \"Table 2\", \"Fig. 3b\", \"Sec. 4.2\", \"App. C\" "
                         "or \"Extended Data Fig. 4\", joined by \"; \"; got %r" % (where, e["evidence_at"]))
    return entries


# --------------------------------------------------------------------------- markdown


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def loc(e, key, lang):
    if lang == "zh" and e.get(key + "_zh"):
        return e[key + "_zh"]
    return e.get(key, "")


def plain(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


def sentence(s):
    """Text as a sentence: a full stop is added unless it already ends in one."""
    s = plain(s)
    if not s or s[-1] in ".。!?！？":
        return s
    return s + ("。" if re.search(r"[㐀-鿿]", s) else ".")


def headline(e):
    """The linked title, after the system's short name in bold.

    A title that begins with the name ("AlphaEvolve: A coding agent ...") is not
    repeated: the link carries only the rest of it.
    """
    title, name = plain(e["title"]), plain(e["name"])
    mark = LANDMARK + " " if e.get("landmark") else ""
    if e["section"] == "surveys":
        return "%s[%s](%s)" % (mark, title, e["paper"])
    if title.lower() == name.lower():
        return "%s[**%s**](%s)" % (mark, title, e["paper"])
    rest = re.match(re.escape(name) + r"\s*[:—–-]\s*(\S.*)$", title, re.I)
    return "%s**%s**: [%s](%s)" % (mark, name, rest.group(1) if rest else title, e["paper"])


def links(e, lang):
    return " · ".join("[%s](%s)" % (T[lang][k], e[k]) for k in ("code", "project", "blog") if e.get(k))


def item(e, lang, note, facts):
    """One list entry: title and links; a sentence on the result; small-print facts."""
    head = headline(e) + (" · " + links(e, lang) if links(e, lang) else "")
    parts = [head] + ([note] if note else []) + ["<sub>%s</sub>" % " · ".join(f for f in facts if f)]
    return "- " + "<br>\n  ".join(parts)


def tags(values, lang, zh_map=None):
    sep = "、" if lang == "zh" else ", "
    return sep.join((zh_map.get(v, v) if (lang == "zh" and zh_map) else v) for v in as_list(values))


def table(header, rows, align=None):
    sep = [{"c": ":-:", "l": "---"}[a] for a in align] if align else ["---"] * len(header)
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(sep) + "|"]
    for r in rows:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def by_date(entries):
    return sorted(entries, key=lambda e: (e["date"], e["name"].lower()), reverse=True)


def collapsible(title, content):
    """A collapsed group, with blank lines so GitHub renders its Markdown."""
    return "<details>\n<summary><strong>%s</strong></summary>\n\n%s\n\n</details>" % (
        html.escape(title), content)


def render_section(sec, entries, lang):
    """A section of the list, split into themes where it has them.

    Landmark papers come first in each group; the rest are newest first.
    """
    items = [e for e in entries if e["section"] == sec]
    if not items:
        return T[lang]["open_slot"]

    def group(es):
        es = by_date(es)
        return "\n".join(render_entry(sec, e, lang) for e in
                         [e for e in es if e.get("landmark")] + [e for e in es if not e.get("landmark")])

    if sec not in THEMES:
        return group(items)
    out = []
    for key, en, zh in THEMES[sec]:
        es = [e for e in items if e["theme"] == key]
        if es:
            out.append(collapsible(en if lang == "en" else zh, group(es)))
    return "\n\n".join(out)


def where_zh(s):
    """A locator in Chinese: "Fig. 3b; Table 1" -> "图 3b；表 1"."""
    for pat, rep in [(r"Extended Data Fig\. (\w+)", r"扩展数据图 \1"), (r"Extended Data Table (\w+)", r"扩展数据表 \1"),
                     (r"Supplementary Fig\. (\w+)", r"补充图 \1"), (r"Supplementary Table (\w+)", r"补充表 \1"),
                     (r"Fig\. (\w+)", r"图 \1"), (r"Table (\w+)", r"表 \1"), (r"Sec\. ([\w.]+)", r"第 \1 节"),
                     (r"App\. (\w+)", r"附录 \1")]:
        s = re.sub(pat, rep, s)
    return s.replace("; ", "；")


def evidence_mark(e, lang):
    mark = EVIDENCE_MARK[e["evidence"]]
    if not e.get("evidence_at"):
        return mark
    return "%s (%s)" % (mark, e["evidence_at"]) if lang == "en" else "%s（%s）" % (mark, where_zh(e["evidence_at"]))


def render_entry(sec, e, lang):
    """One entry: linked title, a sentence on the result, small-print facts."""
    t = T[lang]
    facts = [e["date"], plain(e["venue"])]
    if sec in SYSTEM_SECTIONS:
        note = sentence(loc(e, "key_result", lang))
        facts += [t["order_n"] % (e["order"], ONAME[lang][e["order"]]),
                  t["improves_is"] % tags(e["improves"], lang, IMPROVES_ZH)]
        if sec == "meta":
            facts.append(t["verifier_is"] % " ".join(as_list(e["verifier"])))
        facts += [t["loop_is"] % LOOP_WORD[lang][e["loop"]], tags(e["domain"], lang, DOMAIN_ZH),
                  t["evidence_is"] % evidence_mark(e, lang)]
    elif sec == "surveys":
        focus, gist = sentence(loc(e, "focus", lang)), sentence(loc(e, "key_result", lang))
        if focus:  # Chinese is not set in italics
            note = ("*%s* %s" if lang == "en" else "主题：%s%s") % (focus, gist)
        else:
            note = gist
    elif sec == "precursors":
        note = sentence(loc(e, "why", lang))
    elif sec == "benchmarks":
        note = sentence(loc(e, "measures", lang))
        facts += [t["graded_is"] % " ".join(as_list(e["verifier"])),
                  t["rounds_is"] % (t["yes"] if e.get("rounds") else t["no_word"])]
    elif sec in ("risks", "theory"):
        note = sentence(loc(e, "key_result", lang))
    else:
        raise ValueError(sec)
    return item(e, lang, note, facts)


EXAMPLE = ("l1", "AlphaProof")  # the entry shown under "Scope and annotation"


def render_example(entries, lang):
    e = [e for e in entries if (e["section"], e["name"]) == EXAMPLE]
    if not e:
        fail("the example entry %s is missing from %s" % (EXAMPLE, DATA.name))
    return render_entry(EXAMPLE[0], e[0], lang)


# --------------------------------------------------------------------------- organizations

ORG_GROUPS = [("labs", "Frontier AI laboratories", "前沿 AI 实验室"),
              ("companies", "Companies and start-ups", "企业与初创公司"),
              ("institutes", "Non-profits and research institutes", "非营利与研究机构"),
              ("public", "Public programs", "公共项目")]


def validate_orgs(orgs):
    groups = {g for g, _, _ in ORG_GROUPS}
    seen = set()
    for o in orgs:
        name = o.get("org", "?")
        for k in ("org", "group", "home", "summary", "summary_zh"):
            if not o.get(k):
                fail("orgs.yaml: %s is missing %r" % (name, k))
        if o["group"] not in groups:
            fail("orgs.yaml: %s has unknown group %r" % (name, o["group"]))
        if name.lower() in seen:
            fail("orgs.yaml: %s is listed twice" % name)
        seen.add(name.lower())
        for l in o.get("links") or []:
            if not (l.get("name") and l.get("url")):
                fail("orgs.yaml: %s has a link without name or url" % name)
    return orgs


def render_orgs(orgs, lang):
    """Organizations and programs, by group, in the order written in orgs.yaml."""
    out = []
    for g, en, zh in ORG_GROUPS:
        members = [o for o in orgs if o["group"] == g]
        if not members:
            continue
        lines = []
        for o in members:
            head = "**[%s](%s)**" % (plain(loc(o, "org", lang)), o["home"])
            text = sentence(loc(o, "summary", lang))
            line = "- " + head + ("：" if lang == "zh" else ". ") + text
            more = " · ".join("[%s](%s)" % (plain(loc(l, "name", lang)), l["url"]) for l in o.get("links") or [])
            if more:
                line += "<br>\n  <sub>%s</sub>" % more
            lines.append(line)
        content = "\n".join(lines)
        out.append(collapsible(en if lang == "en" else zh, content))
    return "\n\n".join(out)


# --------------------------------------------------------------------------- statistics


def systems(entries):
    return [e for e in entries if e["section"] in SYSTEM_SECTIONS]


def primary(e):
    return as_list(e["verifier"])[0]


def grid(entries):
    g = collections.defaultdict(list)
    for e in systems(entries):
        g[(e["order"], primary(e))].append(e)
    for k in g:  # within a cell: compounding evidence first, then newest
        g[k].sort(key=lambda e: e["date"], reverse=True)
        g[k].sort(key=lambda e: {"green": 0, "yellow": 1, "audit": 2}[e["evidence"]])
    return g


def render_map_table(entries, lang):
    g = grid(entries)
    if lang == "en":
        head = [""] + ["%s %s" % (v, VNAME[lang][v]) for v in VERIFIERS]
        row = lambda o: "Order %d (%s)" % (o, ONAME[lang][o])
    else:
        head = [""] + ["%s %s" % (v, VNAME[lang][v]) for v in VERIFIERS]
        row = lambda o: "%d 阶（%s）" % (o, ONAME[lang][o])
    rows = []
    for o in [2, 1, 0]:
        r = [row(o)]
        for v in VERIFIERS:
            items = g.get((o, v), [])
            if not items:
                r.append("–")
                continue
            names = ", ".join(esc(e["name"]) for e in items[:3]) + (", …" if len(items) > 3 else "")
            r.append("%d: %s" % (len(items), names))
        rows.append(r)
    return table(head, rows)


def render_stats(entries, lang):
    c = collections.Counter(e["section"] for e in entries)
    sy = systems(entries)
    v = dict(n=len(entries), s=len(sy), su=c["surveys"], b=c["benchmarks"], p=c["precursors"], t=c["theory"], r=c["risks"],
             g=sum(1 for e in sy if e["evidence"] == "green"), o2=sum(1 for e in sy if e["order"] == 2),
             l3=sum(1 for e in sy if primary(e) == "L3"))
    if lang == "en":
        return ("The list currently holds {n} entries: {s} annotated systems, {su} surveys and position papers, "
                "{b} benchmarks, {p} precursors, {t} works of theory, forecasting and measurement, and {r} reports of "
                "failure modes. Of the systems, {g} report gains "
                "that persist across rounds, {o2} modify their own improvement procedure (order 2), and {l3} are "
                "verified primarily by physical experiment.").format(**v)
    return ("目前共收录 {n} 条：已标注系统 {s} 个，综述与立场论文 {su} 篇，基准 {b} 个，前身工作 {p} 篇，"
            "理论、预测与测量 {t} 篇，失效模式报告 {r} 篇。系统中，{g} 个报告了跨轮次持续的提升，{o2} 个会修改自身的改进流程（2 阶），"
            "{l3} 个主要由物理实验验证。").format(**v)


def render_insights(entries, lang):
    sy = systems(entries)

    def n(order=None, rung=None, green=False):
        return sum(1 for e in sy
                   if (order is None or e["order"] == order)
                   and (rung is None or primary(e) == rung)
                   and (not green or e["evidence"] == "green"))

    def pct(rung):
        tot = n(rung=rung)
        return "%d%% (%d/%d)" % (round(100.0 * n(rung=rung, green=True) / tot), n(rung=rung, green=True), tot) if tot else "–"

    nv = sum(1 for e in sy if "Verifier" in as_list(e["improves"]))
    vals = dict(o2=n(order=2), o2l2=n(2, "L2"), o2l1=n(2, "L1"), o2l3=n(2, "L3"), o2l4=n(2, "L4"),
                l1=n(rung="L1"), l1o1=n(1, "L1"), l3=n(rung="L3"), l3o0=n(0, "L3"),
                l3up=n(1, "L3") + n(2, "L3"), g1=pct("L1"), g2=pct("L2"), g3=pct("L3"), g4=pct("L4"),
                nv=nv, n=len(sy))
    if lang == "en":
        lines = [
            "1. Most order-2 systems are evaluated in software. Of {o2}, {o2l2} rely primarily on execution, benchmarks or simulation (L2); the others are verified by proof ({o2l1}), experiment ({o2l3}) or judgment ({o2l4}).",
            "2. Self-training on verified output is standard among L1 systems: {l1o1} of {l1} retrain on their own verified proofs or programs (order 1).",
            "3. Most laboratory loops optimize samples rather than the system itself: {l3o0} of {l3} L3 systems update only the artifact, and {l3up} carry learned models or skills into later campaigns.",
            "4. The share of systems reporting persistent gains differs by verifier: L3 {g3}, L2 {g2}, L1 {g1}, L4 {g4}. The L1 figure partly reflects reporting practice, since many provers publish final scores without per-round results.",
            "5. Few systems update their own verifier ({nv} of {n}); we list verifier co-evolution as [open problem 1](#open-problems).",
        ]
    else:
        lines = [
            "1. 2 阶系统大多在软件环境中评估：{o2} 个中有 {o2l2} 个主要依靠执行、基准或仿真（L2），其余分别依靠证明（{o2l1} 个）、实验（{o2l3} 个）和判断（{o2l4} 个）。",
            "2. 在 L1 系统中，用自身通过验证的输出重新训练是普遍做法：{l1} 个中有 {l1o1} 个如此（1 阶）。",
            "3. 实验室循环大多优化样品，而不是系统本身：{l3} 个 L3 系统中有 {l3o0} 个只更新产物，{l3up} 个把学到的模型或技能带入后续实验。",
            "4. 报告跨轮次持续提升的比例因验证器而异：L3 {g3}，L2 {g2}，L1 {g1}，L4 {g4}。L1 偏低部分源于报告习惯：许多证明器只公布最终结果，不报告逐轮数据。",
            "5. 很少有系统更新自身的验证器（{n} 个中有 {nv} 个），因此我们把验证器的协同演化列为[开放问题 1](#开放问题)。",
        ]
    return "\n".join(l.format(**vals) for l in lines)


def render_badge(entries, lang):
    """Badges in the figure palette: warm grey labels, navy for the count."""
    style = "style=flat-square&labelColor=5E574D"
    label = "entries" if lang == "en" else "%E6%9D%A1%E7%9B%AE"
    anchor = "#contents" if lang == "en" else "#目录"
    return " ".join([
        "[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)",
        "[![Entries](https://img.shields.io/badge/%s-%d-2A4A6D?%s)](%s)" % (label, len(entries), style, anchor),
        "[![License: CC0](https://img.shields.io/badge/license-CC0-958C7E?%s)](LICENSE)" % style,
        "[![Last commit](https://img.shields.io/github/last-commit/%s?%s&color=958C7E)](https://github.com/%s/commits/main)"
        % (REPO, style, REPO),
    ])


# --------------------------------------------------------------------------- papers by venue
#
# papers/ files every paper once, by where it appeared: conferences and journals
# get one page each, divided by year; preprints are filed under papers/arxiv by the
# year of their first version and move to their venue once published.

PAPERS = ROOT / "papers"
CONFERENCES = [  # slug, display name, pattern; first match wins
    ("neurips", "NeurIPS", r"\bNeurIPS\b"), ("icml", "ICML", r"\bICML\b"), ("iclr", "ICLR", r"\bICLR\b"),
    ("colm", "COLM", r"\bCOLM\b"), ("acl", "ACL", r"(?<![A-Z])ACL\b"), ("emnlp", "EMNLP", r"\bEMNLP\b"),
    ("naacl", "NAACL", r"\bNAACL\b"), ("eacl", "EACL", r"\bEACL\b"), ("aacl", "AACL", r"\bAACL\b"),
    ("aaai", "AAAI", r"\bAAAI\b"), ("ijcai", "IJCAI", r"\bIJCAI\b"), ("kdd", "KDD", r"\bKDD\b"),
    ("aistats", "AISTATS", r"\bAISTATS\b"), ("uai", "UAI", r"\bUAI\b"), ("aamas", "AAMAS", r"\bAAMAS\b"),
    ("mlcb", "MLCB", r"\bMLCB\b"),
    ("cvpr", "CVPR", r"\bCVPR\b"), ("iccv", "ICCV", r"\bICCV\b"), ("eccv", "ECCV", r"\bECCV\b"),
    ("corl", "CoRL", r"\bCoRL\b"), ("icra", "ICRA", r"\bICRA\b"), ("rss", "RSS", r"\bRSS\b"),
    ("sigir", "SIGIR", r"\bSIGIR \d{4}"), ("itp", "ITP", r"\bITP\b"), ("ijcar", "IJCAR", r"\bIJCAR\b"),
    ("cade", "CADE", r"\bCADE\b"), ("cav", "CAV", r"\bCAV\b"), ("icaif", "ICAIF", r"\bICAIF\b"),
]
JOURNALS = [
    ("nature", "Nature", r"^Nature (19|20)\d\d$"), ("science", "Science", r"^Science\b"), ("cell", "Cell", r"^Cell\b"),
    ("pnas", "PNAS", r"^PNAS\b"), ("jacs", "JACS", r"^JACS\b"),
    ("nature-portfolio", "Nature Portfolio journals", r"^(Nature [A-Z]|npj )"), ("tmlr", "TMLR", r"^TMLR\b"),
    ("finance-economics", "Finance and economics journals",
     r"^(Journal of Finance|Journal of Financial|Review of Financial Studies|Review of Finance|Management Science|"
     r"Annual Review of Financial|Quantitative Finance|Mathematical Finance|American Economic Review|Econometrica|"
     r"Journal of Political Economy|Quarterly Journal of Economics|Review of Economic Studies|Journal of Economic Literature)\b"),
    ("other-journals", "Other journals", r"."),
]
PREPRINT = r"^(arXiv|bioRxiv|medRxiv|ChemRxiv|Preprints\.org|Research Square|SSRN|NBER|CEPR|Zenodo)"
REPORT = r"GitHub|[Rr]eport|framework|primer|blog"
SECTION_LINK = {
    "surveys": ("Surveys", "surveys-and-position-papers"), "l1": ("L1 Proof", "l1-formally-verified-loops"),
    "l2": ("L2 Execution", "l2-executable-and-simulated-loops"), "l3": ("L3 Experiment", "l3-laboratory-loops"),
    "l4": ("L4 Judgment", "l4-judgment-driven-research-agents"),
    "meta": ("Meta-level", "meta-level-improving-the-research-agent"), "precursors": ("Precursors", "precursors"),
    "theory": ("Theory and forecasts", "theory-forecasts-and-measurement"),
    "benchmarks": ("Benchmarks", "benchmarks"), "risks": ("Failure modes", "failure-modes-and-safety"),
}


def track_of(v, name):
    t = v.replace("Findings of", "Findings").replace(name, " ")
    t = re.sub(r"\b(19|20)\d{2}\b", " ", t).replace("D&B", "Datasets and Benchmarks")
    t = re.sub(r"\s+", " ", t.replace("E&D", "Evaluations and Datasets")).strip(" ,")
    if t.startswith("(") and t.endswith(")") and t.count("(") == 1:
        t = t[1:-1]
    return "" if t.lower() == "main" else t[:1].upper() + t[1:]


def journal_name(v):
    return re.sub(r"[\s,]*(\d+\(\d+\),?\s*)?(19|20)\d{2}.*$", "", v).strip()


def venue_info(e):
    """Where a paper is filed: (kind, slug, venue name, year, track or journal)."""
    v = e["venue"].strip()
    ym = re.search(r"\b(19|20)\d{2}\b", v)
    year = ym.group(0) if ym else e["date"][:4]
    m = re.match(PREPRINT, v)
    if m:
        return "preprint", "arxiv", m.group(1), e["date"][:4], track_of(v, m.group(1))
    for slug, name, pat in CONFERENCES:
        if re.search(pat, v):
            return "conference", slug, name, year, track_of(v, name)
    if re.search(REPORT, v):
        return "other", "other", "Reports and software", e["date"][:4], v
    for slug, name, pat in JOURNALS:
        if re.search(pat, v):
            return "journal", slug, name, year, journal_name(v) if slug in ("nature-portfolio", "finance-economics", "other-journals") else ""


def unique_papers(entries):
    """One record per paper; a paper listed in several sections keeps all of them."""
    groups = collections.OrderedDict()
    for e in entries:
        groups.setdefault(str(e["paper"]).rstrip("/").lower(), []).append(e)
    out = []
    for g in groups.values():
        p = dict(g[0])
        for k in ("code", "project", "blog"):
            p[k] = next((x.get(k) for x in g if x.get(k)), None)
        p["sections"] = [x["section"] for x in g]
        p["where"] = venue_info(p)
        out.append(p)
    return out


def listed(e, up):
    t = separate_topic(e)
    if t:
        return "[%s](%stopics/%s.md)" % (TOPIC_OF[t][1], up, TOPIC_OF[t][0])
    return ", ".join("[%s](%sREADME.md#%s)" % (SECTION_LINK[s][0], up, SECTION_LINK[s][1]) for s in e["sections"])


def papers_page(title, intro, up, groups, month=False):
    """groups: [(heading or None, [paper, ...])]. Each paper is one bullet: title and links,
    then a line of small print (month, server or track, where the main list discusses it)."""
    index = "../README.md" if up == "../../" else "README.md"
    lines = ["# %s" % title, "", "[All venues](%s) · [Main list](%sREADME.md)" % (index, up), "", intro, ""]
    for heading, items in groups:
        if heading:
            lines += ["## %s" % heading, ""]
        for p in items:
            kind, slug, name, year, note = p["where"]
            facts = [p["date"]] if month else []
            if kind == "preprint" and name != "arXiv":
                facts.append(name)
            facts.append(note)  # track or workshop; main-track papers carry no note
            facts.append("listed under " + listed(p, up))
            lines.append(item(p, "en", "", facts))
        lines.append("")
    return "\n".join(lines)


def render_papers(entries):
    """Returns {path: content} for every file under papers/."""
    ps = by_date(unique_papers(entries))
    out = {}
    buckets = collections.defaultdict(list)
    for p in ps:
        buckets[p["where"][:2]].append(p)
    count = lambda items: "%d paper%s" % (len(items), "" if len(items) == 1 else "s")
    years_of = lambda items: sorted({p["where"][3] for p in items}, reverse=True)

    venues = []  # (kind, slug, name, items)
    for kind, table_ in (("conference", CONFERENCES), ("journal", JOURNALS)):
        for slug, name, _ in table_:
            items = buckets.get((kind, slug), [])
            if not items:
                continue
            venues.append((kind, slug, name, items))
            ys = years_of(items)
            span = ys[-1] if len(ys) == 1 else "%s to %s" % (ys[-1], ys[0])
            if kind == "conference":
                intro = "%s in this list appeared at %s, %s. Newest first; workshop papers and other tracks are marked under the title." % (
                    count(items), name, span)
            else:
                intro = "%s in this list appeared in %s, %s. Newest first." % (
                    count(items), name if slug != "other-journals" else "other journals", span)
            groups = [(y, [p for p in items if p["where"][3] == y]) for y in ys]
            folder = "conferences" if kind == "conference" else "journals"
            out[PAPERS / folder / ("%s.md" % slug)] = papers_page(name, intro, "../../", groups)

    pre = buckets.get(("preprint", "arxiv"), [])
    pre_years = years_of(pre)
    for y in pre_years:
        items = [p for p in pre if p["where"][3] == y]
        intro = ("%s first released in %s that have not yet appeared at a conference or in a journal. Most are on "
                 "arXiv; other servers are named under the title. Newest first." % (count(items), y))
        out[PAPERS / "arxiv" / ("%s.md" % y)] = papers_page("Preprints, %s" % y, intro, "../../", [(None, items)], True)
    other = buckets.get(("other", "other"), [])
    if other:
        intro = "%s that are reports, software or blog posts rather than papers. Newest first." % count(other)
        out[PAPERS / "other.md"] = papers_page("Reports and software", intro, "../", [(None, other)], True)

    def by_year(items):
        c = collections.Counter(p["where"][3] for p in items)
        return " · ".join("%s: %d" % (y, c[y]) for y in sorted(c, reverse=True))

    n_pub = sum(len(items) for k, s, n, items in venues)
    lines = [
        "# Papers by venue", "",
        "[Main list](../README.md) · [中文](../README_zh.md)", "",
        "All %d papers in the list, each filed once by where it appeared. Workshop papers are filed under the host "
        "conference. Preprints are filed under arXiv by the year of their first version and move to their venue once "
        "published. Each entry links to the paper, and to its code, project page and blog post where these exist "
        "(%d, %d and %d papers), and back to the section of the main list that discusses it."
        % (len(ps), sum(1 for p in ps if p.get("code")), sum(1 for p in ps if p.get("project")),
           sum(1 for p in ps if p.get("blog"))),
        "",
        "本目录按发表的会议或期刊归档列表中的全部论文，每篇只出现一次；workshop 论文归入所属会议。预印本按首个版本的年份"
        "放在 arXiv 下，正式发表后移到对应会议或期刊。每条给出论文、代码、项目主页和博客链接，并链回主列表中的相应分区。", "",
        "The whole list is also available as [BibTeX](papers.bib) and [JSON](papers.json), with author lists. "
        "全部条目另有 [BibTeX](papers.bib) 和 [JSON](papers.json) 两种格式，附作者列表。", "",
    ]
    for kind, heading, folder in (("conference", "Conferences", "conferences"), ("journal", "Journals", "journals")):
        rows = [item_line("[%s](%s/%s.md)" % (n, folder, s), count(items), by_year(items))
                for k, s, n, items in venues if k == kind]
        if rows:
            lines += ["## %s" % heading, ""] + rows + [""]
    empty = [n for s, n, _ in CONFERENCES if not buckets.get(("conference", s))]
    if empty:
        lines += ["Also tracked, with no papers in the list yet: %s. Suggestions are welcome through "
                  "[issues](https://github.com/%s/issues/new?template=add-paper.yml)." % (", ".join(empty), REPO), ""]
    lines += ["## Preprints", ""] + [
        "- [%s](arxiv/%s.md) · %s" % (y, y, count([p for p in pre if p["where"][3] == y])) for y in pre_years] + [""]
    if other:
        lines += ["## Other", "", "- [Reports and software](other.md) · %d items" % len(other), ""]
    lines += ["<sub>%d published, %d preprints, %d other. Generated from [`data/papers.yaml`](../data/papers.yaml) "
              "by `scripts/build.py`; please edit the data file rather than these pages.</sub>"
              % (n_pub, len(pre), len(other)), ""]
    out[PAPERS / "README.md"] = "\n".join(lines)
    return {k: v if v.endswith("\n") else v + "\n" for k, v in out.items()}


def item_line(head, total, years):
    return "- %s · %s<br>\n  <sub>%s</sub>" % (head, total, years)


# --------------------------------------------------------------------------- exports
#
# papers/papers.bib and papers/papers.json carry every entry, finance and economics
# included. Author lists come from data/authors.yaml (filled by
# scripts/refresh_meta.py authors) or an entry's own `authors` field.

BOOKTITLE = {"neurips": "Advances in Neural Information Processing Systems", "icml": "International Conference on Machine Learning",
             "iclr": "International Conference on Learning Representations", "colm": "Conference on Language Modeling",
             "acl": "Annual Meeting of the Association for Computational Linguistics",
             "emnlp": "Conference on Empirical Methods in Natural Language Processing",
             "naacl": "Conference of the North American Chapter of the Association for Computational Linguistics",
             "aaai": "AAAI Conference on Artificial Intelligence", "ijcai": "International Joint Conference on Artificial Intelligence",
             "kdd": "ACM SIGKDD Conference on Knowledge Discovery and Data Mining"}
STOPWORDS = {"a", "an", "the", "on", "of", "for", "to", "toward", "towards", "in", "and", "is", "are", "can", "do", "does", "how", "what", "when", "why"}


def authors_of(e, table):
    a = e.get("authors") or table.get(str(e["paper"]).rstrip("/"))
    if a:
        return [a] if isinstance(a, str) else list(a)
    m = re.match(r"^(.+?) (?:et al\. )?(?:19|20)\d\d[a-z]?$", plain(e["name"]))
    if not m:
        return []
    # taken from the entry's short name ("Davidson & Houlden 2025", "OpenAI 2026"): kept whole in braces
    names = ["{%s}" % x.strip() for x in m.group(1).split("&")]
    return names + (["others"] if " et al. " in e["name"] else [])


def ascii_word(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]", "", s).lower()


def bib_key(e, authors, year, used):
    first = authors[0].strip("{}") if authors and authors[0] != "others" else plain(e["name"])
    base = ascii_word(first.split()[-1] if authors else first.split()[0]) or "anon"
    word = next((ascii_word(w) for w in re.split(r"[\s:\-–—/]+", plain(e["title"])) if ascii_word(w) and ascii_word(w) not in STOPWORDS), "")
    key = "%s%s%s" % (base, year, word)
    k, n = key, 0
    while k in used:
        n += 1
        k = key + "abcdefghijklmnopqrstuvwxyz"[n - 1] if n <= 26 else "%s%d" % (key, n)
    used.add(k)
    return k


def bib_value(s):
    s = plain(s)
    for c in "&%$#_":
        s = s.replace(c, "\\" + c)
    return s


def bib_entry(p, table, used):
    kind, slug, name, year, track = p["where"]
    authors = authors_of(p, table)
    key = bib_key(p, authors, year, used)
    fields = [("title", "{%s}" % bib_value(p["title"]))]
    if authors:
        fields.append(("author", " and ".join(map(bib_value, authors))))
    v = plain(p["venue"])
    arx = re.search(r"arxiv\.org/abs/([^\s?#]+?)(?:v\d+)?$", str(p["paper"]))
    doi = re.search(r"doi\.org/(10\.\S+)$", str(p["paper"]))
    if kind == "conference":
        etype = "inproceedings"
        book = BOOKTITLE.get(slug) if not track else None
        fields.append(("booktitle", bib_value(book or v)))
    elif kind == "journal" and not re.search(r"[Tt]hesis", v):
        etype = "article"
        fields.append(("journal", bib_value(journal_name(v))))
    else:
        etype = "misc"
        if not (arx and v.startswith("arXiv")):
            fields.append(("howpublished", bib_value(v)))
    fields.append(("year", year))
    if arx:
        fields += [("eprint", arx.group(1)), ("archiveprefix", "arXiv")]
    if doi:
        fields.append(("doi", doi.group(1)))
    fields.append(("url", str(p["paper"])))
    return "@%s{%s,\n%s\n}" % (etype, key, ",\n".join("  %s = {%s}" % (k, x) for k, x in fields))


def render_exports(entries):
    table = yaml.safe_load(AUTHORS.read_text(encoding="utf-8")) if AUTHORS.exists() else {}
    table = table or {}
    used = set()
    bib = ["% Awesome RSI for Science: every paper in the list, one entry each.",
           "% Generated from data/papers.yaml by scripts/build.py; please edit the data file, not this one.", ""]
    for p in sorted(unique_papers(entries), key=lambda p: (p["date"], p["name"].lower())):
        bib += [bib_entry(p, table, used), ""]
    records = []
    for e in entries:
        r = {k: v for k, v in e.items() if v is not None}
        r["authors"] = [a.strip("{}") for a in authors_of(e, table)]
        r["main_list"] = in_main_list(e)
        records.append(r)
    return {PAPERS / "papers.bib": "\n".join(bib),
            PAPERS / "papers.json": json.dumps(records, ensure_ascii=False, indent=1) + "\n"}


# --------------------------------------------------------------------------- topics
# topics/ regroups the list by domain, one page per domain in English and Chinese.

TOPICS = ROOT / "topics"
TOPIC_PAGES = [  # slug, domain value, English title, Chinese title
    ("math", "Math", "Mathematics", "数学"),
    ("cs-ml", "CS/ML", "Computer science and machine learning", "计算机科学与机器学习"),
    ("physics", "Physics", "Physics", "物理"),
    ("chemistry", "Chem", "Chemistry", "化学"),
    ("biology", "Bio", "Biology", "生物"),
    ("materials", "Materials", "Materials", "材料"),
    ("medicine", "Medicine", "Medicine", "医学"),
    ("earth", "Earth", "Earth sciences", "地球科学"),
    ("finance", "Finance", "Finance", "金融"),
    ("economics", "Economics", "Economics", "经济学"),
]
TOPIC_OF = {d: (slug, en, zh) for slug, d, en, zh in TOPIC_PAGES}
# Domains outside the main list's scope (the natural sciences and mathematics). Their entries
# live only on their topic page and are left out of the main list, its counts and its figures.
SEPARATE = ["Finance", "Economics"]
SECTION_TITLE = {
    "l1": ("L1: Formally verified loops", "L1：形式化验证循环"),
    "l2": ("L2: Executable and simulated loops", "L2：可执行与仿真循环"),
    "l3": ("L3: Laboratory loops", "L3：实验室循环"),
    "l4": ("L4: Judgment-driven research agents", "L4：以判断驱动的科研智能体"),
    "meta": ("Meta-level: improving the research agent", "元层面：改进科研智能体本身"),
    "benchmarks": ("Benchmarks", "基准"),
    "risks": ("Failure modes and safety", "失效模式与安全"),
    "theory": ("Theory, forecasts and measurement", "理论、预测与测量"),
    "surveys": ("Surveys and position papers", "综述与立场论文"),
    "precursors": ("Precursors", "前身工作"),
}
TOPIC_SECTIONS = SYSTEM_SECTIONS + ["benchmarks", "risks", "theory", "surveys", "precursors"]
# Venues of the finance field, shown on its page with the number of entries from each.
FIELD_VENUES = {"Finance": [
    ("Finance journals", "金融学期刊", [
        ("Journal of Finance", r"^Journal of Finance\b"), ("Journal of Financial Economics", r"^Journal of Financial Economics\b"),
        ("Review of Financial Studies", r"^Review of Financial Studies\b"),
        ("Journal of Financial and Quantitative Analysis", r"^Journal of Financial and Quantitative Analysis\b"),
        ("Review of Finance", r"^Review of Finance\b"), ("Management Science", r"^Management Science\b"),
        ("Annual Review of Financial Economics", r"^Annual Review of Financial Economics\b")]),
    ("Economics journals", "经济学期刊", [
        ("American Economic Review", r"^American Economic Review\b"), ("Econometrica", r"^Econometrica\b"),
        ("Journal of Political Economy", r"^Journal of Political Economy\b"),
        ("Quarterly Journal of Economics", r"^Quarterly Journal of Economics\b"),
        ("Review of Economic Studies", r"^Review of Economic Studies\b"),
        ("Journal of Economic Literature", r"^Journal of Economic Literature\b")]),
    ("Conferences", "会议", [
        ("ACM ICAIF", r"\bICAIF\b"), ("KDD", r"\bKDD\b"), ("AAAI", r"\bAAAI\b"), ("NeurIPS", r"\bNeurIPS\b"),
        ("ICML", r"\bICML\b"), ("ICLR", r"\bICLR\b"), ("ACL, EMNLP and NAACL", r"\b(ACL|EMNLP|NAACL)\b")]),
    ("Working papers", "工作论文", [("NBER", r"^NBER\b"), ("SSRN", r"^SSRN\b"), ("CEPR", r"^CEPR\b")]),
]}
FIELD_VENUES["Economics"] = [g for g in FIELD_VENUES["Finance"] if g[0] in ("Economics journals", "Working papers")]
TOPIC_TEXT = {
    "en": {"all": "All topics", "main": "Main list", "other": "中文", "venues": "Venues",
           "venues_intro": "The field's main venues. The number after a venue counts entries on this page that appeared there.",
           "science": "%d entries in the [main list](../README.md) are tagged %s. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.",
           "separate": {"Finance": "Finance lies outside the main list's scope, the natural sciences and mathematics, so its %d entries are kept on this page and are not counted in the main list or its figures. They are annotated in the same way. Backtests on historical market data count as execution (L2). Most reported gains come from a later window of the same market, and several entries under failure modes show how much of that can be leakage or search; they are best read alongside the systems.",
                        "Economics": "Economics lies outside the main list's scope, the natural sciences and mathematics, so its %d entries are kept on this page and are not counted in the main list or its figures. They are annotated in the same way. Most concern empirical research carried out or checked by AI, where a round is judged by a regression, a replication package or a reviewer."}},
    "zh": {"all": "全部主题", "main": "主列表", "other": "English", "venues": "发表渠道",
           "venues_intro": "该领域主要的发表渠道。名称后的数字是本页条目中发表于该处的篇数。",
           "science": "[主列表](../../README_zh.md)中有 %d 条标注为%s。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。",
           "separate": {"Finance": "金融不在主列表的收录范围（自然科学与数学）之内，因此这 %d 条单独放在本页，不计入主列表的条目数和图。标注方式与主列表相同，在历史行情上回测算作执行类验证（L2）。多数系统报告的提升来自同一市场较晚时段的回测，失效模式部分的几篇表明，其中不少可能来自信息泄漏或反复搜索，宜与系统部分对照阅读。",
                        "Economics": "经济学不在主列表的收录范围（自然科学与数学）之内，因此这 %d 条单独放在本页，不计入主列表的条目数和图。标注方式与主列表相同。这里多数条目讨论由 AI 执行或检查的实证研究，每一轮的裁定依据是回归结果、复现材料或评审意见。"}},
}


def separate_topic(e):
    return next((d for d in as_list(e.get("domain")) if d in SEPARATE), None)


def in_main_list(e):
    return separate_topic(e) is None


def topic_entries(entries, domain):
    pool = entries if domain in SEPARATE else [e for e in entries if in_main_list(e)]
    return [e for e in pool if domain in as_list(e.get("domain"))]


def topic_page(entries, slug, domain, lang):
    """One domain's page: English at topics/<slug>.md, Chinese at topics/zh/<slug>.md."""
    t, (_, en, zh) = TOPIC_TEXT[lang], TOPIC_OF[domain]
    title = en if lang == "en" else zh
    if lang == "en":
        nav = "[All topics](README.md) · [Main list](../README.md) · [中文](zh/%s.md)" % slug
    else:
        nav = "[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../%s.md)" % slug
    intro = t["separate"][domain] % len(entries) if domain in SEPARATE else t["science"] % (len(entries), title)
    lines = ["# %s" % title, "", nav, "", intro, ""]
    for sec in TOPIC_SECTIONS:
        es = by_date([e for e in entries if e["section"] == sec])
        if es:
            es = [e for e in es if e.get("landmark")] + [e for e in es if not e.get("landmark")]
            lines += ["## %s" % SECTION_TITLE[sec][0 if lang == "en" else 1], ""]
            lines += [render_entry(sec, e, lang) for e in es] + [""]
    if domain in FIELD_VENUES:
        lines += ["## %s" % t["venues"], "", t["venues_intro"], ""]
        for g_en, g_zh, vs in FIELD_VENUES[domain]:
            names = []
            for name, pat in vs:
                n = sum(1 for e in entries if re.search(pat, e["venue"]))
                names.append("%s (%d)" % (name, n) if n else name)
            lines.append("- **%s**: %s" % (g_en if lang == "en" else g_zh, ", ".join(names)))
        lines.append("")
    return "\n".join(lines)


def render_topics(entries):
    """Returns {path: content} for every file under topics/."""
    out, rows = {}, {"en": [], "zh": []}
    for slug, domain, en, zh in TOPIC_PAGES:
        es = topic_entries(entries, domain)
        if not es:
            continue
        out[TOPICS / ("%s.md" % slug)] = topic_page(es, slug, domain, "en")
        out[TOPICS / "zh" / ("%s.md" % slug)] = topic_page(es, slug, domain, "zh")
        apart = domain in SEPARATE
        rows["en"].append("- [%s](%s.md) · %d entries%s" % (en, slug, len(es), " · kept out of the main list" if apart else ""))
        rows["zh"].append("- [%s](%s.md) · %d 条%s" % (zh, slug, len(es), " · 不在主列表之内" if apart else ""))
    foot = "<sub>%s [`data/papers.yaml`](%sdata/papers.yaml) %s `scripts/build.py`%s</sub>"
    out[TOPICS / "README.md"] = "\n".join([
        "# Topics", "", "[Main list](../README.md) · [中文](zh/README.md) · [Papers by venue](../papers/README.md)", "",
        "The main list is organized by what verifies each round. These pages regroup its entries by domain, so that a reader "
        "from one field can find the systems that work on its problems. Finance and economics have pages of their own and are not part of the main list.", "",
    ] + rows["en"] + ["", foot % ("Generated from", "../", "by", "; please edit the data file rather than these pages."), ""])
    out[TOPICS / "zh" / "README.md"] = "\n".join([
        "# 按领域浏览", "", "[主列表](../../README_zh.md) · [English](../README.md) · [按会议与期刊浏览论文](../../papers/README.md)", "",
        "主列表按每一轮由什么验证来组织，这里按领域重新归类，方便各领域的读者找到与本领域问题相关的系统。金融和经济学各自单独成页，不在主列表之内。", "",
    ] + rows["zh"] + ["", foot % ("由", "../../", "经", " 生成，请修改数据文件，不要直接编辑这些页面。"), ""])
    return out


# --------------------------------------------------------------------------- figures
#
# The figures are printed plates: a hairline frame, a Didone serif
# (Bodoni Moda) for names and numerals, widely spaced geometric capitals (Jost)
# for labels, and Noto Serif SC for Chinese. Text is shaped with HarfBuzz and
# written as glyph outlines, so the SVGs need no fonts and render identically
# everywhere. The background is transparent, so each plate sits on GitHub's own
# light or dark page; the light and dark inks are separate, each palette checked
# for colour-vision deficiency against its page colour. Colour is reserved for the
# verifier class, and every coloured mark carries a text label. Fonts: scripts/fonts (SIL OFL 1.1, see subset_fonts.py).

FONT_DIR = ROOT / "scripts" / "fonts"
FACES = {  # style: font file, variation settings
    "serif": ("BodoniModa.ttf", {"wght": 400, "opsz": 14}),
    "italic": ("BodoniModa-Italic.ttf", {"wght": 400, "opsz": 14}),
    "letter": ("BodoniModa-Italic.ttf", {"wght": 400, "opsz": 28}),
    "caps": ("Jost.ttf", {"wght": 400}),
    "figs": ("Jost.ttf", {"wght": 360}),  # data numerals: Bodoni's 1 reads as l at small sizes
    "song": ("NotoSerifSC.ttf", {"wght": 400}),
}
FALLBACK = {"serif": 0.92, "italic": 0.92, "letter": 0.92, "caps": 1.2, "figs": 1.0}  # size of Chinese set within a Latin style

PAL = {  # sand: artifact, agent, improver; v: navy, petrol, ochre, sienna
    "light": {"ink": "#1D1A16", "ink2": "#5E574D", "ink3": "#958C7E", "rule": "#A39A8C", "hair": "#E2DBCF",
              "sand": ["#EDE6DA", "#E2D7C4", "#CFBEA1"],
              "v": {"L1": "#2A4A6D", "L2": "#408480", "L3": "#BF8E3C", "L4": "#A3472A"}},
    "dark": {"ink": "#E6E0D4", "ink2": "#A9A193", "ink3": "#7C7568", "rule": "#575249", "hair": "#2A2925",
             "sand": ["#1B1A17", "#29251F", "#3C3429"],
             "v": {"L1": "#5A7BAD", "L2": "#62B5A6", "L3": "#D9AC5C", "L4": "#D2694A"}},
}
TRACK = 0.34  # letter-spacing of capitals, in em
PLATE_RIGHT = {"en": "RECURSIVE SELF-IMPROVEMENT", "zh": "递归自我改进"}

_FONTS = {}


def hb_font(style):
    if style not in _FONTS:
        try:
            import uharfbuzz as hb
        except ImportError:
            fail("drawing the figures needs uharfbuzz: pip install -r requirements.txt")
        fn, var = FACES[style]
        face = hb.Face(hb.Blob.from_file_path(str(FONT_DIR / fn)))
        font = hb.Font(face)
        font.set_variations(var)
        _FONTS[style] = (hb, face.upem, font)
    return _FONTS[style]


def x(s):
    return html.escape(str(s), quote=True)


class PathPen:
    """Collects a glyph outline as SVG path data in whole font units."""

    def __init__(self):
        self.d = []

    @staticmethod
    def _pt(*pts):
        return " ".join("%d %d" % (round(px), round(py)) for px, py in pts)

    def moveTo(self, p):
        self.d.append("M" + self._pt(p))

    def lineTo(self, p):
        self.d.append("L" + self._pt(p))

    def qCurveTo(self, *pts):
        offs, end = pts[:-1], pts[-1]
        if not offs:
            return self.lineTo(end)
        for a, b in zip(offs, offs[1:]):
            self.d.append("Q" + self._pt(a, ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)))
        self.d.append("Q" + self._pt(offs[-1], end))

    def curveTo(self, *pts):
        self.d.append("C" + self._pt(*pts))

    def closePath(self):
        self.d.append("Z")

    def endPath(self):
        pass


class Plate:
    """One SVG plate. Each glyph outline is stored once and placed with <use>."""

    def __init__(self, w, h, number, lang, mode):
        self.w, self.h, self.c = w, h, PAL[mode]
        self.glyphs, self.defs, self.masks, self.body = {}, [], [], []
        if number is None:  # the masthead: no frame, no plate number
            return
        self.add('<rect x="14.5" y="14.5" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.75"/>'
                 % (w - 29, h - 29, self.c["rule"]))
        self.text(36, 41, "PLATE " + number, "caps", 9.5, self.c["ink"], track=TRACK)
        self.text(w - 36, 41, PLATE_RIGHT[lang], "caps", 9.5, self.c["ink"], "end", TRACK)

    def mask(self, holes):
        """A mask that cuts round holes (cx, cy, r) out of whatever uses it."""
        mid = "m%d" % len(self.masks)
        self.masks.append('<mask id="%s" maskUnits="userSpaceOnUse" x="0" y="0" width="%d" height="%d">'
                          '<rect width="%d" height="%d" fill="#fff"/>%s</mask>'
                          % (mid, self.w, self.h, self.w, self.h,
                             "".join('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#000"/>' % h for h in holes)))
        return mid

    def add(self, s):
        self.body.append(s)

    def glyph(self, style, gid):
        key = (style, gid)
        if key not in self.glyphs:
            pen = PathPen()
            hb_font(style)[2].draw_glyph_with_pen(gid, pen)
            self.glyphs[key] = None
            if pen.d:
                self.glyphs[key] = "g%d" % len(self.defs)
                self.defs.append('<path id="%s" d="%s"/>' % (self.glyphs[key], "".join(pen.d)))
        return self.glyphs[key]

    @staticmethod
    def runs(s, style):
        out = []
        for ch in s:
            st = style
            if style in FALLBACK and hb_font(style)[2].get_nominal_glyph(ord(ch)) is None:
                st = "song"
            if out and out[-1][0] == st:
                out[-1][1] += ch
            else:
                out.append([st, ch])
        return out

    def layout(self, s, style, size, track=0.0):
        items, pos_x = [], 0.0
        for st, run in self.runs(str(s), style):
            hb, upem, font = hb_font(st)
            k = size * (FALLBACK[style] if st != style else 1.0) / upem
            buf = hb.Buffer()
            buf.add_str(run)
            buf.guess_segment_properties()
            hb.shape(font, buf, {"kern": True, "liga": True})
            for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
                items.append((st, info.codepoint, pos_x + pos.x_offset * k, pos.y_offset * k, k))
                pos_x += pos.x_advance * k + track * size
        return items, (pos_x - track * size if items else 0.0)

    def width(self, s, style, size, track=0.0):
        return self.layout(s, style, size, track)[1]

    def text(self, xp, yp, s, style, size, fill, anchor="start", track=0.0):
        items, w = self.layout(s, style, size, track)
        x0 = xp - {"start": 0.0, "middle": w / 2.0, "end": w}[anchor]
        uses = []
        for st, gid, gx, gy, k in items:
            ref = self.glyph(st, gid)
            if ref:
                uses.append('<use xlink:href="#%s" transform="translate(%.2f %.2f) scale(%.6g %.6g)"/>'
                            % (ref, x0 + gx, yp - gy, k, -k))
        self.add('<g fill="%s">%s</g>' % (fill, "".join(uses)))
        return w

    def line(self, x1, y1, x2, y2, color, sw=0.75, dash=None):
        self.add('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"%s/>'
                 % (x1, y1, x2, y2, color, sw, ' stroke-dasharray="%s"' % dash if dash else ""))

    def circle(self, cx, cy, r, fill="none", stroke=None, sw=0.75, dash=None, mask=None):
        self.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"%s%s/>'
                 % (cx, cy, r, fill, ' stroke="%s" stroke-width="%s"%s' % (
                     stroke, sw, ' stroke-dasharray="%s"' % dash if dash else "") if stroke else "",
                    ' mask="url(#%s)"' % mask if mask else ""))

    def path(self, d, stroke, sw=0.75, fill="none", mask=None):
        self.add('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" '
                 'stroke-linecap="round"%s/>' % (d, fill, stroke, sw, ' mask="url(#%s)"' % mask if mask else ""))

    def head(self, cx, y, letter, title):
        """Panel letter in Didone italic and title in spaced capitals, centred on cx."""
        wl, wt = self.width(letter, "letter", 30), self.width(title, "caps", 11, TRACK + 0.04)
        x0 = cx - (wl + 13 + wt) / 2.0
        self.text(x0, y, letter, "letter", 30, self.c["ink"])
        self.text(x0 + wl + 13, y, title, "caps", 11, self.c["ink"], track=TRACK + 0.04)

    def svg(self, label):
        return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                'width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">\n<title>%s</title>\n'
                '<defs>\n%s\n</defs>\n%s\n</svg>\n'
                % (self.w, self.h, self.w, self.h, x(label), x(label), "\n".join(self.defs + self.masks),
                   "\n".join(self.body)))


def chevron(pl, cx, cy, deg, size=3.6):
    """A thin chevron centred on (cx, cy), pointing along deg (screen angle)."""
    ux, uy = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    tx, ty = cx + ux * size * 0.5, cy + uy * size * 0.5
    pl.path("M%.2f,%.2f L%.2f,%.2f L%.2f,%.2f" % (tx - ux * size - uy * size, ty - uy * size + ux * size, tx, ty,
                                                 tx - ux * size + uy * size, ty - uy * size - ux * size), pl.c["ink"], 0.8)


FIG1 = {
    "en": {
        "titles": ["THE LOOP", "WHAT CHANGES", "WHAT VERIFIES"],
        "stations": ["Propose", "Test", "Verify", "Update"], "center": "one round",
        "levels": ["Artifact", "Agent", "Improver"], "vertices": ["GROUNDED", "FAST", "GENERAL"],
        "label": "Figure 1. a, one round of a self-improvement loop: propose, test, verify, update. "
                 "b, what an update changes: the artifact (order 0), the agent (order 1) or the improver (order 2). "
                 "c, verifier classes placed by speed, grounding in the physical world and generality: "
                 "proof is fast and grounded, execution is fast and partly both, experiment is grounded, "
                 "judgment is fast and general.",
    },
    "zh": {
        "titles": ["循环", "改变什么", "由何验证"],
        "stations": ["提出", "检验", "验证", "更新"], "center": "一轮",
        "levels": ["产物", "智能体", "改进者"], "vertices": ["可靠", "快速", "通用"],
        "label": "图 1。a，自我改进循环的一轮：提出、检验、验证、更新。b，一次更新改变什么：产物（0 阶）、"
                 "智能体（1 阶）或改进者（2 阶）。c，四类验证器按速度、可靠性（是否以证明或测量为依据）、通用性所处的位置：证明快且可靠，"
                 "执行快且部分兼具，实验可靠，判断快且通用。",
    },
}

# fast, grounded, general  (2 = yes, 1 = partly, 0 = no)
TRADEOFF = {"L1": (2, 2, 0), "L2": (2, 1, 1), "L3": (0, 2, 1), "L4": (2, 0, 2)}


# --------------------------------------------------------------------------- masthead
#
# The emblem is figure 1b stood on its point: three nested rings for the three
# orders of change (artifact, agent, improver), each touching the same point at
# the bottom, where a sienna dot stands for the check they all rest on. The rings
# carry Didone stress, thick at the sides and hairline at top and bottom, so the
# mark is drawn in the same hand as the type. Radii step down by the golden ratio.

EMBLEM = dict(levels=3, thin=1.25, thick=7.0, dot=6.2, gap=2.4)  # in px for an outer radius of 96


def ring(cx, cy, r, thin, thick, n=360):
    """Filled outline of a circle with vertical stress, as path data."""
    outer, inner = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        w = thin + (thick - thin) * abs(math.cos(a)) ** 2.4
        outer.append((cx + (r + w / 2) * math.cos(a), cy + (r + w / 2) * math.sin(a)))
        inner.append((cx + (r - w / 2) * math.cos(a), cy + (r - w / 2) * math.sin(a)))
    close = lambda q: "M" + "L".join("%.2f %.2f" % pt for pt in q) + "Z"
    return close(outer) + close(inner[::-1])


def emblem(pl, cx, cy, R):
    """Draw the emblem on pl, centred on (cx, cy) with outer radius R."""
    E, k = EMBLEM, R / 96.0
    phi = (1 + 5 ** 0.5) / 2
    base = cy + R
    d = ""
    for i in range(E["levels"]):
        q = phi ** -i
        d += ring(cx, base - R * q, R * q, E["thin"] * k, E["thick"] * k * q ** 0.5)
    hole = pl.mask([(cx, base, (E["dot"] + E["gap"]) * k)])
    pl.add('<path d="%s" fill="%s" fill-rule="evenodd" mask="url(#%s)"/>' % (d, pl.c["ink"], hole))
    pl.circle(cx, base, E["dot"] * k, pl.c["v"]["L4"])


MASTHEAD_SUB = {"en": "Recursive self-improvement in AI systems for scientific discovery",
                "zh": "面向科学发现的 AI 递归自我改进"}


def render_masthead(lang, mode):
    W, H = 960, 372
    pl = Plate(W, H, None, lang, mode)
    c = pl.c
    emblem(pl, W / 2, 118, 98)
    pl.text(W / 2, 278, "AWESOME RSI FOR SCIENCE", "caps", 31, c["ink"], "middle", TRACK)
    pl.line(W / 2 - 22, 302, W / 2 + 22, 302, c["rule"], 0.9)
    if lang == "en":
        pl.text(W / 2, 340, MASTHEAD_SUB[lang], "italic", 24, c["ink2"], "middle")
    else:
        pl.text(W / 2, 339, MASTHEAD_SUB[lang], "serif", 22, c["ink2"], "middle")
    return pl.svg("Awesome RSI for Science: " + MASTHEAD_SUB[lang])


def render_fig1(lang, mode):
    L = FIG1[lang]
    W, H, cy, M = 1100, 430, 262, 58
    pl = Plate(W, H, "I", lang, mode)
    c = pl.c
    SZ, SZC, SZV = 17, 16, 10  # station and level names, verifier names, vertex capitals

    # a: the loop -- stations at the diagonals, clockwise from top left
    R = 100
    st = [(225, -1, -11), (315, 1, -11), (45, 1, 23), (135, -1, 23)]  # angle, side, baseline offset
    dots = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a, _, _ in st]
    wst = [pl.width(s, "serif", SZ) for s in L["stations"]]
    ext_a = (min([-R - 6] + [dots[k][0] - 13 - wst[k] for k in (0, 3)]),
             max([R + 6] + [dots[k][0] + 13 + wst[k] for k in (1, 2)]))

    # b: nested circles -- artifact inside agent inside improver
    RB, LX, NX = [42, 70, 98], 132, 18
    ext_b = (-RB[2], LX + NX + max(pl.width(s, "serif", SZ) for s in L["levels"]))

    # c: verifier triangle -- apex grounded, base fast (left) to general (right)
    G, F, N = (0.0, -104.0), (-112.0, 90.0), (112.0, 90.0)
    pts = {}
    for v in VERIFIERS:
        f, g, n = TRADEOFF[v]
        s = float(f + g + n)
        pts[v] = ((f * F[0] + g * G[0] + n * N[0]) / s, (f * F[1] + g * G[1] + n * N[1]) / s)
    place = {"L1": ("end", -13, 5), "L2": ("start", 12, 5), "L3": ("start", 13, 5), "L4": ("middle", 0, 24)}
    wv = {v: pl.width(VNAME[lang][v], "serif", SZC) for v in VERIFIERS}
    wx = [pl.width(s, "caps", SZV, TRACK) for s in L["vertices"]]
    ext_c = (min(F[0] - wx[1] / 2.0, pts["L1"][0] - 13 - wv["L1"]),
             max(N[0] + wx[2] / 2.0, pts["L3"][0] + 13 + wv["L3"], pts["L2"][0] + 12 + wv["L2"]))

    # spread the three panels evenly between the margins
    widths = [e[1] - e[0] for e in (ext_a, ext_b, ext_c)]
    gap = (W - 2 * M - sum(widths)) / 2.0
    ax = M - ext_a[0]
    bx = M + widths[0] + gap - ext_b[0]
    tx = M + widths[0] + widths[1] + 2 * gap - ext_c[0]
    for k, (anchor, ext) in enumerate([(ax, ext_a), (bx, ext_b), (tx, ext_c)]):
        pl.head(anchor + (ext[0] + ext[1]) / 2.0, 96, "abc"[k], L["titles"][k])

    pl.circle(ax, cy, R, stroke=c["ink"], sw=0.8, mask=pl.mask([(ax + dots[2][0], cy + dots[2][1], 10.5)]))
    for deg in (270, 0, 90, 180):
        chevron(pl, ax + R * math.cos(math.radians(deg)), cy + R * math.sin(math.radians(deg)), deg + 90)
    for k, (deg, side, off) in enumerate(st):
        px, py = ax + dots[k][0], cy + dots[k][1]
        if k == 2:  # verify: the step that decides what is kept
            pl.circle(px, py, 10.5, stroke=c["ink"], sw=0.7)
            pl.circle(px, py, 5.2, fill=c["ink"])
        else:
            pl.circle(px, py, 4.2, fill=c["ink"])
        pl.text(px + side * 13, py + off, L["stations"][k], "serif", SZ, c["ink"], "end" if side < 0 else "start")
    pl.text(ax, cy + 5, L["center"], "italic", 16, c["ink3"], "middle")

    for r, fill in zip(reversed(RB), reversed(c["sand"])):
        pl.circle(bx, cy, r, fill=fill, stroke=c["ink"], sw=0.75)
    starts = [(21, -45), (56, 0), (84, 25)]  # leader origin inside each band: radius, angle
    for i, (rad, deg) in enumerate(starts):
        base = cy + (i - 1) * 58
        ly = base - 5.5
        sx_ = bx + rad * math.cos(math.radians(deg))
        sy_ = cy + rad * math.sin(math.radians(deg)) if deg else ly
        ex = sx_ + abs(ly - sy_)
        pl.path("M%.2f,%.2f L%.2f,%.2f L%.2f,%.2f" % (sx_, sy_, ex, ly, bx + LX - 9, ly), c["ink"], 0.6)
        pl.circle(sx_, sy_, 1.8, fill=c["ink"])
        pl.text(bx + LX + NX - 8, base, i, "serif", SZ, c["ink"], "end")
        pl.text(bx + LX + NX, base, L["levels"][i], "serif", SZ, c["ink"])

    g_, f_, n_ = [(tx + p[0], cy + p[1]) for p in (G, F, N)]
    holes = [(tx + pts[v][0], cy + pts[v][1], 7.5) for v in VERIFIERS]  # the edge stops short of each disc
    pl.path("M%.2f,%.2f L%.2f,%.2f L%.2f,%.2f Z" % (g_ + f_ + n_), c["ink"], 0.8, mask=pl.mask(holes))
    pl.text(g_[0], g_[1] - 15, L["vertices"][0], "caps", SZV, c["ink"], "middle", TRACK)
    pl.text(f_[0], f_[1] + 24, L["vertices"][1], "caps", SZV, c["ink"], "middle", TRACK)
    pl.text(n_[0], n_[1] + 24, L["vertices"][2], "caps", SZV, c["ink"], "middle", TRACK)
    for v in VERIFIERS:
        px, py = tx + pts[v][0], cy + pts[v][1]
        pl.circle(px, py, 5.5, fill=c["v"][v])
        anchor, dx, dy = place[v]
        pl.text(px + dx, py + dy, VNAME[lang][v], "serif", SZC, c["ink"], anchor)
    return pl.svg(L["label"])


FIG2 = {
    "en": {"titles": ["BY ORDER AND VERIFIER", "BY DATE OF FIRST RELEASE"],
           "legend": {"green": "PERSISTENT GAINS", "yellow": "LIMITED EVIDENCE", "audit": "NOT YET ASSESSED"},
           "yaxis": "CUMULATIVE COUNT",
           "label": "Figure 2. a, annotated systems by loop order (rows) and primary verifier (columns); "
                    "each dot is one system, filled if it reports gains that persist across rounds. "
                    "b, cumulative number of systems by primary verifier and date of first public version."},
    "zh": {"titles": ["按阶数与验证器", "按首次公开日期"],
           "legend": {"green": "持续提升", "yellow": "证据有限", "audit": "待审核"},
           "yaxis": "累计数量",
           "label": "图 2。a，已标注系统按循环阶数（行）与主要验证器（列）分布，每个点代表一个系统，"
                    "实心表示报告了跨轮次持续的提升。b，按主要验证器和首个公开版本日期统计的系统数量累计。"},
}


def dot(pl, cx, cy, r, color, ev):
    if ev == "green":
        pl.circle(cx, cy, r, fill=color)
    else:
        pl.circle(cx, cy, r - 0.5, stroke=color, sw=1, dash="1.4 1.2" if ev == "audit" else None)


def months(d):
    y, m = map(int, d.split("-"))
    return y * 12 + m - 1


def render_fig2(entries, lang, mode):
    L = FIG2[lang]
    g, sy = grid(entries), systems(entries)
    PER, SP = 9, 9.6  # dots per line and their spacing in panel a
    top, RH, CW = 152, 84, 108
    # each row is as tall as its fullest cell needs, and the plate grows with the list
    lines = [max(1, max(-(-len(g.get((o, v), [])) // PER) for v in VERIFIERS)) for o in (2, 1, 0)]
    rows = [top]
    for n in lines:
        rows.append(rows[-1] + max(80, 46 + n * SP + 8))
    bottom = rows[3]
    W, H, M = 1100, int(bottom + 68), 58
    pl = Plate(W, H, "II", lang, mode)
    c = pl.c

    # b, measured first: cumulative counts from 2022 (earlier systems enter as the starting value)
    t0 = 2022 * 12
    t_end = max(months(e["date"]) for e in sy) + 1
    t1 = max(t_end, 2026 * 12 + 12)
    series = {v: sorted(months(e["date"]) for e in sy if primary(e) == v) for v in VERIFIERS}
    labw = max(pl.width(VNAME[lang][v], "italic", 14) + 6 + pl.width(len(series[v]), "figs", 13) for v in VERIFIERS)
    YL, gap = 30, 64
    wa = RH + 4 * CW
    PW = W - 2 * M - wa - gap - YL - 16 - labw  # the plot takes whatever the labels leave
    wb = YL + PW + 16 + labw
    ax0, bx0 = M, M + wa + gap
    pl.head(ax0 + wa / 2.0, 96, "a", L["titles"][0])
    pl.head(bx0 + wb / 2.0, 96, "b", L["titles"][1])

    # a: unit chart, one dot per system
    for j, v in enumerate(VERIFIERS):
        cx0 = ax0 + RH + j * CW
        pl.circle(cx0 + 4.5, top - 21, 4.5, fill=c["v"][v])
        pl.text(cx0 + 14, top - 16, VNAME[lang][v], "serif", 14.5, c["ink"])
    for i in range(4):
        yy = rows[i]
        pl.line(ax0, yy, ax0 + wa, yy, c["ink"] if i in (0, 3) else c["hair"], 0.75 if i in (0, 3) else 0.6)
    for i, o in enumerate([2, 1, 0]):
        ry = rows[i]
        pl.text(ax0, ry + 36, o, "serif", 28, c["ink"])
        pl.text(ax0, ry + 56, ONAME[lang][o].upper(), "caps", 9.5, c["ink2"], track=TRACK)
        for j, v in enumerate(VERIFIERS):
            cx0 = ax0 + RH + j * CW
            items = g.get((o, v), [])
            pl.text(cx0, ry + 25, len(items), "figs", 13, c["ink"] if items else c["ink3"])
            for k, e in enumerate(items):
                dot(pl, cx0 + 3.4 + (k % PER) * SP, ry + 38 + (k // PER) * SP, 3.2, c["v"][v], e["evidence"])
    present = [ev for ev in EVIDENCE if any(e["evidence"] == ev for e in sy)]
    lx = ax0
    for ev in present:
        dot(pl, lx + 3.5, bottom + 27, 3.4, c["ink2"], ev)
        lx += 14 + pl.text(lx + 14, bottom + 30.5, L["legend"][ev], "caps", 9.5, c["ink2"], track=TRACK) + 30

    # b: cumulative step lines
    X0, X1, Y0, Y1 = bx0 + YL, bx0 + YL + PW, bottom, top
    pl.text(bx0, top - 16, L["yaxis"], "caps", 9.5, c["ink2"], track=TRACK)
    vmax = max(len(ts) for ts in series.values())
    step = 20
    ymax = int(math.ceil(vmax / float(step)) * step)
    sx = lambda t: X0 + (X1 - X0) * (t - t0) / float(t1 - t0)
    syy = lambda c: Y0 - (Y0 - Y1) * c / float(ymax)
    for n in range(0, ymax + 1, step):
        if n:
            pl.line(X0, syy(n), X1, syy(n), c["hair"], 0.6)
        pl.text(X0 - 9, syy(n) + 4, n, "figs", 11, c["ink2"], "end")
    pl.line(X0, Y0, X1, Y0, c["ink"], 0.75)
    for yr in range(t0 // 12, t1 // 12 + 1):
        xx = sx(yr * 12)
        if xx > X1 + 0.5:
            break
        pl.line(xx, Y0, xx, Y0 + 4, c["ink"], 0.75)
        if yr * 12 + 6 < t1:
            pl.text(sx(yr * 12 + 6), Y0 + 20, yr, "figs", 11, c["ink2"], "middle", 0.04)
    ends = []
    for v in VERIFIERS:
        ts = series[v]
        n = sum(1 for t in ts if t < t0)
        d = "M%.2f,%.2f" % (sx(t0), syy(n))
        for t in sorted(set(t for t in ts if t >= t0)):
            n += ts.count(t)
            d += " H%.2f V%.2f" % (sx(t), syy(n))
        d += " H%.2f" % sx(t_end)
        pl.path(d, c["v"][v], 1.5)
        ends.append([syy(n), v, n])
    ends.sort()
    for k in range(1, len(ends)):  # keep direct labels at least 17 px apart
        ends[k][0] = max(ends[k][0], ends[k - 1][0] + 17)
    for yy, v, n in ends:
        pl.line(sx(t_end) + 3, syy(n), X1 + 10, yy, c["v"][v], 0.75)
        w = pl.text(X1 + 16, yy + 4.5, VNAME[lang][v], "italic", 14, c["ink"])
        pl.text(X1 + 16 + w + 6, yy + 4.5, n, "figs", 13, c["ink2"])
    return pl.svg(L["label"])


# --------------------------------------------------------------------------- main


def replace_block(doc, key, content, path):
    pat = re.compile(r"(<!-- BEGIN:%s -->\n)(?:.*?\n)?(<!-- END:%s -->)" % (re.escape(key), re.escape(key)), re.S)
    if not pat.search(doc):
        fail("%s: missing markers for %r" % (path.name, key))
    return pat.sub(lambda m: m.group(1) + content + "\n" + m.group(2), doc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    args = ap.parse_args()

    entries = validate(yaml.safe_load(DATA.read_text(encoding="utf-8")) or [])
    every, entries = entries, [e for e in entries if in_main_list(e)]
    orgs = validate_orgs(yaml.safe_load(ORGS.read_text(encoding="utf-8")) or [])
    outputs = {}
    for lang, path in READMES.items():
        doc = path.read_text(encoding="utf-8")
        for sec in SECTIONS:
            doc = replace_block(doc, sec, render_section(sec, entries, lang), path)
        doc = replace_block(doc, "stats", render_stats(entries, lang), path)
        doc = replace_block(doc, "map-table", render_map_table(entries, lang), path)
        doc = replace_block(doc, "insights", render_insights(entries, lang), path)
        doc = replace_block(doc, "badge", render_badge(entries, lang), path)
        doc = replace_block(doc, "orgs", render_orgs(orgs, lang), path)
        doc = replace_block(doc, "example", render_example(entries, lang), path)
        outputs[path] = doc
    outputs.update(render_papers(every))
    outputs.update(render_topics(every))
    outputs.update(render_exports(every))
    suffix = {"en": "", "zh": "-zh"}
    for lang in ["en", "zh"]:
        for mode in ["light", "dark"]:
            outputs[ASSETS / ("fig1%s-%s.svg" % (suffix[lang], mode))] = render_fig1(lang, mode)
            outputs[ASSETS / ("fig2%s-%s.svg" % (suffix[lang], mode))] = render_fig2(entries, lang, mode)
            outputs[ASSETS / ("masthead%s-%s.svg" % (suffix[lang], mode))] = render_masthead(lang, mode)

    stale = [p for p, c in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != c]
    extra = [p for d in (PAPERS, TOPICS) if d.exists() for p in d.rglob("*.md") if p not in outputs]
    if args.check:
        if extra:
            fail("no longer generated: %s (run `python scripts/build.py`)"
                 % ", ".join(str(p.relative_to(ROOT)) for p in extra))
        if stale:
            fail("out of date: %s (run `python scripts/build.py`)"
                 % ", ".join(str(p.relative_to(ROOT)) for p in stale))
        print("ok: %d entries (%d in the main list), generated files up to date" % (len(every), len(entries)))
        return
    for p in extra:
        p.unlink()
    for p in stale:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(outputs[p], encoding="utf-8")
    print("built %d entries (%d in the main list); updated %d file(s)" % (len(every), len(entries), len(stale)))


if __name__ == "__main__":
    main()
