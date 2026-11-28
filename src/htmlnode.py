
class HTMLNode:

    def __init__(self, tag: str | None = None, value: str | None = None, children: list | None = None, props: dict | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props != None and len(self.props) > 0:
            output: str = ""
            for item in self.props:
                output += f' {item}="{self.props[item]}"'
            return output
        return ""

    def __repr__(self) -> str:
        output = "Output: "
        if self.tag != None:
            output += self.tag

        output += " Value: "
        if self.value != None:
            output += self.value

        output += " Children: "
        if self.children != None and len(self.children) > 0:
            for child in self.children:
                output += repr(child) + " |\n"

        output += f" Properties: {self.props_to_html()}"
        return output
