from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

tasks = []

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Python Todo App</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            margin: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            width: 500px;
            margin: auto;
            border-radius: 10px;
        }
        input {
            padding: 10px;
            width: 70%;
        }
        button {
            padding: 10px;
        }
        li {
            margin: 10px 0;
        }
        a {
            color: red;
            margin-left: 15px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Python Todo Application</h2>

        <form method="POST" action="/add">
            <input type="text" name="task" placeholder="Enter new task" required>
            <button type="submit">Add Task</button>
        </form>

        <h3>Tasks</h3>
        <ul>
            {% for task in tasks %}
                <li>
                    {{ task }}
                    <a href="/delete/{{ loop.index0 }}">Delete</a>
                </li>
            {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect("/")

@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)