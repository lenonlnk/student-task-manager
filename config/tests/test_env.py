"""Tests of the tiny .env loader used by settings.py (12-factor configuration)."""

import os
import tempfile
from pathlib import Path
from unittest import mock

from django.test import SimpleTestCase

from config.env import env_bool, env_list, load_env_file


class EnvFileTests(SimpleTestCase):
    def test_loads_values_without_overriding_real_environment(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ".env"
            path.write_text(
                '# comment\n\nSTM_TEST_A=one\nSTM_TEST_B = "two"\nnot a pair\nSTM_TEST_C=from-file\n',
                encoding="utf-8",
            )
            with mock.patch.dict(os.environ, {"STM_TEST_C": "from-env"}, clear=False):
                load_env_file(path)
                self.assertEqual(os.environ["STM_TEST_A"], "one")
                self.assertEqual(os.environ["STM_TEST_B"], "two")
                self.assertEqual(os.environ["STM_TEST_C"], "from-env")
            for key in ("STM_TEST_A", "STM_TEST_B"):
                os.environ.pop(key, None)

    def test_missing_file_is_ignored(self):
        load_env_file(Path("/definitely/not/here/.env"))  # no exception

    def test_env_bool(self):
        with mock.patch.dict(os.environ, {"STM_FLAG": "Yes"}):
            self.assertTrue(env_bool("STM_FLAG"))
        with mock.patch.dict(os.environ, {"STM_FLAG": "0"}):
            self.assertFalse(env_bool("STM_FLAG", default=True))
        self.assertTrue(env_bool("STM_FLAG_UNSET_X", default=True))

    def test_env_list(self):
        with mock.patch.dict(os.environ, {"STM_HOSTS": "a.com, b.com,,"}):
            self.assertEqual(env_list("STM_HOSTS"), ["a.com", "b.com"])
        self.assertEqual(env_list("STM_HOSTS_UNSET_X", "x,y"), ["x", "y"])
