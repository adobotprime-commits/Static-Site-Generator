import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    #def test_to_html(self):
    #    node = HTMLNode("tag A")
    #    node2 = HTMLNode("tag A", "high value")
    #    node3 = HTMLNode("tag A", "high value", [node, node2])
    #    node4 = HTMLNode("tag A", "high value", [node, node2], {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})

    def test_repr(self):
        node = HTMLNode("tag A")
        node2 = HTMLNode("tag A", "high value")
        node3 = HTMLNode("tag A", "high value", [node, node2])
        node4 = HTMLNode("tag A", "high value", [node, node2], {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})

        nodeoutput = "Output: tag A Value:  Children:  Properties: "
        node2output = "Output: tag A Value: high value Children:  Properties: "
        node3output = "Output: tag A Value: high value Children: Output: tag A Value:  Children:  Properties:  |\nOutput: tag A Value: high value Children:  Properties:  |\n Properties: "
        node4output = 'Output: tag A Value: high value Children: Output: tag A Value:  Children:  Properties:  |\nOutput: tag A Value: high value Children:  Properties:  |\n Properties:  data="IDK_there_is_none" other_prop="this_is_another_prop"'

        self.assertEqual(repr(node), nodeoutput)
        self.assertEqual(repr(node2), node2output)
        self.assertEqual(repr(node3), node3output)
        self.assertEqual(repr(node4), node4output)


    def test_props_to_htmi(self):
        node = HTMLNode(None, None, None, {"data":"IDK_there_is_none"})
        node2 = HTMLNode(None, None, None, {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})
        node3 = HTMLNode("tag A", "high value", None, {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})
        node4 = HTMLNode("tag A", "high value", [node, node2], {"data":"IDK_there_is_none", "other_prop":"this_is_another_prop"})

        nodeoutput = ' data="IDK_there_is_none"'
        node2output = ' data="IDK_there_is_none" other_prop="this_is_another_prop"'
        node3output = ' data="IDK_there_is_none" other_prop="this_is_another_prop"'
        node4output = ' data="IDK_there_is_none" other_prop="this_is_another_prop"'

        self.assertEqual(node.props_to_html(), nodeoutput)
        self.assertEqual(node2.props_to_html(), node2output)
        self.assertEqual(node3.props_to_html(), node3output)
        self.assertEqual(node4.props_to_html(), node4output)

if __name__ == "__main__":
    unittest.main()
