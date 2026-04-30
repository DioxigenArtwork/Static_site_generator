import unittest

from b_htmlnode import HTMLNode, LeafNode

class TestHTMLNode_props_to_html(unittest.TestCase):
    def test_props_to_html_blank(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_one_element(self):
        node = HTMLNode(props={"href": "random.prout"})
        self.assertEqual(node.props_to_html(), " href=\"random.prout\"")

    def test_props_to_html_two_elements(self):
        node = HTMLNode(props={"href": "random.prout", "alt":"A random text"})
        self.assertEqual(node.props_to_html(), " href=\"random.prout\" alt=\"A random text\"")

class TestLeafNode_to_html(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Hello, world!", {"href":"random.prout"})
        self.assertEqual(node.to_html(), "<a href=\"random.prout\">Hello, world!</a>")

    def test_leaf_to_html_link_two_args(self):
        node = LeafNode("a", "Hello, world!", {"href":"random.prout", "alt":"some random link"})
        self.assertEqual(node.to_html(), "<a href=\"random.prout\" alt=\"some random link\">Hello, world!</a>")

    def test_leaf_to_html_raw(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_to_html_errorvalue(self):
        node = LeafNode("a", None)
        self.assertRaisesRegex(ValueError, "Leaf node without contents",lambda: node.to_html())


if __name__ == "__main__":
    unittest.main()