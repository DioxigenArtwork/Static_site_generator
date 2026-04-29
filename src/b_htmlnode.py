class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
    
    def to_html(self):
        raise NotImplementedError("This children of the HTMLNode class not have a to_html method implemented yet.")

    def props_to_html(self):
        formatted_props = ""
        if self.props:
            for key in self.props:
                formatted_props += f" {key}=\"{self.props[key]}\""
        return formatted_props
