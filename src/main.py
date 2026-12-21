import os
import shutil
import sys
from copystatic import copy_files_recursive
from gencontent import generate_page, generate_pages_recursive

def main():
    if len(sys.argv) >1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    if os.path.exists("docs"):
        shutil.rmtree("docs")

    copy_files_recursive("static","docs")
    #generate_page(from_path, template_path, dest_path):
    generate_pages_recursive("content","template.html","docs",basepath)
main()
