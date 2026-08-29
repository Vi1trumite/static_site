import unittest
from textnode import TextNode, TextType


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


if __name__ == "__main__":
    unittest.main()