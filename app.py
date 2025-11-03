import os
from flask import Flask, render_template

app = Flask(__name__)

# Get the environment name from an environment variable. Default to 'Development' if not set.
ENVIRONMENT = os.environ.get('ENVIRONMENT', 'Development')

@app.route('/')
def index():
    # Pass the environment name to the HTML template
    return render_template('index.html', environment=ENVIRONMENT)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)