"""Simple Flask blog app: list, add, update, and delete posts stored in JSON."""
from flask import Flask, render_template, request, redirect, url_for
import json
from pathlib import Path

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "blog_posts.json"

def load_posts():
    """Load all blog posts from the JSON storage file."""
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_posts(posts):
    """Persist the given list of blog posts to the JSON storage file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=4)

@app.route("/")
def index():
    """Render the homepage with all blog posts."""
    posts = load_posts()
    return render_template("index.html", posts=posts)

@app.route("/add", methods=["GET", "POST"])
def add():
    """Handle GET to show the form and POST to create a new blog post."""
    if request.method == "POST":
        posts = load_posts()
        new_id = max([p["id"] for p in posts], default=0) + 1
        author = request.form.get("author")
        title = request.form.get("title")
        content = request.form.get("content")
        new_post = {"id": new_id, "author": author, "title": title, "content": content}
        posts.append(new_post)
        save_posts(posts)
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    """Show prefilled form (GET) and update the post (POST)."""
    posts = load_posts()
    post = next((p for p in posts if p["id"] == post_id), None)
    if post is None:
        return "Post not found", 404

    if request.method == 'POST':
        post['title'] = request.form.get('title')
        post['author'] = request.form.get('author')
        post['content'] = request.form.get('content')
        save_posts(posts)
        return redirect(url_for('index'))

    return render_template('update.html', post=post)

@app.route("/delete/<int:post_id>")
def delete(post_id):
    """Delete a blog post by its unique integer ID and redirect to home."""
    posts = load_posts()
    posts = [post for post in posts if post["id"] != post_id]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=4)
    return redirect(url_for("index"))

@app.route('/like/<int:post_id>', methods=['POST'])
def like_post(post_id):
    """Increment the like count of a specific post."""
    posts = load_posts()
    for post in posts:
        if post["id"] == post_id:
            post["likes"] = post.get("likes", 0) + 1
            break
    save_posts(posts)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
