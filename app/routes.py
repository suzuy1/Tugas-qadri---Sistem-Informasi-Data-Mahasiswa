
# --- LOGIKA ROUTING & CONTROLLER FLASK ---
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Mahasiswa

# Inisialisasi Blueprint modular bernama 'main'
main_bp = Blueprint('main', __name__)

# ==========================================
# 1. FITUR AUTHENTICATION (Register, Login, Logout)
# ==========================================

# Route Register: Menerima Method GET (Tampil Form) dan POST (Proses Pendaftaran)
@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Form Handling: Mengambil input dari user menggunakan request.form
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        # Validasi Input: Memastikan seluruh field terisi
        if not username or not password:
            flash('Semua field wajib diisi!', 'danger')
            return redirect(url_for('main.register'))

        # Validasi Duplikasi: Memastikan username belum terdaftar di database
        if User.query.filter_by(username=username).first():
            flash('Username sudah terdaftar!', 'warning')
            return redirect(url_for('main.register'))

        # DB Create: Membuat objek User baru dan menyimpan ke database SQLite
        new_user = User(username=username)
        new_user.set_password(password) # Hash password
        db.session.add(new_user)
        db.session.commit()

        flash('Pendaftaran berhasil, silakan login.', 'success')
        return redirect(url_for('main.login'))

    # Method GET: Menampilkan halaman register.html
    return render_template('register.html')


# Route Login: Menerima Method GET (Form Login) dan POST (Verifikasi Akun)
@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Form Handling: Ambil username dan password dari request.form
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        # Cek User di database SQLAlchemy
        user = User.query.filter_by(username=username).first()
        
        # Validasi Password & Login Session
        if user and user.check_password(password):
            login_user(user) # Menyimpan session login pengguna
            return redirect(url_for('main.dashboard'))

        flash('Username atau password salah!', 'danger')

    # Method GET: Menampilkan halaman login.html
    return render_template('login.html')


# Route Logout: Hanya dapat diakses oleh user yang sudah login (@login_required)
@main_bp.route('/logout')
@login_required # Pembatasan Akses: Hanya user terautentikasi yang bisa akses
def logout():
    logout_user() # Menghapus session login
    flash('Anda telah keluar.', 'info')
    return redirect(url_for('main.login'))


# ==========================================
# 2. FITUR DASHBOARD & CRUD MAHASISWA
# ==========================================

# Route Dashboard: Menampilkan ringkasan data & info user login
@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required # Pembatasan Akses
def dashboard():
    total_mhs = Mahasiswa.query.count() # DB Read: Menghitung total data mahasiswa
    return render_template('dashboard.html', total_mhs=total_mhs)


# Route Read (Tampil Data Mahasiswa): Menampilkan daftar seluruh mahasiswa
@main_bp.route('/mahasiswa')
@login_required
def mahasiswa_index():
    data = Mahasiswa.query.all() # DB Read: Mengambil semua record dari tabel 'mahasiswa'
    return render_template('mahasiswa_list.html', mahasiswa_list=data)


# Route Create (Tambah Data Mahasiswa): Form & Proses simpan
@main_bp.route('/mahasiswa/tambah', methods=['GET', 'POST'])
@login_required
def mahasiswa_create():
    if request.method == 'POST':
        # Form Handling: Pengambilan data dari form input
        nim = request.form.get('nim', '').strip()
        nama = request.form.get('nama', '').strip()
        jurusan = request.form.get('jurusan', '').strip()
        angkatan = request.form.get('angkatan', '').strip()

        # Validasi Input: Wajib isi seluruh kolom
        if not nim or not nama or not jurusan or not angkatan:
            flash('Seluruh field wajib diisi!', 'danger')
            return redirect(url_for('main.mahasiswa_create'))

        # Validasi Duplikasi: Cek NIM agar tidak ada yang ganda di database
        if Mahasiswa.query.filter_by(nim=nim).first():
            flash('NIM sudah terdaftar! Mencegah duplikasi data.', 'warning')
            return redirect(url_for('main.mahasiswa_create'))

        # DB Create: Inisialisasi Objek Mahasiswa & Simpan ke Database
        mhs = Mahasiswa(nim=nim, nama=nama, jurusan=jurusan, angkatan=int(angkatan))
        db.session.add(mhs)
        db.session.commit()

        flash('Data mahasiswa berhasil ditambahkan!', 'success')
        return redirect(url_for('main.mahasiswa_index'))

    return render_template('mahasiswa_form.html', action='Tambah')


# Route Update (Edit Data Mahasiswa): Form & Proses perbarui data berdasarkan ID
@main_bp.route('/mahasiswa/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def mahasiswa_update(id):
    # DB Read: Mengambil data mahasiswa berdasarkan Primary Key (id) atau 404 jika tidak ditemukan
    mhs = Mahasiswa.query.get_or_404(id)

    if request.method == 'POST':
        # Form Handling & DB Update: Perbarui attribute dari data yang ditemukan
        mhs.nama = request.form.get('nama', '').strip()
        mhs.jurusan = request.form.get('jurusan', '').strip()
        mhs.angkatan = int(request.form.get('angkatan', 0))

        db.session.commit() # Simpan perubahan ke database
        flash('Data berhasil diperbarui!', 'success')
        return redirect(url_for('main.mahasiswa_index'))

    return render_template('mahasiswa_form.html', action='Edit', mhs=mhs)


# Route Delete (Hapus Data Mahasiswa): Menghapus data dari database berdasarkan ID
@main_bp.route('/mahasiswa/hapus/<int:id>', methods=['POST'])
@login_required
def mahasiswa_delete(id):
    # DB Delete: Cari data berdasarkan ID, hapus dari session, lalu commit
    mhs = Mahasiswa.query.get_or_404(id)
    db.session.delete(mhs)
    db.session.commit()
    flash('Data mahasiswa berhasil dihapus!', 'success')
    return redirect(url_for('main.mahasiswa_index'))