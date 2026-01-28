from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Dockerized Flask!"

@app.route('/about')
def about():
    return "This is a simple Flask app running inside a Docker container."

@app.route('/contact')
def contact():
    return "Contact us at contact@example.com"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)