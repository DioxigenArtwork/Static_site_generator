from c_texttotextnodes import text_to_textnodes
from c_textnodetohtmlnode import text_node_to_html_node

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes
