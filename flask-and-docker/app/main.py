from flask import Flask, request, jsonify, request, render_template
from flask_cors import CORS
from crud import init_db, get_items, add_item, delete_item

app = Flask(__name__)
CORS(app)
db = init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/items', methods=['GET'])
def read_items():
    return jsonify(get_items(db))

@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json()
    return jsonify(add_item(db, data))

@app.route('/items/<item_id>', methods=['DELETE'])
def delete_item_route(item_id):
    return jsonify(delete_item(db, item_id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)