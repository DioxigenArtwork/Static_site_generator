import unittest

from c_regexextracts import extract_markdown_images, extract_markdown_links

class TestRegexExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with an [links](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("links", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links_but_image(self):
        matches = extract_markdown_links(
            "This is text with an ![links](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)

    def test_extract_markdown_2images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![image2](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("image2", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_2links(self):
        matches = extract_markdown_links(
            "This is text with an [links](https://i.imgur.com/zjjcJKZ.png) and [another links](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("links", "https://i.imgur.com/zjjcJKZ.png"), ("another links", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_image_but_link(self):
        matches = extract_markdown_images(
            "This is text with an [image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)

    
if __name__ == "__main__":
    unittest.main()