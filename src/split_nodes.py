from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode

import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
        elif delimiter in old_node.text:
            new_texts = old_node.text.split(delimiter)
            if len(new_texts)%2 == 0:
                exceptionstring = f"invalid {delimiter} count, {len(new_texts) - 1}, in the string: {old_node.text}"
                raise Exception(exceptionstring)
            for i in range(len(new_texts)):
                if new_texts[i] == "":
                    pass
                elif i%2 != 0:
                    new_nodes.append(TextNode(new_texts[i], text_type))
                else:
                    new_nodes.append(TextNode(new_texts[i], TextType.TEXT))
        else:
            new_nodes.append(old_node)
    return new_nodes

def extract_markdown_images(text: str) -> list[tuple]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text) #break string into each image reference, no nested [] or ()

def extract_markdown_links(text: str) -> list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text) #break string into each link reference (can't have a ! in front)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        images_list = extract_markdown_images(node.text)
        if len(images_list) == 0 or node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        curr_string = node.text
        for image in images_list:
            temp_list = curr_string.split(f"![{image[0]}]({image[1]})", 1)
            if len(temp_list) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if temp_list[0] != "":
                new_nodes.append(TextNode(temp_list[0], TextType.TEXT))
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            curr_string = temp_list[-1]
        if curr_string != "":
            new_nodes.append(TextNode(curr_string, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        links_list = extract_markdown_links(node.text)
        if len(links_list) == 0 or node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        curr_string = node.text
        for link in links_list:
            temp_list = curr_string.split(f"[{link[0]}]({link[1]})", 1)
            if len(temp_list) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if temp_list[0] != "":
                new_nodes.append(TextNode(temp_list[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            curr_string = temp_list[-1]
        if curr_string != "":
            new_nodes.append(TextNode(curr_string, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text) -> list[TextNode]:
    bold_list = split_nodes_delimiter([TextNode(text, TextType.TEXT)], "**", TextType.BOLD)
    italic_list = split_nodes_delimiter(bold_list, "_", TextType.ITALIC)
    code_list = split_nodes_delimiter(italic_list, "`", TextType.CODE)
    image_list = split_nodes_image(code_list)
    full_list = split_nodes_link(image_list)
    return full_list
