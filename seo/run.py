#!/usr/bin/env python3
"""World Gyan deterministic SEO & metadata audit for Markdown video archive."""
import argparse
import collections
import datetime
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
CFG = json.loads((ROOT / "site.config.json").read_text())


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    fm = {}
    for line in parts[1].splitlines():
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if (v.startswith('"') and v.endswith('"')) or (v.startswith("[") and v.endswith("]")):
            try:
                v = json.loads(v)
            except Exception:
                pass
        fm[k] = v
    return fm, parts[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    rows = []

    def add(check, status, evidence):
        rows.append({"check": check, "status": status, "evidence": evidence})

    vdir = REPO / CFG["content_dir"]
    files = sorted(vdir.glob("*.md"))
    add("archive-file-count", "PASS" if files else "FAIL", f"{len(files)} markdown video records")

    titles = collections.defaultdict(list)
    descs = collections.defaultdict(list)
    missing_keys = 0
    bad_title_len = []
    bad_desc_len = []
    truncated = []
    bad_iframe = []
    bad_h1 = []
    brand_typos = []
    file_vids = set()
    req_keys = ("title", "date", "category", "channel", "videoId", "videoUrl", "thumbnailUrl", "subdomain", "metaTitle", "metaDescription", "tags")

    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        if not isinstance(fm, dict):
            missing_keys += 1
            continue
        for k in req_keys:
            if not fm.get(k):
                missing_keys += 1
        mt = str(fm.get("metaTitle", "")).strip()
        md = str(fm.get("metaDescription", "")).strip()
        vid = str(fm.get("videoId", "")).strip()
        if vid:
            file_vids.add(vid)
        titles[mt].append(f.name)
        descs[md].append(f.name)
        if not (20 <= len(mt) <= 65):
            bad_title_len.append(f"{f.name} ({len(mt)})")
        if "| Technology & AI" in mt:
            truncated.append(f.name)
        if not (70 <= len(md) <= 165):
            bad_desc_len.append(f"{f.name} ({len(md)})")
        if "worldgyaan" in text.lower():
            brand_typos.append(f.name)
        if "<iframe" in body and not re.search(r"<iframe[^>]*\btitle=", body, re.I):
            bad_iframe.append(f.name)
        h1s = re.findall(r"^# ", body, re.M)
        if len(h1s) != 1:
            bad_h1.append(f.name)

    dup_titles = {k: v for k, v in titles.items() if len(v) > 1}
    dup_descs = {k: v for k, v in descs.items() if len(v) > 1}
    readme = (REPO / "README.md").read_text(encoding="utf-8", errors="replace")
    readme_vids = set(re.findall(r"youtube\.com/watch\?v=([A-Za-z0-9_-]{6,})", readme))
    missing_from_readme = sorted(file_vids - readme_vids)

    add("frontmatter-required-keys", "PASS" if missing_keys == 0 else "FAIL", f"{missing_keys} missing/invalid frontmatter entries")
    add("unique-meta-titles", "PASS" if not dup_titles else "FAIL", f"{len(dup_titles)} duplicate title groups ({sum(len(v)-1 for v in dup_titles.values())} collisions)")
    add("unique-meta-descriptions", "PASS" if not dup_descs else "FAIL", f"{len(dup_descs)} duplicate description groups")
    add("meta-title-length-20-65", "PASS" if not bad_title_len else "FAIL", f"{len(bad_title_len)} out of range: {', '.join(bad_title_len[:6])}")
    add("meta-title-no-truncation-suffix", "PASS" if not truncated else "FAIL", f"{len(truncated)} truncated '| Technology & AI' titles")
    add("meta-description-length-70-165", "PASS" if not bad_desc_len else "FAIL", f"{len(bad_desc_len)} out of range: {', '.join(bad_desc_len[:6])}")
    add("iframe-title-attribute", "PASS" if not bad_iframe else "FAIL", f"{len(bad_iframe)} missing iframe title")
    add("single-markdown-h1", "PASS" if not bad_h1 else "FAIL", f"{len(bad_h1)} files with h1 count != 1")
    add("brand-spelling", "PASS" if not brand_typos else "FAIL", f"{len(brand_typos)} 'worldgyaan' typos")
    add("readme-index-completeness", "PASS" if not missing_from_readme else "FAIL", f"{len(missing_from_readme)} video IDs missing from README: {', '.join(missing_from_readme[:5])}")
    add("html-website-build", "N/A", "Markdown video archive repo; HTML rendering/sitemap/robots live in worldgyan1 (https://worldgyan.com)")
    add("unlighthouse-lab", "N/A", "No HTML site build in this repository")

    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    report = {
        "schema": 2,
        "repo": CFG["repo_name"],
        "mode": "archive-offline",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "summary": counts,
        "checks": rows,
    }
    output = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output)
        if args.report.suffix == ".json":
            cells = "".join("<tr>" + "".join("<td>" + html.escape(str(r[k])) + "</td>" for k in ("check", "status", "evidence")) + "</tr>" for r in rows)
            args.report.with_suffix(".html").write_text(
                f'<!doctype html><html lang="en"><meta charset="utf-8"><title>SEO Archive Audit</title>'
                f'<h1>SEO Archive Audit: {html.escape(CFG["repo_name"])}</h1><p>{html.escape(json.dumps(counts))}</p>'
                f'<table><thead><tr><th>Check</th><th>Status</th><th>Evidence</th></tr></thead><tbody>{cells}</tbody></table></html>'
            )
    sys.stdout.write(output)
    return int(any(r["status"] in {"FAIL", "BLOCKED"} for r in rows))


if __name__ == "__main__":
    sys.exit(main())
