from a_textype import TextType
from b_textnode import TextNode
from b_htmlnode import HTMLNode

def main():
    node = HTMLNode("p","This is the value", [], {"href":"https://www.random.prout", "alt":"random link"})
    print(node)

main()