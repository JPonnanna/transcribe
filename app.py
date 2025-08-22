from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Some message"

@app.route('/summary/<id>')
def summary(id):
    return f"Summary for id: {id}"

if __name__ == "__main__":
    app.run(debug=True)
