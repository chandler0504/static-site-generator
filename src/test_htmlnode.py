import unittest
from htmlnode import HTMLNode,LeafNode,ParentNode


class TestHtmlNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(tag="a",value="link",children=None,props={"href": "https://www.google.com"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com"')

    def test_node_tag(self):
        node = HTMLNode("p","text in paragraph")
        self.assertIs(node.tag,"p")

    def test_node_value(self):
        node = HTMLNode("p","text in paragraph")
        self.assertIs(node.value,"text in paragraph")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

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
