"""Build the same single-page interface used by Streamlit, without starting a server."""
import ast
from pathlib import Path

def export():
    source = Path(__file__).with_name("streamlit_app.py")
    tree = ast.parse(source.read_text(encoding="utf-8"))
    document = next(ast.literal_eval(node.value) for node in tree.body
                    if isinstance(node, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == "DOCUMENT" for t in node.targets))
    if not document.startswith("<!doctype html>"):
        raise ValueError("Expected a complete HTML document")
    output = Path("BriefReady_Round_3.html")
    with output.open("w", encoding="utf-8", newline="") as handle:
        handle.write(document)
    print(output.resolve())

if __name__ == "__main__":
    export()
