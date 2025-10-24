from flask import Flask, render_template
import json
from pathlib import Path

app = Flask(__name__)

DATA_FILE = Path(__file__).with_name("blog_posts.json")

def load_posts():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

@app.route("/")
def index():
    posts = load_posts()
    return render_template("index.html", posts=posts)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)

