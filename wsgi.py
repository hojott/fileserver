import json
from flask import Flask, send_from_directory, render_template, redirect

ALIAS_FILE = "/data/aliases.json"
TEMPLATE_DIR = "/data/templates/"
FILE_DIR = "/data/files/"

app = Flask(__name__)


def get_aliases() -> dict:
    """
    {
        "cv": "cv.pdf",
        "resume": "resume.pdf"
    }
    """
    with open(ALIAS_FILE, 'r') as f:
        lines = f.readlines()

    aliases = json.loads(" ".join(lines))
    if aliases is not None:
        return aliases
    else:
        return {}

@app.route("/<filename>")
def serve_file(filename):

    aliases = get_aliases()

    filename = aliases.get(filename, filename)
    
    try:
        return send_from_directory(FILE_DIR, filename)
    except Exception:
        return "File not found!", 404

@app.route("/")
def index():
    return redirect("https://www.kussi.fi")

if __name__ == '__main__':
    app.run(debug=True)

