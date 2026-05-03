from a_blocktype import BlockType
from a_textype import TextType

from b_textnode import TextNode
from b_htmlnode import ParentNode

from c_markdowntoblocks import markdown_to_blocks
from c_blocktoblocktype import block_to_block_type
from c_textnodetohtmlnode import text_node_to_html_node
from c_texttochildren import text_to_children

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    div_children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        children = []
        tag = ""
        lines = block.split("\n")
        match block_type:
            case BlockType.PARAGRAPH:
                raw_text = " ".join(lines)
                children = text_to_children(raw_text)
                tag = "p"
            case BlockType.HEADING:
                raw_text = ""
                if block.startswith("# "):
                    raw_text = block[2:]
                    tag = "h1"
                elif block.startswith("## "):
                    raw_text = block[3:]
                    tag = "h2"
                elif block.startswith("### "):
                    raw_text = block[4:]
                    tag = "h3"
                elif block.startswith("#### "):
                    raw_text = block[5:]
                    tag = "h4"
                elif block.startswith("##### "):
                    raw_text = block[6:]
                    tag = "h5"
                elif block.startswith("###### "):
                    raw_text = block[7:]
                    tag = "h6"
                children = text_to_children(raw_text)
            case BlockType.CODE:
                raw_text = block[3:-3]
                if raw_text[0] == "\n":
                    raw_text = raw_text[1:]
                grandchildren = [text_node_to_html_node(TextNode(raw_text, TextType.TEXT))]
                children = [ParentNode("code",grandchildren)]
                tag = "pre"
            case BlockType.QUOTE:
                tag = "blockquote"
                i = 1
                for line in lines:
                    raw_text = line[1:].strip()
                    if i != len(lines):
                        raw_text += "\n"
                    current_children = text_to_children(raw_text)
                    children.extend(current_children)
                    i += 1
            case BlockType.ULIST:
                tag = "ul"
                for line in lines:
                    raw_text = line[2:]
                    grandchildren = text_to_children(raw_text)
                    children.append(ParentNode("li", grandchildren))
            case BlockType.OLIST:
                tag = "ol"
                for line in lines:
                    raw_text = line[1:]
                    while raw_text[0] != ".":
                        raw_text = raw_text[1:]
                    raw_text = raw_text[2:]
                    grandchildren = text_to_children(raw_text)
                    children.append(ParentNode("li", grandchildren))
            case _:
                raise ValueError("Unexpected block type")
        div_children.append(ParentNode(tag, children))
    return ParentNode("div", div_children)
