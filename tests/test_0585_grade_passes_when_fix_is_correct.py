"""test_0585_grade_passes_when_fix_is_correct — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import re
import unicodedata
from localbench.mini_repos import SLUGIFY
from localbench.mini_swe import Sandbox, grade_repo
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_grade_passes_when_fix_is_correct(tmp_path):
    sb = Sandbox(SLUGIFY)
    try:
        fix = (
            "import re\nimport unicodedata\n\n"
            "def slugify(text):\n"
            "    if not text:\n"
            "        return ''\n"
            "    text = unicodedata.normalize('NFKD', text)\n"
            "    text = text.replace('ł', 'l').replace('Ł', 'L')\n"
            "    text = text.encode('ascii', 'ignore').decode('ascii')\n"
            "    text = re.sub(r'[^a-zA-Z0-9]+', '-', text.lower())\n"
            "    return text.strip('-')\n"
        )
        sb.write_file("shopkit/text.py", fix)
        res = grade_repo(sb.root, SLUGIFY)
        assert res["passed"], res["output"]
    finally:
        sb.cleanup()

