# DRAFT PRESENTASI VIDEO: SISTEM INFORMASI DATA MAHASISWA (SIP-MAHASISWA)

---

## 1. PENJELASAN UMUM PROJECT

* **Nama Project:** Sistem Informasi Data Mahasiswa (SIP-Mahasiswa)
* **Studi Kasus:** Sistem pengelolaan data mahasiswa berbasis web untuk mempermudah staf/admin dalam mencatat, memperbarui, serta mengelola informasi mahasiswa (NIM, Nama, Jurusan, dan Angkatan) secara terpusat, aman, dan terstruktur.
* **Fitur-Fitur Utama:**
  1. **Autentikasi Pengguna (Authentication):** Fitur Registrasi Akun baru, Login, dan Logout pengelola.
  2. **Dashboard Interaktif:** Menampilkan informasi nama pengguna yang sedang aktif dan ringkasan total data mahasiswa terdaftar.
  3. **CRUD Data Mahasiswa:** 
     - **Create:** Menambah data mahasiswa baru.
     - **Read:** Menampilkan tabel data mahasiswa secara rapi.
     - **Update:** Memperbarui informasi mahasiswa.
     - **Delete:** Menghapus data mahasiswa dengan konfirmasi.
  4. **Validasi Form Keamanan:** Memastikan semua kolom wajib diisi, mengonversi tipe data angka, serta mencegah duplikasi NIM dan Username.
  5. **Desain Tampilan Modern:** Menggunakan Bootstrap 5 dan Jinja2 Template Inheritance.

---

## 2. STRUKTUR FOLDER PROJECT

```text
sistem_data_mahasiswa/
├── app/
│   ├── __init__.py         # Inisialisasi Aplikasi Flask, SQLAlchemy, & LoginManager
│   ├── models.py           # Class Model Database OOP (User & Mahasiswa)
│   ├── routes.py           # Controller / Logika Routing HTTP (Auth & CRUD)
│   │
│   ├── templates/          # Tampilan UI Jinja2
│   │   ├── base.html       # Layout Induk (Parent Template Inheritance)
│   │   ├── login.html      # Halaman Login
│   │   ├── register.html   # Halaman Registrasi
│   │   ├── dashboard.html  # Halaman Dashboard Utama
│   │   ├── mahasiswa_form.html  # Form Tambah & Edit Mahasiswa
│   │   └── mahasiswa_list.html  # Tabel Tampil & Hapus Data
│   │
│   └── static/             # File Aset Statis (CSS / JS custom)
│       └── style.css
│
├── instance/
│   └── app.db              # Database SQLite (Tabel users & mahasiswa)
├── run.py                  # Entry Point (Titik Awal Menjalankan Aplikasi)
└── requirements.txt        # Daftar Dependensi Library Python
```

* **Fungsi Berkas & Folder Utama:**
  - `run.py`: Berkas entry point utama untuk mengeksekusi aplikasi Flask.
  - `app/templates/`: Menyimpan semua berkas template Jinja2 HTML yang akan dirender ke browser.
  - `app/static/`: Menyimpan file statis seperti CSS dan JS.
  - `app/models.py`: Tempat mendefinisikan struktur tabel database menggunakan konsep OOP (Object Oriented Programming).
  - `instance/app.db`: Database SQLite lokal yang dibuat secara otomatis oleh Flask-SQLAlchemy untuk menyimpan seluruh data.

---

## 3. REVIEW SOURCE CODE & SKRIP PRESENTASI

### A. Routing Flask
* **Penjelasan Skrip:**
  "Dalam Flask, routing digunakan untuk memetakan URL yang diakses browser ke fungsi Python tertentu. Kami menggunakan Blueprint (`main_bp`) agar routing lebih terstruktur dan modular."
* **Method GET vs POST:**
  - **GET:** Digunakan untuk mengambil atau menampilkan halaman ke pengguna (contoh: menampilkan form login atau daftar mahasiswa).
  - **POST:** Digunakan untuk mengirimi/mengirim data dari form pengguna ke server (contoh: memproses registrasi, menyimpan data mahasiswa baru, atau menghapus data).

### B. Form Handling & Validation
* **Penjelasan Skrip:**
  "Pengambilan data form dilakukan menggunakan `request.form.get('nama_input')`."
* **Validasi Input & Pencegahan Duplikasi:**
  ```python
  # Mengambil nilai input
  nim = request.form.get('nim', '').strip()
  
  # Validasi Wajib Isi:
  if not nim or not nama or not jurusan or not angkatan:
      flash('Seluruh field wajib diisi!', 'danger')
      return redirect(url_for('main.mahasiswa_create'))

  # Validasi Duplikasi Data (Mencegah NIM Ganda):
  if Mahasiswa.query.filter_by(nim=nim).first():
      flash('NIM sudah terdaftar! Mencegah duplikasi data.', 'warning')
      return redirect(url_for('main.mahasiswa_create'))
  ```

### C. Database dan SQLAlchemy (OOP & CRUD)
* **Class Model (OOP):**
  Menggunakan paradigma OOP di mana setiap tabel direpresentasikan sebagai Class yang mewarisi `db.Model`.
  - `User`: Mewakili tabel `users` (id, username, password_hash).
  - `Mahasiswa`: Mewakili tabel `mahasiswa` (id, nim, nama, jurusan, angkatan).
* **Attribute Model:**
  - `db.Column`: Mendefinisikan kolom tabel.
  - `primary_key=True`: Menandai id sebagai kunci utama.
  - `unique=True`: Memastikan data di kolom tersebut tidak boleh ganda (seperti NIM & Username).
  - `nullable=False`: Memastikan kolom tersebut tidak boleh kosong.
* **Operasi 4 CRUD SQLAlchemy:**
  1. **Create (Tambah):** 
     `mhs = Mahasiswa(...)` $\rightarrow$ `db.session.add(mhs)` $\rightarrow$ `db.session.commit()`
  2. **Read (Tampil):** 
     `Mahasiswa.query.all()` (mengambil semua data) atau `Mahasiswa.query.get_or_404(id)`
  3. **Update (Ubah):** 
     `mhs.nama = new_nama` $\rightarrow$ `db.session.commit()`
  4. **Delete (Hapus):** 
     `db.session.delete(mhs)` $\rightarrow$ `db.session.commit()`

### D. Template Jinja2
* **`base.html`:** Bertindak sebagai *Parent Layout* yang memuat struktur HTML dasar, `<head>`, Bootstrap CDN, Navbar, serta Flash Messages.
* **`extends`:** Tag `{% extends 'base.html' %}` digunakan di halaman anak (child template) untuk mewarisi seluruh tampilan dari `base.html`.
* **`block content`:** Tag `{% block content %} ... {% endblock %}` tempat menyisipkan konten unik per halaman tanpa harus menulis ulang header dan footer.

### E. Authentication
* **Register:** Mengambil input password lalu merubahnya menjadi kode acak aman (*hash*) menggunakan `generate_password_hash(password)` sebelum disimpan ke database.
* **Login:** Memeriksa username di database, memverifikasi password hash dengan `check_password_hash()`, lalu membuat session login aktif menggunakan `login_user(user)`.
* **Logout:** Menghapus session login aktif pengguna menggunakan `logout_user()`.
* **Pembatasan Halaman (`@login_required`):** Decorator `@login_required` dipasang di atas route sensitif (seperti `/dashboard` dan `/mahasiswa`). Jika pengguna belum login mencoba mengakses halaman tersebut, Flask otomatis menolaknya dan mengarahkan kembali ke halaman Login.
