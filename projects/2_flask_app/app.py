from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello bro, This app will run in a container!'

@app.route('/about')
def about():
    return 'This is a simple Flask app running in a Docker container.'  

@app.route('/contact')
def contact():  
    return 'Contact us at: ABC'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
