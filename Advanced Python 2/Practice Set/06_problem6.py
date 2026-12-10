from flask import Flask

app = Flask(__name__)

@app.route("/")
def greet():
    return "<h1>Hello world !!!</h1>"

@app.route("/home")
def home():
    return "<h1>This is the home page !!!</h1>"

# In order to run this file, we need to run flask --app <file_name> run

 # OR we can add this function call at the end of the file

app.run()