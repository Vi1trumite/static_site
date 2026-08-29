import unittest
from htmlnode import HTMLNode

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
    

if __name__ == "__main__":
    unittest.main()