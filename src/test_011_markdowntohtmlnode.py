import unittest

from c_markdowntohtmlnode import markdown_to_html_node

class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )


    def test_titles(self):
        md = """
# **Title level 1**

## _Title level 2_

### Title level 3

#### Title level 4

##### Title level 5

###### Title level 6

####### Fancy paragraph        

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1><b>Title level 1</b></h1><h2><i>Title level 2</i></h2><h3>Title level 3</h3><h4>Title level 4</h4><h5>Title level 5</h5><h6>Title level 6</h6><p>####### Fancy paragraph</p></div>",
        )

    def test_quotes(self):
        md = """
>A quote

> Another quote
> With a second line

>Another quote
> With mismatch lines
> But who work anyway

> A weirdly
Structured
> Text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>A quote</blockquote><blockquote>Another quote\nWith a second line</blockquote><blockquote>Another quote\nWith mismatch lines\nBut who work anyway</blockquote><p>> A weirdly Structured > Text</p></div>",
        )

    def test_ulist(self):
        md = """
- a single **item**


- an item
- _another item_
- a third item

- thing
-another thing
- in a weird paragraphe


"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>a single <b>item</b></li></ul><ul><li>an item</li><li><i>another item</i></li><li>a third item</li></ul><p>- thing -another thing - in a weird paragraphe</p></div>",
        )

    def test_olist(self):
        md = """
1. a single **item**


1. an item
2. _another item_
3. a third item

1. thing
2.another thing
3. in a weird paragraphe

1. another
3. weird thing
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>a single <b>item</b></li></ol><ol><li>an item</li><li><i>another item</i></li><li>a third item</li></ol><p>1. thing 2.another thing 3. in a weird paragraphe</p><p>1. another 3. weird thing</p></div>",
        )

if __name__ == "__main__":
    unittest.main()

    