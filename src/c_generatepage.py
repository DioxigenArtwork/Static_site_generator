import os

from c_markdowntohtmlnode import markdown_to_html_node
from c_extracttitle import extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}...")
    markdown_content = read_file(from_path)
    template = read_file(template_path)
    content = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)
    page_content = template.replace("{{ Title }}", title).replace("{{ Content }}", content).replace("href=\"/",f"href=\"{basepath}").replace("src=\"/",f"src=\"{basepath}")
    dirs_path = os.path.dirname(dest_path)
    os.makedirs(dirs_path, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(page_content)


def read_file(path):
    with open(path) as f :
        return f.read()