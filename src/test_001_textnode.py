import unittest

from a_textype import TextType
from b_textnode import TextNode


class TestTextNode(unittest.TestCase):
    def test_eq_text_and_texttype(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_text_texttype_and_None(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_text_texttype_and_url(self):
        node = TextNode("This is a text node", TextType.LINK, "https://Random.prout")
        node2 = TextNode("This is a text node", TextType.LINK, "https://Random.prout")
        self.assertEqual(node, node2)

    def test_noteq_text(self):
        node = TextNode("This is a text node", TextType.LINK, "https://Random.prout")
        node2 = TextNode("This is another text node", TextType.LINK, "https://Random.prout")
        self.assertNotEqual(node, node2)

    def test_noteq_texttype(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://Random.prout")
        node2 = TextNode("This is a text node", TextType.LINK, "https://Random.prout")
        self.assertNotEqual(node, node2)

    def test_noteq_url_vs_none(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://Random.prout")
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_noteq_url_diff(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://Random.prout")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://fandom.prout")
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()