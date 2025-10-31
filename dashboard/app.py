from flask import Flask, render_template
import os

# Get the absolute path for the current file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initialize Flask and point it to the templates folder
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, 'templates'))

@app.route('/')
def home():
    # Render the HTML dashboard
    return render_template('index.html')

if __name__ == '__main__':
    print("Looking for templates in:", os.path.join(BASE_DIR, 'templates'))
    app.run(debug=True)
