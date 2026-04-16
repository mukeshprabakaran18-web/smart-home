from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

@app.route('/')
def index():
    # Idhu unga index.html file-ai display pannum
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    # Inga dhaan future-la Arduino data varum
    data = {
        "online": f"{random.randint(5, 8)}/13",
        "watts": f"{random.randint(200, 450)}W",
        "bots": "3/5",
        "zones": "4"
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)