
# --- ENTRY POINT APLIKASI ---
# File ini berfungsi sebagai titik awal (entry point) saat menjalankan aplikasi Flask.

from app import create_app

# Menginisialisasi aplikasi menggunakan pattern Application Factory (create_app)
app = create_app()

# Menjalankan server Flask lokal jika file ini dieksekusi langsung
if __name__ == '__main__':
    app.run(debug=True) # debug=True membuat server otomatis direload jika ada perubahan kode