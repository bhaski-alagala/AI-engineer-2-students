from flask import Flask, jsonify, request, send_from_directory
from pathlib import Path
import json, os, sqlite3, uuid, datetime

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get('DATA_DIR', APP_DIR / 'data'))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / 'whiteboard.db'
app = Flask(__name__, static_folder='static')

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS boards (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            data TEXT NOT NULL DEFAULT '{"elements":[],"background":"#ffffff"}',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )""")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')

@app.get('/api/health')
def health():
    return jsonify(status='ok')

@app.get('/api/boards')
def list_boards():
    with db() as conn:
        rows = conn.execute('SELECT id,title,description,created_at,updated_at,data FROM boards ORDER BY updated_at DESC').fetchall()
    result = []
    for row in rows:
        try:
            payload = json.loads(row['data'])
            count = len(payload.get('elements', [])) + sum(len(page.get('elements', [])) for page in payload.get('pages', []))
        except Exception:
            count = 0
        result.append({k: row[k] for k in ('id','title','description','created_at','updated_at')} | {'element_count': count})
    return jsonify(result)

@app.post('/api/boards')
def create_board():
    body = request.get_json(silent=True) or {}
    title = str(body.get('title', 'Untitled board')).strip()[:100] or 'Untitled board'
    description = str(body.get('description', '')).strip()[:500]
    board_id = str(uuid.uuid4())
    stamp = now()
    with db() as conn:
        conn.execute('INSERT INTO boards(id,title,description,data,created_at,updated_at) VALUES(?,?,?,?,?,?)',
                     (board_id, title, description, json.dumps({'elements': [], 'background': '#ffffff'}), stamp, stamp))
    return jsonify({'id': board_id, 'title': title, 'description': description}), 201

@app.get('/api/boards/<board_id>')
def get_board(board_id):
    with db() as conn:
        row = conn.execute('SELECT * FROM boards WHERE id=?', (board_id,)).fetchone()
    if not row:
        return jsonify(error='Board not found'), 404
    item = dict(row)
    item['data'] = json.loads(item['data'])
    return jsonify(item)

@app.put('/api/boards/<board_id>')
def update_board(board_id):
    body = request.get_json(silent=True) or {}
    with db() as conn:
        row = conn.execute('SELECT id FROM boards WHERE id=?', (board_id,)).fetchone()
        if not row:
            return jsonify(error='Board not found'), 404
        fields, values = [], []
        if 'title' in body:
            fields.append('title=?'); values.append(str(body['title']).strip()[:100] or 'Untitled board')
        if 'description' in body:
            fields.append('description=?'); values.append(str(body['description']).strip()[:500])
        if 'data' in body:
            data = body['data']
            if not isinstance(data, dict) or not isinstance(data.get('elements', []), list):
                return jsonify(error='Invalid board data'), 400
            fields.append('data=?'); values.append(json.dumps(data, separators=(',', ':')))
        if fields:
            fields.append('updated_at=?'); values.append(now()); values.append(board_id)
            conn.execute(f"UPDATE boards SET {', '.join(fields)} WHERE id=?", values)
    return jsonify(ok=True)

@app.delete('/api/boards/<board_id>')
def delete_board(board_id):
    with db() as conn:
        cur = conn.execute('DELETE FROM boards WHERE id=?', (board_id,))
    if cur.rowcount == 0:
        return jsonify(error='Board not found'), 404
    return jsonify(ok=True)

@app.get('/')
def home():
    return send_from_directory('static', 'index.html')

@app.get('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

init_db()
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
