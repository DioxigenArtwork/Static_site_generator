def markdown_to_blocks(markdown):
    splitted = markdown.split("\n\n")
    blocks = []
    for block in splitted:
        if block == "":
            continue
        if block[0] == "\n":
            block = block[1:]
        if block == "":
            continue
        block = block.strip()
        blocks.append(block)
    return blocks