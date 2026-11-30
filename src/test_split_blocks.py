import unittest
from split_blocks import markdown_to_blocks,block_to_block_type, BlockType

class Test_Split_Nodes(unittest.TestCase):

    def test_markdown_to_blocks(self):
            md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is **bolded** paragraph",
                    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                    "- This is a list\n- with items",
                ],
            )

    def test_markdown_to_blocks_with_extra_space(self):
            md = """
    This is a paragraph


      This is another paragraph



       This is a **bolded** paragraph

    """
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is a paragraph",
                    "This is another paragraph",
                    "This is a **bolded** paragraph",
                ],
            )

    def test_block_type_heading(self):
            block = """# This is a heading
            with two lines"""
            block2 = """### This is a level 3 heading"""
            block3 = """######## This is not a heading"""
            block4 = """#This also is not a heading"""
            block5 = """This is just a paragraph"""

            result1 = block_to_block_type(block)
            result2 = block_to_block_type(block2)
            result3 = block_to_block_type(block3)
            result4 = block_to_block_type(block4)
            result5 = block_to_block_type(block5)
            self.assertEqual(
                [
                    result1,
                    result2,
                    result3,
                    result4,
                    result5,
                ],
                [
                    BlockType.HEADING,
                    BlockType.HEADING,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                ],
            )
    def test_block_type_code(self):
            block = """```
            This is a basic codeblock```"""
            block2 = """```
            This is a multiline
            codeblock
            ```"""
            block3 = """```
            This is not a codeblock"""
            block4 = """```also not a codeblock```"""
            block5 = """``
            also not a codeblock``"""

            result1 = block_to_block_type(block)
            result2 = block_to_block_type(block2)
            result3 = block_to_block_type(block3)
            result4 = block_to_block_type(block4)
            result5 = block_to_block_type(block5)
            self.assertEqual(
                [
                    result1,
                    result2,
                    result3,
                    result4,
                    result5,
                ],
                [
                    BlockType.CODE,
                    BlockType.CODE,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                ],
            )

    def test_block_type_quote(self):
            block = """>This is a quote"""
            block2 = """>This is a multiline quote
>This is the second line
> and there's a third"""
            block3 = """ >This is not a quote"""
            block4 = """< This is not a quote"""
            block5 = """This is just a paragraph >"""

            result1 = block_to_block_type(block)
            result2 = block_to_block_type(block2)
            result3 = block_to_block_type(block3)
            result4 = block_to_block_type(block4)
            result5 = block_to_block_type(block5)
            self.assertEqual(
                [
                    result1,
                    result2,
                    result3,
                    result4,
                    result5,
                ],
                [
                    BlockType.QUOTE,
                    BlockType.QUOTE,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                ],
            )

    def test_block_type_unordered(self):
            block = """- This is an unordered list"""
            block2 = """- This is a multiline
- unordered list
-  as you can see"""
            block3 = """ -This is not an unordered list"""
            block4 = """- This also is not
            an unordered list"""
            block5 = """This is just a paragraph -"""

            result1 = block_to_block_type(block)
            result2 = block_to_block_type(block2)
            result3 = block_to_block_type(block3)
            result4 = block_to_block_type(block4)
            result5 = block_to_block_type(block5)
            self.assertEqual(
                [
                    result1,
                    result2,
                    result3,
                    result4,
                    result5,
                ],
                [
                    BlockType.UNORDERED_LIST,
                    BlockType.UNORDERED_LIST,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                ],
            )

    def test_block_type_ordered(self):
            block = """1. This is an ordered list"""
            block2 = """1. This is a multiline
2. ordered list
3. as you can see"""
            block3 = """2. This is not an ordered list"""
            block4 = """5.This also is not an ordered list"""
            block5 = """1. This is also
            3. not an ordered
            3. list"""

            result1 = block_to_block_type(block)
            result2 = block_to_block_type(block2)
            result3 = block_to_block_type(block3)
            result4 = block_to_block_type(block4)
            result5 = block_to_block_type(block5)
            self.assertEqual(
                [
                    result1,
                    result2,
                    result3,
                    result4,
                    result5,
                ],
                [
                    BlockType.ORDERED_LIST,
                    BlockType.ORDERED_LIST,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                    BlockType.PARAGRAPH,
                ],
            )

if __name__ == "__main__":
    unittest.main()
