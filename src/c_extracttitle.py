from c_markdowntoblocks import markdown_to_blocks

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    if blocks[0].startswith("# "):
        return blocks[0][2:].strip()
    raise Exception("Bad page structure : Absent Title")