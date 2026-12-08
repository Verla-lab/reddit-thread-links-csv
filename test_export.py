import unittest
from pathlib import Path
from export import extract


class Tests(unittest.TestCase):
    def test_dedup_and_external(self):
        self.assertEqual(extract(Path("fixture.html").read_text()), [
            ("Demo reading list", "https://www.reddit.com/r/Python/comments/demo123/fixture_post/")])

    def test_access_page(self):
        self.assertEqual(extract("<title>Verification required</title>"), [])
