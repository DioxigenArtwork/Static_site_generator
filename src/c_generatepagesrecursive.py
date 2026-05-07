import os

from c_generatepage import generate_page

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    content = os.listdir(dir_path_content)
    for element in content:
        element_content_path = os.path.join(dir_path_content, element)
        if os.path.isfile(element_content_path):
            element_dest_path = os.path.join(dest_dir_path, element.replace(".md",".html"))
            generate_page(element_content_path, template_path, element_dest_path, basepath)
        elif os.path.isdir(element_content_path):
            element_dest_path = os.path.join(dest_dir_path, element)
            generate_pages_recursive(element_content_path, template_path, element_dest_path, basepath)