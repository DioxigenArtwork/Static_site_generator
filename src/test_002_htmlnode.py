import unittest

from b_htmlnode import HTMLNode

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

if __name__ == "__main__":
    unittest.main()