from enum import Enum
from htmlnode import HTMLNode,ParentNode
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import text_to_textnodes


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown):
    block1 = markdown.split("\n\n")
    filtered_blocks = []
    for block in block1:
        block = block.strip()
        if not block:
            continue
        filtered_blocks.append(block)
    return filtered_blocks

def block_to_block_type(block)->BlockType:
    lines = block.split("\n")
    if block.startswith(("# ","## ","### ","#### ","##### ","###### ")):
        return BlockType.HEADING
    if len(lines)>1 and lines[0]=="```" and lines[-1]=="```":
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i=1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i+=1
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    html = []
    for block in blocks:
        block_type = block_to_block_type(block)
        #class HTMLNode():def __init__(self, tag=None, value=None, children=None, props=None):
        if block_type == BlockType.PARAGRAPH:
            lines = block.replace("\n"," ")
            children = text_to_children(lines)
            node = ParentNode("p", children)
            html.append(node)
        if block_type == BlockType.HEADING:
            leading_hash = block.split(" ",1)
            children = text_to_children(leading_hash[1])
            node = ParentNode(f"h{len(leading_hash[0])}",children)
            html.append(node)
        if block_type == BlockType.CODE:
            lines = block.split("\n")
            code = "\n".join(lines[1:-1])
            code  += "\n"
            text_node = TextNode(code,TextType.TEXT)
            content_node = text_node_to_html_node(text_node)
            code_node = ParentNode("code",[content_node])
            pre_node = ParentNode("pre",[code_node])
            html.append(pre_node)
        if block_type == BlockType.QUOTE:
            lines = block.split("\n")
            new_lines = []
            for line in lines:
                new_lines.append(line[2:])
            text =" ".join(new_lines)
            children = text_to_children(text)
            node = ParentNode("blockquote", children)
            html.append(node)
        if block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            items = []
            for line in lines:
                text= line[2:]
                children = text_to_children(text)
                items.append(ParentNode("li",children))
            ul_node = ParentNode("ul",items)
            html.append(ul_node)
        if block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            items = []
            for line in lines:
                text= line[(line.find(" ")+1):]
                children = text_to_children(text)
                items.append(ParentNode("li",children))
            ol_node = ParentNode("ol",items)
            html.append(ol_node)
    return ParentNode(tag="div",children=html)

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    return html_nodes
