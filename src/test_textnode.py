import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_noteqtext(self):
        node = TextNode("This is node A", TextType.BOLD)
        node2 = TextNode("This is node B", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_noteqtype(self):
        node = TextNode("This is node B", TextType.BOLD)
        node2 = TextNode("This is node B", TextType.ITALIC)
        node3 = TextNode("This is node C", TextType.CODE)
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node2, node3)

    def test_notequrl(self):
        node = TextNode("This is node C", TextType.CODE)
        node2 = TextNode("This is node C", TextType.CODE, "This is not a URL")
        node3 = TextNode("This is node C", TextType.CODE, "This is not a different URL")
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node2, node3)

if __name__ == "__main__":
    unittest.main()
