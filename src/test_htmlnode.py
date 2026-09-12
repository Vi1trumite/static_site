import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq_basic(self):
        node = HTMLNode(None, None, None, {"bootdev": "https://www.boot.dev"})
        self.assertEqual(node.props_to_html(), ' bootdev="https://www.boot.dev"')


    def test_noteq_basic(self):
        node = HTMLNode(None, None, None, {"bootdev": "https://www.boot.dev"})
        self.assertNotEqual(node.props_to_html(), ' google="https://www.google.com"')


    def test_nothing(self):
        node = HTMLNode(None, None, None, None)
        self.assertEqual(node.props_to_html(), "")


    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")


    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello, world!")
        self.assertEqual(node.to_html(), "<a>Hello, world!</a>")


    def test_leaf_to_html_props(self):
        node = LeafNode("p", "I like turtles!", {"bootdev": "https://www.boot.dev"})
        self.assertEqual(node.to_html(), '<p bootdev="https://www.boot.dev">I like turtles!</p>')


    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")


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
    

if __name__ == "__main__":
    unittest.main()