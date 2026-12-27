"""Publish the app and its anonymous trial pages. Never package user data."""
from pathlib import Path
import os
import re
import subprocess
from export_offline import export


def revision():
    sha = os.getenv("RENDER_GIT_COMMIT", "")
    if not sha and Path(".git").exists():
        try:
            sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        except (OSError, subprocess.CalledProcessError):
            pass
    return sha if re.fullmatch("[0-9a-f]{40}", sha) else "local"


def main():
    root = Path("public")
    root.mkdir(exist_ok=True)
    export()
    Path("BriefReady_Round_3.html").replace(root / "index.html")
    sha = revision()
    for folder, source in (("trial", "participant"), ("observer", "observer"), ("review", "review")):
        target = root / folder
        target.mkdir(exist_ok=True)
        page = Path("trial/web", source + ".html").read_text(encoding="utf-8")
        (target / "index.html").write_text(page.replace("__REVISION__", sha), encoding="utf-8")


if __name__ == "__main__":
    main()
