import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("Malicious actor posing as a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)


    def test_type_not_eq(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.IMAGE)
        self.assertNotEqual(node, node2)


    def test_url_not_eq(self):
        node = TextNode("URL test", TextType.LINK, "https://www.aimanager.org")
        node2 = TextNode("URL test", TextType.LINK, "https://www.aimanager.com")
        self.assertNotEqual(node, node2)


    def test_url_eq(self):
        node = TextNode("URL test", TextType.LINK, "https://www.aimanager.org")
        node2 = TextNode("URL test", TextType.LINK, "https://www.aimanager.org")
        self.assertEqual(node, node2)


    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_node_to_html_node_bold(self):
        node = TextNode("This is Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is Bold text")


    def test_text_node_to_html_node_italic(self):
        node = TextNode("This is Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is Italic text")


    def test_text_node_to_html_node_code(self):
        node = TextNode("This is Code", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is Code")


    def test_text_node_to_html_node_link(self):
        node = TextNode("This is a Link", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a Link")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})


    def test_text_node_to_html_node_image(self):
        node = TextNode("This is an Image", TextType.IMAGE, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.boot.dev", "alt": "This is an Image"})

if __name__ == "__main__":
    unittest.main()