import unittest
from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):

    def test_repr(self):
        node = LeafNode(None, "high value")
        node2 = LeafNode("tag A", "high value")
        node3 = LeafNode("tag A", "high value", {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})

        nodeoutput = "Output:  Value: high value Properties: "
        node2output = "Output: tag A Value: high value Properties: "
        node3output = 'Output: tag A Value: high value Properties:  data="IDK_there_is_none" other_prop="this_is_another_prop"'

        self.assertEqual(repr(node), nodeoutput)
        self.assertEqual(repr(node2), node2output)
        self.assertEqual(repr(node3), node3output)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, World!")
        self.assertEqual(node.to_html(), "<p>Hello, World!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Link time!!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Link time!!</a>')

if __name__ == "__main__":
    unittest.main()
