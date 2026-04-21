from flask import Flask, jsonify
from flask_cors import CORS   # 👈 add this

app = Flask(__name__)
CORS(app)   # 👈 enable CORS

@app.route('/api')
def api():
    return jsonify({"message": "Hello from Backend 🚀"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
