# Week 8 - Flask Personal Blog
# Author: Shrey Aman

from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

posts = []

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Personal Blog</title>
</head>
<body>
    <h1>My Personal Blog</h1>
    <form method="post">
        <input type="text" name="title" placeholder="Post Title" required><br><br>
        <textarea name="content" placeholder="Post Content" required></textarea><br><br>
        <button type="submit">Add Post</button>
    </form>
    <hr>
    {% for post in posts %}
        <h2>{{ post.title }}</h2>
        <p>{{ post.content }}</p>
        <hr>
    {% endfor %}
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        posts.append({
            "title": request.form["title"],
            "content": request.form["content"]
        })
        return redirect(url_for("home"))
    return render_template_string(HTML, posts=posts)

if __name__ == "__main__":
    app.run(debug=True)
