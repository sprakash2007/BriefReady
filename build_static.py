"""Publish only the app, task and empty observer form to public/."""
from pathlib import Path
from shutil import copyfile
from export_offline import export

def main():
    root = Path("public")
    root.mkdir(exist_ok=True)
    export()
    Path("BriefReady_Round_3.html").replace(root / "index.html")
    for folder, source in (("trial", "participant"), ("observer", "observer")):
        target = root / folder
        target.mkdir(exist_ok=True)
        copyfile(Path("trial/web") / (source + ".html"), target / "index.html")

if __name__ == "__main__":
    main()
