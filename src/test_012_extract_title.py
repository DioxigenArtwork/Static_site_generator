import unittest

from c_extracttitle import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_simple(self):
        md = "# This is a Title"
        title = extract_title(md)
        self.assertEqual(title, "This is a Title")
    
    def test_extract_two_block(self):
        md = """# This is a Title

This is a  mere paragraph"""
        title = extract_title(md)
        self.assertEqual(title, "This is a Title")
    
    def test_extract_one_block_no_title(self):
        md = """This is a not a Title"""
        self.assertRaisesRegex(Exception, "Bad page structure : Absent Title",lambda: extract_title(md))

    def test_extract_two_block_title_after(self):
        md = """This is a not a Title

# This could have been a title"""
        self.assertRaisesRegex(Exception, "Bad page structure : Absent Title",lambda: extract_title(md))

    def test_extract_title_bad_heading(self):
        md = """### This is a not a Title"""
        self.assertRaisesRegex(Exception, "Bad page structure : Absent Title",lambda: extract_title(md))
if __name__ == "__main__":
    unittest.main()