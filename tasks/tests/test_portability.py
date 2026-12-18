"""NFR-05 Portability: the application must work offline (no CDN, web fonts or external calls)."""

import re
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

EXTERNAL = re.compile(r"""(src|href)\s*=\s*["']https?://|url\(\s*["']?https?://|@import\s+["']?https?://""", re.I)


class OfflineTests(SimpleTestCase):
    def test_templates_and_static_files_load_nothing_from_the_internet(self):
        roots = [Path(settings.BASE_DIR) / "templates", Path(settings.BASE_DIR) / "static"]
        files = [p for root in roots for p in root.rglob("*") if p.suffix in {".html", ".css", ".js"}]
        self.assertGreater(len(files), 10)
        offenders = [str(p) for p in files if EXTERNAL.search(p.read_text(encoding="utf-8"))]
        self.assertEqual(offenders, [], "external resources break offline use")
