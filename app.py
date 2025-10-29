from flask import Flask, render_template, request, jsonify
from jinja2 import Environment, FileSystemLoader
from dotenv import load_dotenv
import os
import requests

# Load environment variables from .env
load_dotenv()

# Read variables
model_enpoint = os.getenv("MODEL_ENPOINT")

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html', title="Home Page")

@app.route('/about')
def about():
    return render_template('about.html', title="About Us")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    message = ""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = f"Thanks {name}, we’ll reach out to you at {email} soon!"
    return render_template('contact.html', title="Contact Us", message=message)

@app.route('/iris')
def iris():
    return render_template('iris.html', title="Make prediction")

@app.route('/api/predict', methods=['POST'])
def make_prediction():
    # print(request.get_json())
    api_url = f"{model_enpoint}" # Change Model endpoint in .env file
    try:
        response = requests.post(api_url, json=request.get_json())
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
        data = response.json()
        print(jsonify(data))
        # return jsonify(data)
        return data
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500
    

if __name__ == '__main__':
    ### uncomment if encount error xxxx.html not found ###
    # app.jinja_loader = FileSystemLoader(app.template_folder)
    # app.jinja_loader = FileSystemLoader(app.static_folder)
    app.run()
