
# --- INISIALISASI APLIKASI FLASK & DATABASE ---
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Inisialisasi ekstensi SQLAlchemy (ORM Database) dan LoginManager (Autentikasi User)
db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    """Function Application Factory untuk membuat dan mengonfigurasi instance Flask."""
    app = Flask(__name__)
    
    # 1. Konfigurasi Rahasia & Database SQLite
    app.config['SECRET_KEY'] = 'rahasia-kampus-super-aman' # Digunakan untuk enkripsi session & flash message
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db' # Lokasi file database SQLite
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # Mematikan fitur tracking overhead untuk performa

    # 2. Hubungkan ekstensi dengan instance aplikasi Flask
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login' # Mengarahkan user yang belum login ke route 'main.login'

    # 3. Mendaftarkan Blueprint (Routing modular)
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    # 4. Otomatis membuat tabel database berdasarkan Model jika belum ada
    with app.app_context():
        db.create_all()

    return app