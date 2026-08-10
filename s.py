from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    Welcome to First Web page
    I am Aayush Sahani.
    I am 13 yr old.
    I love to play cricket and learn Python.
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
        
