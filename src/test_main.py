import unittest
from main import extract_title


class TestMain(unittest.TestCase):

    def test_extract_title(self):
        md = """#Markdown dreams
This is about dreaming in markdown"""
        md2 = """Chapter 2
#Why do we markdown?
We markdown because it works."""

        name1 = extract_title(md)
        name2 = extract_title(md2)
        self.assertEqual(name1, "Markdown dreams")
        self.assertEqual(name2, "Why do we markdown?")


if __name__ == "__main__":
    unittest.main()
