import unittest
from leafnode import LeafNode
from parentnode import ParentNode
from textnode import TextNode


class TestHTMLNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_props(self):
        child_node = LeafNode("b", "child")
        parent_node = ParentNode("div", [child_node], {"link":"http://ouch.com"})
        self.assertEqual(
            parent_node.to_html(),
            '<div link="http://ouch.com"><b>child</b></div>'
        )

    def test_to_html_with_child_props(self):
        child_node = LeafNode("b", "child", {"item":"banjo"})
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><b item="banjo">child</b></div>'
        )

    def test_to_html_with_grandchild_props(self):
        grandchild_node = LeafNode("span", "grandchild", {"bogus":"blorgberg"})
        child_node = ParentNode("b", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><b><span bogus="blorgberg">grandchild</span></b></div>'
        )

    def test_to_html_tree(self):
        grandchild1_node = LeafNode("span", "grandchild", {"bogus":"blorgberg"})
        grandchild2_node = LeafNode("a", "second grandchild")
        child1_node = ParentNode("b", [grandchild1_node, grandchild2_node])
        child2_node = LeafNode("i", "other child")
        parent_node = ParentNode("div", [child1_node, child2_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><b><span bogus="blorgberg">grandchild</span><a>second grandchild</a></b><i>other child</i></div>'
        )

if __name__ == "__main__":
    unittest.main()
