import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from split_nodes import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes


class Test_Split_Nodes(unittest.TestCase):

    def test_single_bold(self):
        node = TextNode("This is text with a **bold** delimiter", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_nodes[0], TextNode("This is text with a ", TextType.TEXT))
        self.assertEqual(new_nodes[1], TextNode("bold", TextType.BOLD))
        self.assertEqual(new_nodes[2], TextNode(" delimiter", TextType.TEXT))

    def test_multiple_bold(self):
        node = TextNode("This is text with several **bold words** that might **break this program**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_nodes[0], TextNode("This is text with several ", TextType.TEXT))
        self.assertEqual(new_nodes[1], TextNode("bold words", TextType.BOLD))
        self.assertEqual(new_nodes[2], TextNode(" that might ", TextType.TEXT))
        self.assertEqual(new_nodes[3], TextNode("break this program", TextType.BOLD))

    def test_partial(self):
        node = TextNode("This _sentence has_ multiple forms of **text formats** that might 'break my code'", TextType.TEXT)
        new_nodes1 = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes2 = split_nodes_delimiter([node], "_", TextType.ITALIC)
        new_nodes3 = split_nodes_delimiter([node], "'", TextType.CODE)
        self.assertEqual(new_nodes1[1], TextNode("text formats", TextType.BOLD))
        self.assertEqual(new_nodes2[1], TextNode("sentence has", TextType.ITALIC))
        self.assertEqual(new_nodes3[1], TextNode("break my code", TextType.CODE))

    def test_multiple(self):
        node1 = TextNode("This is _one of two_ sentences", TextType.TEXT)
        node2 = TextNode("Because this is all bolded", TextType.BOLD)
        node3 = TextNode("And this has no formatting", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node1, node2, node3], "_", TextType.ITALIC)
        self.assertEqual(new_nodes[0], TextNode("This is ", TextType.TEXT))
        self.assertEqual(new_nodes[1], TextNode("one of two", TextType.ITALIC))
        self.assertEqual(new_nodes[2], TextNode(" sentences", TextType.TEXT))
        self.assertEqual(new_nodes[3], TextNode("Because this is all bolded", TextType.BOLD))
        self.assertEqual(new_nodes[4], TextNode("And this has no formatting", TextType.TEXT))

    def test_oneimage(self):
        matches = extract_markdown_images(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_multiimage(self):
        matches = extract_markdown_images(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and ![another image](https://this.is.not.a.real.url)"
            )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("another image", "https://this.is.not.a.real.url")], matches)

    def test_onelink(self):
        matches = extract_markdown_links(
                "This is text with a [link](https://i.imgur.com/zjjcJKZ)"
            )
        self.assertListEqual([("link", "https://i.imgur.com/zjjcJKZ")], matches)

    def test_multlink(self):
        matches = extract_markdown_links(
                "This is text with a [link](https://i.imgur.com/zjjcJKZ) and [another link](https://this.is.not.a.real.url)"
            )
        self.assertListEqual([("link", "https://i.imgur.com/zjjcJKZ"), ("another link", "https://this.is.not.a.real.url")], matches)

    def test_image_and_link(self):
        matches_links = extract_markdown_links(
                "This is text with a [link](https://i.imgur.com/zjjcJKZ) and ![image](https://this.is.not.a.real.url.jpg)"
            )
        matches_images = extract_markdown_images(
                "This is text with a [link](https://i.imgur.com/zjjcJKZ) and ![image](https://this.is.not.a.real.url.jpg)"
            )
        self.assertListEqual([("link", "https://i.imgur.com/zjjcJKZ")], matches_links)
        self.assertListEqual([("image", "https://this.is.not.a.real.url.jpg")], matches_images)


    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https://i.imgur.com/zjjcJKZ) and another [second link](https://i.imgur.com/3elNhQu)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://i.imgur.com/3elNhQu"),
            ],
            new_nodes,
        )

    def test_split_links_and_images(self):
        node = TextNode(
            "This is text with a [link](https://this.is.a.link) and an ![image](https://this.is.an.image.png)",
            TextType.TEXT,
        )
        new_nodes_link = split_nodes_link([node])
        new_nodes_image = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://this.is.a.link"),
                TextNode(" and an ![image](https://this.is.an.image.png)", TextType.TEXT),
            ],
            new_nodes_link
        )
        self.assertListEqual(
            [
                TextNode("This is text with a [link](https://this.is.a.link) and an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://this.is.an.image.png"),
            ],
            new_nodes_image
        )

    def test_full_nodes1(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes_list = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes_list
        )

if __name__ == "__main__":
    unittest.main()
