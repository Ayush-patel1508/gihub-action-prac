# This is for python 
# flask app code for devops linter and github actions and to verify error
from flask import Flask, render_template
app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')

if then: 
    go 


@app.route('/health')
def health():
    return 'Server is up and running'
