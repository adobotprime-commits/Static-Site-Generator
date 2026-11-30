from enum import Enum
from platform import java_ver
from htmlnode import HTMLNode
from parentnode import ParentNode
from leafnode import LeafNode
from textnode import TextNode, TextType
from split_nodes import text_to_textnodes, text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH= "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = [block.strip() for block in markdown.split("\n\n")]
    for block in blocks:
        if block == "":
            blocks.remove(block)
    return blocks

def block_to_block_type(markdown_block: str) -> BlockType:
    if markdown_block[0] == '#' and markdown_block.strip("#")[0] == " " and markdown_block[6] != "#":
        return BlockType.HEADING

    if markdown_block[:4] == "```\n" and markdown_block[-3:] == "```":
        return BlockType.CODE

    lines = markdown_block.split("\n")
    not_quote = False
    not_unordered = False
    not_ordered = False
    for i in range(len(lines)):
        if lines[i][0] != ">":
            not_quote = True
        if lines[i][:2] != "- ":
            not_unordered = True
        if lines[i][0] != str(i+1) or lines[i][1:3] != ". ":
            not_ordered = True
    if not not_quote: return BlockType.QUOTE
    if not not_unordered: return BlockType.UNORDERED_LIST
    if not not_ordered: return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:
    block_list = markdown_to_blocks(markdown)
    child_list = [block_to_html_node(block) for block in block_list]
    return ParentNode("div", child_list)

def block_to_html_node(block: str) -> HTMLNode:
    type = block_to_block_type(block)
    match(type):
        case BlockType.PARAGRAPH:
            return ParentNode("p", text_to_children(block))
        case BlockType.CODE:
            return ParentNode("pre",[text_node_to_html_node(TextNode(block[4:-3], TextType.CODE))])
        case BlockType.HEADING:
            header_level = len(block.split(" ")[0])
            return ParentNode(f"h{header_level}", text_to_children(block[header_level+1:]))
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", text_to_list_children(block))
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", text_to_list_children(block))
        case BlockType.QUOTE:
            return ParentNode("blockquote", text_to_quote_children(block))
        case _:
            raise ValueError("invalid block type")


def text_to_children(text: str) -> list[HTMLNode]:
    text_list = text_to_textnodes(text)
    node_list = []
    for node in text_list:
        node_list.append(text_node_to_html_node(node))
    return node_list

def text_to_quote_children(text: str) -> list[HTMLNode]:
    text_list = text_to_textnodes(text.replace("> ", "").replace(">", ""))
    node_list = []
    for node in text_list:
        node_list.append(text_node_to_html_node(node))
    return node_list

def text_to_list_children(text: str) -> list[HTMLNode]:
    lines = text.split("\n")
    text_list = [text_to_textnodes(text.split(" ", 1)[1]) for text in lines]
    nodes_list = []
    for node in text_list:
        children = [text_node_to_html_node(subnode) for subnode in node]
        nodes_list.append(ParentNode("li", children))
    return nodes_list
