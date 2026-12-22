from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)

# Database and collection
db = client["FlaskDB"]
collection = db["students"]


# TASK 1: JSON API Route
@app.route('/api')
def get_data():
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# TASK 2: Display Frontend Form
@app.route('/')
def home():
    return render_template('index.html')


# TASK 2: Submit Form Data
@app.route('/submit', methods=['POST'])
def submit():

    name = request.form.get('name')
    email = request.form.get('email')
    age = request.form.get('age')

    try:
        # Check MongoDB connection
        client.admin.command('ping')

        # Insert data into MongoDB
        student_data = {
            "name": name,
            "email": email,
            "age": int(age)
        }

        collection.insert_one(student_data)

        # Redirect to success page
        return render_template('success.html')

    except Exception as e:
        # Display error on the same form page
        return render_template(
            'index.html',
            error=str(e)
        )


if __name__ == '__main__':
    app.run(debug=True)

    