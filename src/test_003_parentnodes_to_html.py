import unittest

from b_htmlnode import ParentNode, LeafNode

class ParentNode_to_html(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_children_withprops(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"random": "some random prop"})
        self.assertEqual(parent_node.to_html(), "<div random=\"some random prop\"><span>child</span></div>")

    def test_to_html_with_two_children(self):
        child_node = LeafNode("span", "child")
        child_node2 = LeafNode("i","second child")
        parent_node = ParentNode("div", [child_node, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span><i>second child</i></div>")

    def test_to_html_with_greatgrandchildren(self):
        greatgrandchild_node = LeafNode("i","This is a really interesting quote")
        grandchild_node = ParentNode("quote", [greatgrandchild_node])
        child_node = ParentNode("span", [grandchild_node])
        second_child_node = LeafNode(None, "This is a raw remark")
        parent_node = ParentNode("div", [child_node, second_child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><quote><i>This is a really interesting quote</i></quote></span>This is a raw remark</div>",
        )

if __name__ == "__main__":
    unittest.main()