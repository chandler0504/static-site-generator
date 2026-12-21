from tokenize import generate_tokens
import pathlib
from pathlib import Path
from block_markdown import BlockType, markdown_to_blocks,block_to_block_type
from block_markdown import markdown_to_html_node
import os

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            remove_tag =line[2:]
            remove_tag=remove_tag.strip()
            return remove_tag
    raise Exception("No title in markdown")

def generate_page(from_path, template_path, dest_path,basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        from_path_contents = f.read()
    with open(template_path) as g:
        template_path_contents = g.read()
    html_string_from = (markdown_to_html_node(from_path_contents)).to_html()
    title = extract_title(from_path_contents)
    content_into_template = template_path_contents.replace("{{ Title }}", title)
    content_into_template = content_into_template.replace("{{ Content }}", html_string_from)
    content_into_template = content_into_template.replace('href="/', f'href="{basepath}')
    content_into_template = content_into_template.replace('src="/', f'src="{basepath}')
    directory =os.path.dirname(dest_path)
    os.makedirs(directory,exist_ok=True)
    with open(dest_path,"w") as w:
        w.write(content_into_template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path,basepath):
    files_in_content = os.listdir(dir_path_content)
    for file in files_in_content:
        from_path = os.path.join(dir_path_content,file)
        dest_path = os.path.join(dest_dir_path,file)
        if os.path.isfile(from_path):
            dest_path = Path(dest_path).with_suffix(".html")
            generate_page(from_path,template_path,dest_path,basepath)
        else:
            generate_pages_recursive(from_path,template_path,dest_path,basepath)
