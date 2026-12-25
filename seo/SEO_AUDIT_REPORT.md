# SEO Audit Report — `worldgyan.com` (Markdown Video Archive)

- **Repository:** `https://github.com/AshutoshChoubey/worldgyan.com`
- **Branch:** `seo/aeo-geo-integration-2026-12-26`
- **Baseline Commit SHA:** `4b226b67089ab8c2c18a7166c3e1b407a44f1e43`
- **Final Commit SHA:** recorded in the commit containing this report (`git log -1` on the SEO branch)
- **Repository Purpose:** Markdown video archive (`135` records in `content/videos/*.md` plus `README.md`) feeding WorldGyan video entries targeting `https://worldgyan.com/videos/<videoId>`. No HTML build, `robots.txt`, `sitemap.xml`, or mobile app exists in this repository; the live website build lives in `worldgyan1`.

## Installed Tools & Versions

| Tool | Version / Commit | License | Status |
| --- | --- | --- | --- |
| WorldGyan Deterministic Archive Audit (`seo/run.py`) | v2.0 (adapted from `vedic-astrology-kundali-studio/seo/`) | Repo license | Installed & verified |
| Claude SEO (`seo/vendor/claude-seo/scripts/`: `metadata_template.py`, `schema_generate.py`, `content_quality.py`) | `v3.0.1` (`63e1a59`) | MIT | Installed (no API keys, no Claude runtime, no `.git`) |
| Unlighthouse / Lighthouse | N/A | MIT | Not installed — no HTML website build in this repository |
| AsoBeast | N/A | AGPL-3.0-only | Not installed — no mobile app / store listing |

## Before / After Findings

| Check | Before | After | Status |
| --- | --- | --- | --- |
| `archive-file-count` | 135 markdown records | 135 markdown records | PASS |
| `frontmatter-required-keys` | 0 missing | 0 missing | PASS |
| `unique-meta-titles` | 4 duplicate groups (7 collisions) | 0 duplicate groups (0 collisions) | PASS |
| `unique-meta-descriptions` | 0 duplicate groups | 0 duplicate groups | PASS |
| `meta-title-length-20-65` | 13 out of range (11 at 68, 1 at 67, 1 at 66) | 0 out of range | PASS |
| `meta-title-no-truncation-suffix` | 11 truncated `| Technology & AI` titles | 0 truncated titles | PASS |
| `meta-description-length-70-165` | 11 out of range (184–200 chars, templated) | 0 out of range | PASS |
| `iframe-title-attribute` | 0 missing | 0 missing | PASS |
| `single-markdown-h1` | 0 invalid | 0 invalid | PASS |
| `brand-spelling` | 0 typos | 0 typos | PASS |
| `readme-index-completeness` | 1 video missing (`_O6oRZWhaO4`) | 0 missing (all 135 indexed) | PASS |
| `claude-seo metadata_template.py` | 0 templated-echo hits (checked) | 0 / 135 templated hits | PASS |
| `html-website-build` / `unlighthouse-lab` | N/A | N/A | N/A |

**Overall deterministic suite:** Before `6 PASS / 5 FAIL / 2 N/A` → After `11 PASS / 0 FAIL / 2 N/A`.

## Exact Changes Made

- Installed `seo/` audit toolkit (`run.py`, `privacy_checks.py`, `test_audits.py`, `site.config.json`, `README.md`, `THIRD_PARTY.md`, `.gitignore`, `vendor/claude-seo/`).
- Rewrote 11 truncated mid-word `metaTitle` values and their 11 overlong templated `metaDescription` values strictly from each file's existing title/original title.
- Disambiguated 4 duplicate `metaTitle` groups (Shopify Developer Guide, Angular Unit Testing, Tricky JavaScript Interview Questions, DSA in JavaScript).
- Tightened 2 slightly overlong `metaTitle` values (`66` and `67` chars) into `≤ 65` chars.
- Added missing `2025-09-18` TypeScript Complete Course record (`_O6oRZWhaO4`) to `README.md` in chronological order.

## Test & Hygiene Results

- `python3 seo/run.py --report seo/reports/after.json`: PASS (exit 0)
- `python3 -m unittest discover -s seo -p 'test_*.py' -v`: PASS (2/2)
- `python3 seo/privacy_checks.py`: PASS (0 risky/disallowed files)
- Secret scan on staged diff: PASS (no secrets or credentials)

## Remaining Limitations & Follow-Up

- This repository is a content archive only; HTTP statuses, `robots.txt`, XML sitemap, JSON-LD, Core Web Vitals, and Search Console/Bing indexing belong to `worldgyan1` (`https://worldgyan.com`).
- Legacy `README.md` table rows retain blank lines between rows (preserved to avoid unnecessary churn across 130+ unchanged rows).
- **Owner-authorized Search Console / Bing checklist:** verify `https://worldgyan.com/videos/<videoId>` URLs inside `worldgyan1` once deployed (never assume indexing from archive files alone).
- Note: `worldgyan1` currently serves `/videos/` as a query-driven player rather than static per-video pages; if per-video SEO landing pages are desired in the future, integrate `content/videos/*.md` into `worldgyan1` in a separate feature task.

## Reproducible Audit Command

```bash
python3 seo/run.py --report seo/reports/audit.json && python3 -m unittest discover -s seo -p 'test_*.py' -v && python3 seo/privacy_checks.py
```
