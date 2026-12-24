import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.textutil import slugify, truncate


class TextUtil(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_truncate(self):
        self.assertEqual(truncate("abcdef", 3), "abc")
