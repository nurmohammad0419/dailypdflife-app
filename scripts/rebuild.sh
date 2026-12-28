#!/bin/sh
# Rebuild generated parts of the site in the right order.
set -e
cd "$(dirname "$0")/.."
python3 scripts/newtools/make.py site
python3 scripts/guides/apply.py site > /dev/null
python3 scripts/guides/build_articles.py site > /dev/null
python3 scripts/static_h1.py site
python3 scripts/cleanlinks.py site
python3 scripts/i18n/make_langs.py site
python3 scripts/make_bn.py site
# make_bn.py writes .html links of its own, so clean once more at the end
python3 scripts/cleanlinks.py site
