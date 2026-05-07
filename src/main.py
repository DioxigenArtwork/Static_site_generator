import os
import sys

from c_copystatic import copy_directory
from c_generatepagesrecursive import generate_pages_recursive

def main():
    if len(sys.argv) > 1 : 
        basepath = sys.argv[1]
    else:
        basepath = "/"
    print(f"basepath : {basepath}")
    copy_directory("static", "public")
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()