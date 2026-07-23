# 🎓 Sistem Informasi Data Mahasiswa (SIDAM)

Aplikasi Web Manajemen Data Mahasiswa berbasis **Python Flask**, **SQLite**, dan **Bootstrap 5**. Aplikasi ini dirancang menggunakan arsitektur **MVC (Model-View-Controller)** dan menerapkan standar keamanan autentikasi pengguna serta prinsip-prinsip Pemrograman Berorientasi Objek (OOP).

---

## 📌 Daftar Isi
- [Gambaran Umum](#-gambaran-umum)
- [Arsitektur & Pola Desain](#-arsitektur--pola-desain)
- [Struktur Direktori Proyek](#-struktur-direktori-proyek)
- [Fitur Utama](#-fitur-utama)
- [Skema & Model Database](#-skema--model-database)
- [Alur Kerja Aplikasi (Workflow)](#-alur-kerja-aplikasi-workflow)
- [Teknologi yang Digunakan](#-teknologi-yang-digunakan)
- [Cara Menjalankan Proyek](#-cara-menjalankan-proyek)

---

## 🌟 Gambaran Umum

**Sistem Informasi Data Mahasiswa (SIDAM)** adalah aplikasi web yang memfasilitasi pengelolaan data akademik mahasiswa secara terpusat. Aplikasi ini dilengkapi dengan sistem login/register terautentikasi untuk menjaga keamanan data dari akses pihak yang tidak berwenang.

Aplikasi mendukung operasi lengkap **CRUD (Create, Read, Update, Delete)** untuk pengelolaan data mahasiswa serta dilengkapi dengan indikator ringkasan statistik pada dashboard utama.

---

## 🏗️ Arsitektur & Pola Desain

Aplikasi ini dibangun menggunakan arsitektur **MVC (Model-View-Controller)** yang memisahkan tanggung jawab kode secara bersih dan terstruktur:

```
                  +--------------------------+
                  |     HTTP Request         |
                  +------------+-------------+
                               |
                               v
                       [ Controller ]
                       (app/routes.py)
                         /        \
                        /          \
                       v            v
               [ Model ]          [ View ]
          (app/models.py)      (app/templates/)
                 |                  |
                 v                  v
          [ Database SQLite ]   [ HTTP Response (HTML) ]
```

1. **Model (`app/models.py`)**:
   - Berfungsi memetakan entitas data ke tabel database menggunakan **Flask-SQLAlchemy (ORM)**.
   - Mengenkapsulasi logika enkripsi password (`set_password`, `check_password`) sesuai prinsip Pemrograman Berorientasi Objek (OOP).

2. **View (`app/templates/` & `app/static/`)**:
   - Menangani tampilan antarmuka (UI) berbasis **HTML5**, **CSS3**, dan **Bootstrap 5**.
   - Menggunakan **Jinja2 Templating Engine** dengan pola *Layout Inheritance* (`base.html`) untuk konsistensi komponen UI dan flash message.

3. **Controller (`app/routes.py`)**:
   - Menangani seluruh alur logika bisnis, manajemen request HTTP (`GET` dan `POST`), penanganan sesi login pengguna, validasi data form, serta komunikasi antara Model dan View.
   - Menggunakan **Flask Blueprint (`main_bp`)** untuk pengorganisasian routing yang modular.

4. **Application Factory Pattern (`app/__init__.py`)**:
   - Fungsi `create_app()` digunakan untuk mengonfigurasi dan menginisialisasi instance aplikasi Flask beserta ekstensinya (`SQLAlchemy`, `LoginManager`), menjaga kode tetap fleksibel dan teruji.

---

## 📁 Struktur Direktori Proyek

```text
sistem_data_mahasiswa/
│
├── app/
│   ├── static/
│   │   └── style.css            # Custom CSS styling (tampilan & tema)
│   ├── templates/
│   │   ├── base.html            # Template induk (Navbar, Flash Message, Footer)
│   │   ├── login.html           # Halaman login pengguna
│   │   ├── register.html        # Halaman pendaftaran akun baru
│   │   ├── dashboard.html       # Halaman statistik & ringkasan data
│   │   ├── mahasiswa_list.html  # Halaman daftar data mahasiswa (Tabel Read & Hapus)
│   │   └── mahasiswa_form.html  # Form reusable untuk Tambah & Edit data
│   ├── __init__.py              # Application Factory & inisialisasi ekstensi
│   ├── models.py                # Definisi Model Database ORM (User & Mahasiswa)
│   └── routes.py                # Routing & Controller logika bisnis aplikasi
│
├── instance/
│   └── app.db                   # Database SQLite (dibuat otomatis)
│
├── .gitignore                   # Konfigurasi pengabaian file Git
├── DRAFT_PRESENTASI.md          # Naskah/Panduan Presentasi
├── README.md                    # Dokumentasi Lengkap Proyek
├── requirements.txt             # Daftar dependensi paket Python
└── run.py                       # Entry point utama untuk menjalankan aplikasi
```

---

## ✨ Fitur Utama

1. **Autentikasi Pengguna Aman**:
   - Pendaftaran akun pengguna baru (`/register`).
   - Verifikasi login dengan pengamanan Password Hashing (`/login`).
   - Sesi pengguna otomatis dengan proteksi halaman menggunakan decorator `@login_required`.
   - Logout akun aman (`/logout`).

2. **Dashboard Statistik**:
   - Ringkasan statistik total mahasiswa terdaftar.
   - Informasi akun pengguna yang sedang aktif.

3. **Manajemen Data Mahasiswa (CRUD)**:
   - **Create (Tambah)**: Menambahkan data mahasiswa baru (NIM, Nama, Jurusan, Angkatan) dengan validasi keunikan NIM.
   - **Read (Tampil)**: Menampilkan seluruh data mahasiswa dalam tabel Bootstrap yang rapi dan responsif.
   - **Update (Edit)**: Mengubah informasi mahasiswa yang sudah terdaftar berdasarkan ID.
   - **Delete (Hapus)**: Menghapus data mahasiswa dari database secara instan dengan konfirmasi aman.

4. **Validasi & Proteksi Data**:
   - Validasi kelengkapan form input.
   - Pencegahan duplikasi data NIM dan Username.
   - Penanganan error responsif menggunakan Flash Notification.

---

## 🗄️ Skema & Model Database

Aplikasi ini menggunakan 2 tabel utama pada database SQLite (`instance/app.db`):

### 1. Tabel `users` (Akun Pengguna)
| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `id` | INTEGER | Primary Key (Auto Increment) |
| `username` | VARCHAR(50) | Unique, Not Null (Username login) |
| `password_hash` | VARCHAR(255) | Not Null (Password terenkripsi hashing SHA256) |

### 2. Tabel `mahasiswa` (Data Mahasiswa)
| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `id` | INTEGER | Primary Key (Auto Increment) |
| `nim` | VARCHAR(20) | Unique, Not Null (Nomor Induk Mahasiswa) |
| `nama` | VARCHAR(100) | Not Null (Nama Lengkap Mahasiswa) |
| `jurusan` | VARCHAR(100) | Not Null (Program Studi / Jurusan) |
| `angkatan` | INTEGER | Not Null (Tahun Angkatan) |

---

## 🔄 Alur Kerja Aplikasi (Workflow)

```
[ Pengguna ] ---> ( Halaman Login / Register )
                        |
            Verifikasi Sesi & Password Hash
                        |
                        v
              ( Dashboard Utama )
                        |
     +------------------+------------------+
     |                  |                  |
     v                  v                  v
[ Tampil Data ]  [ Tambah Data ]   [ Edit / Hapus Data ]
 (Read Table)     (Form Create)       (Update/Delete)
     |                  |                  |
     +------------------+------------------+
                        |
            SQLAlchemy ORM (Commit DB)
                        |
                        v
              [ Database SQLite ]
```

### 1. Alur Autentikasi Pengguna:
1. User membuka aplikasi dan diarahkan ke `/login`.
2. Jika belum memiliki akun, user memilih menu **Daftar** (`/register`).
3. Form pendaftaran memverifikasi kelengkapan input dan memastikan username belum pernah digunakan.
4. Password diubah menjadi kode hash acak menggunakan `generate_password_hash()` sebelum disimpan ke database SQLite.
5. Setelah login berhasil, `Flask-Login` menyimpan ID user ke dalam session terenkripsi browser.

### 2. Alur Manajemen Data Mahasiswa:
1. **Tambah Data (`POST /mahasiswa/tambah`)**: Controller mengecek ketersediaan NIM. Jika valid, objek `Mahasiswa` dibuat dan disimpan via `db.session.add()` lalu `db.session.commit()`.
2. **Lihat Data (`GET /mahasiswa`)**: Controller mengambil seluruh data dari model (`Mahasiswa.query.all()`) dan mengirimkannya ke `mahasiswa_list.html` untuk dirender.
3. **Edit Data (`POST /mahasiswa/edit/<id>`)**: Controller mencari data berdasar ID (`Mahasiswa.query.get_or_404(id)`), memperbarui atribut, dan menyimpan perubahan ke database.
4. **Hapus Data (`POST /mahasiswa/hapus/<id>`)**: Controller menghapus record dari session `db.session.delete()` dan melakukan commit ke database.

---

## 🛠️ Teknologi yang Digunakan

- **Bahasa Pemrograman**: Python 3.x
- **Framework Web**: Flask 3.x
- **ORM Database**: Flask-SQLAlchemy
- **Database Engine**: SQLite 3
- **Autentikasi & Keamanan**: Flask-Login, Werkzeug Security (`generate_password_hash`, `check_password_hash`)
- **Frontend & UI**: HTML5, CSS3, Bootstrap 5, Jinja2 Templating
- **Version Control**: Git & GitHub

---

## 🚀 Cara Menjalankan Proyek

### 1. Prasyarat Sistem
Pastikan Python versi 3.8 atau lebih baru telah terinstal di komputer Anda.

### 2. Clone Repository
```bash
git clone https://github.com/suzuy1/Tugas-qadri---Sistem-Informasi-Data-Mahasiswa.git
cd Tugas-qadri---Sistem-Informasi-Data-Mahasiswa
```

### 3. Buat dan Aktifkan Virtual Environment
- **Windows**:
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
- **Linux / macOS**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Instal Dependensi Paket
```bash
pip install -r requirements.txt
```

### 5. Jalankan Aplikasi
```bash
python run.py
```

### 6. Akses Aplikasi di Browser
Buka peramban (browser) dan akses alamat berikut:
```text
http://127.0.0.1:5000
```

---
*Dokumentasi ini dibuat untuk melengkapi penjelasan teknis dan arsitektur proyek Sistem Informasi Data Mahasiswa.*
