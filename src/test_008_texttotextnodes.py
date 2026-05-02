import unittest

from a_textype import TextType
from b_textnode import TextNode
from c_texttotextnodes import text_to_textnodes

class Test_Text_to_textnodes(unittest.TestCase):
    def test_everything(self):
        node = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        self.assertEqual(node, [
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
        ])

    def test_simpletext(self):
        node = text_to_textnodes("This is a really normal text.")
        self.assertEqual(node, [TextNode("This is a really normal text.", TextType.TEXT)])


    def test_everything_in_a_raw(self):
        node = text_to_textnodes("This is **text with an **_italic word and a _`code block and an `![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg)[link](https://boot.dev)")
        self.assertEqual(node, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text with an ", TextType.BOLD),
            TextNode("italic word and a ", TextType.ITALIC),
            TextNode("code block and an ", TextType.CODE),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])


if __name__ == "__main__":
    unittest.main()