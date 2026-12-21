import re
from textnode import TextNode,TextType
from delimiter import _walk_nodes

def extract_markdown_images(text):
    regex_patt = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(regex_patt, text)

def extract_markdown_links(text):
    regex_patt = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(regex_patt,text)

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    return _walk_nodes(old_nodes,delimiter,text_type,0)


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if not images:
            new_nodes.append(node)
            continue
        remaining= node.text
        for alt, url in images:
            separator = f"![{alt}]({url})"
            before,remaining = remaining.split(separator,1)
            if before:
                new_nodes.append(TextNode(before,TextType.TEXT))
            new_nodes.append(TextNode(alt,TextType.IMAGE,url))
        if remaining:
            new_nodes.append(TextNode(remaining,TextType.TEXT))
    return new_nodes





def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            new_nodes.append(node)
            continue
        remaining= node.text
        for label, url in links:
            separator = f"[{label}]({url})"
            before,remaining = remaining.split(separator,1)
            if before:
                new_nodes.append(TextNode(before,TextType.TEXT))
            new_nodes.append(TextNode(label,TextType.LINK,url))
        if remaining:
            new_nodes.append(TextNode(remaining,TextType.TEXT))
    return new_nodes

def text_to_textnodes(text):
    nodes = [TextNode(text,TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes,"**",TextType.BOLD)
    nodes = split_nodes_delimiter(nodes,"_",TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes,"`",TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
