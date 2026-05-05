from flask import Flask, jsonify, send_from_directory
from flask_login import LoginManager
from flask_cors import CORS
from models import db, User
from routes.auth import auth_bp
from routes.opportunities import opp_bp
import os

# ✅ CREATE APP FIRST
app = Flask(__name__)

# ✅ CONFIG
app.config['SECRET_KEY'] = 'super-secret-key-for-qatar-foundation'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ✅ INIT EXTENSIONS
db.init_app(app)
login_manager = LoginManager(app)
CORS(app)

# ✅ LOGIN CONFIG
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@login_manager.unauthorized_handler
def unauthorized():
    return jsonify({
        'error': 'Unauthorized',
        'message': 'Please log in to access this resource.'
    }), 401

# ✅ REGISTER ROUTES
app.register_blueprint(auth_bp)
app.register_blueprint(opp_bp)

# ✅ SERVE UI
@app.route('/')
def serve_ui():
    return send_from_directory('sky', 'index.html')

# ✅ SERVE UI (FIXED FOR YOUR CASE)
@app.route('/admin')
def serve_admin():
    return send_from_directory(os.path.join(os.getcwd(), 'sky'), 'admin.html')

# ✅ SERVE STATIC FILES (CSS + JS)
@app.route('/<path:filename>')
def serve_static_files(filename):
    return send_from_directory(os.path.join(os.getcwd(), 'sky'), filename)

# ✅ CREATE DATABASE
with app.app_context():
    db.create_all()

# ✅ RUN APP
if __name__ == '__main__':
    app.run(debug=True)