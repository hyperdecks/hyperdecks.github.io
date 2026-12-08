#!/bin/sh
# Builds deck.json, renders it, and points the dashboard slide's frame at the local dashboard.html.
set -e
cd "$(dirname "$0")"
S=../../skills/hsg-lecture/scripts
python3 build.py
python3 "$S/hsg_deck.py" deck.json
python3 "$S/render_html.py" deck.json "$@"
cp dashboard.html html/dashboard.html
python3 - <<'PY'
import re
p = "html/index.html"
s = open(p).read()
s = s.replace('src="https://dashboard.invalid/" loading="lazy" title="dashboard.invalid"', 'src="dashboard.html" title="dashboard"')
s = re.sub(r'<p class="codecap">Shown live from <a href="https://dashboard.invalid/"[^<]*</a>, not copied.</p>', '', s)
assert "dashboard.invalid" not in s, "dashboard placeholder left in the page"
open(p, "w").write(s)
PY
