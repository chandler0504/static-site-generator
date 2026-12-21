import unittest
from gencontent import extract_title


class TestgenContent(unittest.TestCase):
    def test_extract_title(self):
        md = """
this is a par it should be ignored
# this is a heading
    """
        test = extract_title(md)
        self.assertEqual(test , "this is a heading")
