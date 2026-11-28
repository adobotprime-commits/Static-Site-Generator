from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: dict | None = None):
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag == None:
            raise ValueError("all parent nodes must have a tag")
        if self.children == None or len(self.children) == 0:
            raise ValueError("all parent nodes must have children")

        children_to_html = "".join(child.to_html() for child in self.children)
        return f'<{self.tag}{self.props_to_html()}>{children_to_html}</{self.tag}>'
