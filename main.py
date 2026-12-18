from flask import Flask, render_template, request
app = Flask(__name__)

# Create a list of friends
friends = []

@app.route('/', methods=['GET'])
def home():
    return render_template('home.html')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
