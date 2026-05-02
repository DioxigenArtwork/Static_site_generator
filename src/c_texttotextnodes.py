from a_textype import TextType
from b_textnode import TextNode
from c_splitnodesdelimiter import split_nodes_bold,split_nodes_italic, split_nodes_code
from c_splitimagesandlinks import split_nodes_image, split_nodes_link

def text_to_textnodes(text):
    return split_nodes_link(
        split_nodes_image(
            split_nodes_code(
                split_nodes_italic(
                    split_nodes_bold(
                        [TextNode(text, TextType.TEXT)]
                    )
                )
            )
        )
    )