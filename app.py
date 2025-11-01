from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3
import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'eduverse.db')
DEPLOYED_JSON = os.path.join(BASE_DIR, 'deployed_contract.json')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, name TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS badges (id INTEGER PRIMARY KEY, owner_email TEXT, title TEXT, metadata TEXT)''')
    conn.commit()
    conn.close()

app = Flask(__name__, static_folder='../frontend/dist', static_url_path='/')
CORS(app)
init_db()

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    name = data.get('name','')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (email,name) VALUES (?,?)", (email,name))
        conn.commit()
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400
    conn.close()
    return jsonify({'message':'registered','email':email})

@app.route('/api/marketplace', methods=['GET'])
def marketplace():
    items = [
        {"id":1,"title":"Blockchain for Teens","price_eth":0.05,"rarity":"Rare"},
        {"id":2,"title":"AI Mini Lab","price_eth":0.08,"rarity":"Epic"}
    ]
    return jsonify(items)

@app.route('/api/mint_badge', methods=['POST'])
def mint_badge():
    data = request.json
    owner = data.get('owner')
    title = data.get('title','Beginner Badge')
    metadata = data.get('metadata','{}')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO badges (owner_email, title, metadata) VALUES (?,?,?)", (owner,title,metadata))
    conn.commit()
    conn.close()
    return jsonify({'message':'minted','owner':owner,'title':title})

@app.route('/api/deployed_contract', methods=['GET'])
def deployed_contract():
    if os.path.exists(DEPLOYED_JSON):
        with open(DEPLOYED_JSON,'r') as f:
            data = json.load(f)
        return jsonify(data)
    return jsonify({}), 404

# Serve frontend static (built) files if present
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    dist = os.path.join(BASE_DIR, '..', 'frontend', 'dist')
    if path != "" and os.path.exists(os.path.join(dist, path)):
        return send_from_directory(dist, path)
    if os.path.exists(os.path.join(dist, 'index.html')):
        return send_from_directory(dist, 'index.html')
    return "Frontend not built", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
