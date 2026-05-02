import unittest

from a_blocktype import BlockType
from c_blocktoblocktype import block_to_block_type

class TestBlockToBlockType(unittest.TestCase):
    def test_blocktype_Heading(self):
        self.assertEqual(block_to_block_type("# This is an heading block de niveau 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("## This is an heading block de niveau 2"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### This is an heading block de niveau 3"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("#### This is an heading block de niveau 4"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("##### This is an heading block de niveau 5"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### This is an heading block de niveau 6"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("####### This is not an heading block anymore"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("##This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("###This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("####This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#####This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("######This is not an heading block"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(" # This is not an heading block"), BlockType.PARAGRAPH)

    def test_blocktype_Code(self):
        self.assertEqual(block_to_block_type("""```
This is a block of code
```"""), 
        BlockType.CODE)
        self.assertEqual(block_to_block_type("""```
This is a block of code
This second ligne
```"""), 
        BlockType.CODE)
        self.assertEqual(block_to_block_type("""```
This is not a block of code```"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(""" ```
This is not a block of code
```"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""``
This is not a block of code
```"""), 
        BlockType.PARAGRAPH)

    def test_blocktype_Quote(self):
        self.assertEqual(block_to_block_type("> This is a block of quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("""> This is a block of quote
>This is another quote"""), 
        BlockType.QUOTE)
        self.assertEqual(block_to_block_type("""> This is not a block of quote
 >This is another not a quote"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(""" > This is not a block of quote
>This is another not a quote"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""> This is not a block of quote
This is another not a quote"""), 
        BlockType.PARAGRAPH)

    def test_blocktype_Unordered_list(self):
        self.assertEqual(block_to_block_type("- This is a block of unordered list"), BlockType.ULIST)
        self.assertEqual(block_to_block_type("""- This is a block of unordered list
- This is another item"""), 
        BlockType.ULIST)
        self.assertEqual(block_to_block_type("""- This is a block of unordered list
- This is another item
- This is a third item"""), 
        BlockType.ULIST)
        self.assertEqual(block_to_block_type("""-This is not a block of unordered list
- This is another item
- This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""- This is not a block of unordered list
-This is another item
- This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(""" - This is not a block of unordered list
- This is another item
- This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""- This is not a block of unordered list
- This is another item
This is a third item"""), 
        BlockType.PARAGRAPH)

    def test_blocktype_ordered_list(self):
        self.assertEqual(block_to_block_type("1. This is a block of ordered list"), BlockType.OLIST)
        self.assertEqual(block_to_block_type("""1. This is a block of unordered list
2. This is another item"""), 
        BlockType.OLIST)
        self.assertEqual(block_to_block_type("""1. This is a block of unordered list
2. This is another item
3. This is a third item"""), 
        BlockType.OLIST)
        self.assertEqual(block_to_block_type("""1.This is not a block of unordered list
2. This is another item
3. This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""1. This is not a block of unordered list
2.This is another item
3. This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(""" 1. This is not a block of unordered list
2. This is another item
3. This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""1. This is not a block of unordered list
2. This is another item
This is a third item"""), 
        BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("""1. This is not a block of unordered list
3. This is another item
4. This is a third item"""), 
        BlockType.PARAGRAPH)


        


if __name__ == "__main__":
    unittest.main()