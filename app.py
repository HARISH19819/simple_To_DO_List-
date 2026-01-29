from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
tasks = db["tasks"]

@app.route("/")
def index():
    all_tasks = list(tasks.find())
    return render_template("index.html", tasks=all_tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]
    if title.strip():
        tasks.insert_one({
            "title": title,
            "completed": False
        })
    return redirect(url_for("index"))

@app.route("/toggle/<id>")
def toggle_task(id):
    task = tasks.find_one({"_id": ObjectId(id)})
    tasks.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"completed": not task["completed"]}}
    )
    return redirect(url_for("index"))

@app.route("/delete/<id>")
def delete_task(id):
    tasks.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("index"))

@app.route("/edit/<id>", methods=["POST"])
def edit_task(id):
    new_title = request.form["new_title"]
    tasks.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"title": new_title}}
    )
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
