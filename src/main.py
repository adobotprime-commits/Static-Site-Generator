from textnode import TextNode, TextType
from split_blocks import markdown_to_html_node
from htmlnode import HTMLNode
import os, shutil, re, sys

def main():
    basepath = sys.argv[1]
    if basepath == "":
        basepath = "/"

    copy_dir_contents("/home/Helix15/python/Static-Site-Generator/static", "/home/Helix15/python/Static-Site-Generator/docs")

    recursive_page_gen(
        "/home/Helix15/python/Static-Site-Generator/content",
        "/home/Helix15/python/Static-Site-Generator/template.html",
        "/home/Helix15/python/Static-Site-Generator/docs",
        basepath
    )


def copy_dir_contents(input_path: str, output_path: str) -> None:
    if os.path.exists(output_path):
        shutil.rmtree(output_path)
    os.mkdir(output_path)
    if not os.path.exists(input_path):
        raise ValueError("input path does not exist")
    for item in os.listdir(input_path):
        item_input_path = os.path.join(input_path, item)
        item_output_path = os.path.join(output_path, item)
        if os.path.isfile(item_input_path):
            shutil.copy(item_input_path, item_output_path)
        else:
            copy_dir_contents(item_input_path, item_output_path)

def extract_title(markdown: str) -> str:
    return re.findall(r"#(.*?)\n", markdown)[0].strip()

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    from_text = ""
    template_text = ""
    with open(from_path, "r", encoding="utf-8") as f:
        from_text = f.read()
    with open(template_path, "r", encoding="utf-8") as f:
        template_text = f.read()
    html = markdown_to_html_node(from_text).to_html()
    title = extract_title(from_text)
    full_page = template_text.replace("{{ Title }}", f"{title}").replace("{{ Content }}", f"{html}").replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    if not os.path.exists(os.path.dirname(dest_path)):
        os.makedirs(os.path.dirname(dest_path))
    with open(dest_path, "w") as f:
        f.write(full_page)

def recursive_page_gen(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str):
    for path in os.listdir(dir_path_content):
        if os.path.isfile(os.path.join(dir_path_content, path)):
            generate_page(os.path.join(dir_path_content, path), template_path, os.path.join(dest_dir_path, path.replace(".md", ".html")), basepath)
        else:
            recursive_page_gen(os.path.join(dir_path_content, path), template_path, os.path.join(dest_dir_path, path), basepath)
main()
