# SEO & Discoverability Audit Toolkit — worldgyan.com

Independent, production-isolated audit tooling adapted from WorldGyan's Kundli Studio reference (`vedic-astrology-kundali-studio/seo/`).

- Repository type: `archive`
- No paid APIs, external submissions, or mobile-app tooling.

## Reproducible Commands (from repo root)

```bash
python3 seo/run.py --report seo/reports/audit.json
python3 -m unittest discover -s seo -p 'test_*.py' -v
python3 seo/privacy_checks.py
python3 seo/vendor/claude-seo/scripts/metadata_template.py --pairs-file <PAIRS.json> --json
```
