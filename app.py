from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
from dotenv import load_dotenv

import json
import os
import traceback

load_dotenv()

app = Flask(__name__)

MONGO_URL = os.getenv("MONGO_URL")
client = MongoClient(MONGO_URL)

client.admin.command("ping")
print("MongoDB connected successfully!")

database = client["flask_db"]
collection = database["users"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api")
def api():
    with open("data.json","r") as file:
        data = json.load(file)

        return jsonify(data)

@app.route("/form")
def form():
    return render_template("index.html")

import traceback

@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]

        data = {
            "name": name,
            "email": email,
            "course": course
        }

        collection.insert_one(data)

        return render_template("success.html")

    except Exception as error:
        # This will print the exact full error in your terminal window
        traceback.print_exc()
        return render_template(
            "index.html",
            error=str(error)
        )


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    try:
        item_name = request.form.get("itemName")
        item_description = request.form.get("itemDescription")

        todo_data = {
            "itemName": item_name,
            "itemDescription": item_description
        }

        todo_collection = database["todo_items"]
        todo_collection.insert_one(todo_data)

        return jsonify({
            "message": "To-Do item submitted successfully!"
        }), 201

    except Exception as error:
        traceback.print_exc()
        return jsonify({
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)