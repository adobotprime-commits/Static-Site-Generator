import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode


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

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")

    def test_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "This is a url")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        assert html_node.props is not None
        self.assertEqual(html_node.props["src"], "This is a url")
        self.assertEqual(html_node.props["alt"], "This is a text node")

if __name__ == "__main__":
    unittest.main()
