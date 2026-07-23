
# --- MODEL DATABASE (KONSEP OOP) ---
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# 1. Model Class User untuk Autentikasi (Inherit dari UserMixin dan db.Model)
class User(UserMixin, db.Model):
    __tablename__ = 'users' # Nama tabel di database SQLite
    
    # Attributes / Kolom pada tabel 'users'
    id = db.Column(db.Integer, primary_key=True) # Primary Key (Autoincrement ID)
    username = db.Column(db.String(50), unique=True, nullable=False) # Username bersifat unik & wajib diisi
    password_hash = db.Column(db.String(255), nullable=False) # Menyimpan password terenkripsi

    # Method OOP untuk mengubah plain password menjadi hash terenkripsi
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # Method OOP untuk memverifikasi password saat user login
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# 2. Model Class Mahasiswa untuk Operasi CRUD Data Mahasiswa
class Mahasiswa(db.Model):
    __tablename__ = 'mahasiswa' # Nama tabel di database SQLite

    # Attributes / Kolom pada tabel 'mahasiswa'
    id = db.Column(db.Integer, primary_key=True) # Primary Key
    nim = db.Column(db.String(20), unique=True, nullable=False) # NIM unik (mencegah duplikasi data)
    nama = db.Column(db.String(100), nullable=False) # Nama Mahasiswa (Wajib diisi)
    jurusan = db.Column(db.String(100), nullable=False) # Jurusan/Prodi (Wajib diisi)
    angkatan = db.Column(db.Integer, nullable=False) # Tahun Angkatan (Tipe Data Integer)

# Callback untuk Flask-Login: Memuat data User dari session ID yang aktif
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))