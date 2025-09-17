
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import sqlite3, os
from joblib import load

APP_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(APP_DIR, 'fake_news_pipeline.joblib')
DB = os.path.join(APP_DIR, 'users.db')

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)
bcrypt = Bcrypt(app)
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET','change_this_secret')
jwt = JWTManager(app)

# init db
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)''')
    conn.commit()
    conn.close()
init_db()

# load model
model = None
if os.path.exists(MODEL_PATH):
    model = load(MODEL_PATH)
else:
    print('Model not found. Run model_train.py to create it.')

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username'); password = data.get('password')
    if not username or not password:
        return jsonify({'error':'Missing fields'}),400
    hashed = bcrypt.generate_password_hash(password).decode('utf-8')
    try:
        conn = sqlite3.connect(DB); c = conn.cursor()
        c.execute('INSERT INTO users (username,password) VALUES (?,?)',(username,hashed))
        conn.commit(); conn.close()
        return jsonify({'message':'User registered'}),201
    except sqlite3.IntegrityError:
        return jsonify({'error':'User exists'}),409

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username'); password = data.get('password')
    conn = sqlite3.connect(DB); c = conn.cursor()
    c.execute('SELECT password FROM users WHERE username=?',(username,))
    row = c.fetchone(); conn.close()
    if row and bcrypt.check_password_hash(row[0], password):
        token = create_access_token(identity=username)
        return jsonify({'token': token})
    return jsonify({'error':'Invalid credentials'}),401

@app.route('/api/predict_public', methods=['POST'])
def predict_public():
    if model is None:
        return jsonify({'error':'Model not loaded'}),500
    data = request.get_json() or {}
    text = data.get('text','').strip()
    if not text: return jsonify({'error':'No text'}),400
    proba = model.predict_proba([text])[0]
    fake_prob = float(proba[1]) if len(proba)>1 else 0.0
    label = 'Fake' if fake_prob>0.5 else 'Real'
    return jsonify({'label':label,'prob': fake_prob})

@app.route('/api/predict', methods=['POST'])
@jwt_required()
def predict():
    if model is None: return jsonify({'error':'Model not loaded'}),500
    data = request.get_json() or {}
    text = data.get('text','').strip()
    if not text: return jsonify({'error':'No text'}),400
    proba = model.predict_proba([text])[0]
    fake_prob = float(proba[1]) if len(proba)>1 else 0.0
    label = 'Fake' if fake_prob>0.5 else 'Real'
    user = get_jwt_identity()
    return jsonify({'label':label,'prob': fake_prob,'user':user})

@app.route('/', methods=['GET'])
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
