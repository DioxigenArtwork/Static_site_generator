import unittest

from a_textype import TextType
from b_textnode import TextNode
from c_splitnodesdelimiter import split_nodes_delimiter

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_bold_in_text(self):
        node1 = TextNode("This is a text with a **BOLD** word.", TextType.TEXT)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with a ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" word.", TextType.TEXT)
        ])

    def test_bold_in_text_onemore_text_node(self):
        node1 = TextNode("This is a text with a **BOLD** word.", TextType.TEXT)
        node2 = TextNode("This is a completely ordinary text.", TextType.TEXT)
        old_nodes = [node1, node2]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with a ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" word.", TextType.TEXT),
            TextNode("This is a completely ordinary text.", TextType.TEXT)
        ])

    def test_2_bold_in_text(self):
        node1 = TextNode("This is a text with a **BOLD** word and another **BOLD** word.", TextType.TEXT)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with a ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" word and another ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" word.", TextType.TEXT),
        ])

    def test_2_bold_in_text_succeding(self):
        node1 = TextNode("This is a text with **TWO****BOLD** words in a raw.", TextType.TEXT)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with ", TextType.TEXT),
            TextNode("TWO", TextType.BOLD),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" words in a raw.", TextType.TEXT),
        ])

    def test_bold_in_text_start(self):
        node1 = TextNode("**This** is a text starting boldly.", TextType.TEXT)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This", TextType.BOLD),
            TextNode(" is a text starting boldly.", TextType.TEXT),
        ])

    def test_bold_in_text_finish(self):
        node1 = TextNode("This is a text **finishing boldly.**", TextType.TEXT)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text ", TextType.TEXT),
            TextNode("finishing boldly.", TextType.BOLD),

        ])

    def test_bold_and_italic_in_text(self):
        node1 = TextNode("This is a text with a **BOLD** and an _italic_ word.", TextType.TEXT)
        old_nodes = [node1]
        mid_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(mid_nodes, "_", TextType.ITALIC)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with a ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" and an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word.", TextType.TEXT),
        ])

    def test_bold_in_text_hidden_in_italic(self):
        node1 = TextNode("This is a text with a **BOLD** word but it is hidden in an italic node", TextType.ITALIC)
        old_nodes = [node1]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is a text with a **BOLD** word but it is hidden in an italic node", TextType.ITALIC)
        ])
    
    def test_bold_in_text_bad_syntax(self):
        node1 = TextNode("This is a text with a **BOLD word but it's badly written.", TextType.TEXT)
        old_nodes = [node1]
        self.assertRaisesRegex(ValueError, "Bad markdown : Miss closing delimiter", lambda: split_nodes_delimiter(old_nodes, "**", TextType.BOLD))

if __name__ == "__main__":
    unittest.main()