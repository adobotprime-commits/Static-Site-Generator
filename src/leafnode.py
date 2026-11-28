from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None):
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value == None or self.value == "":
            raise ValueError("all leaf nodes must have a value")
        if self.tag == None or self.tag == "":
            return self.value
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self) -> str:
        output = "Output: "
        if self.tag != None:
            output += self.tag

        output += " Value: "
        if self.value != None:
            output += self.value

        output += f" Properties: {self.props_to_html()}"
        return output
