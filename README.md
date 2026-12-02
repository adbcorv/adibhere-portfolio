# ADIBHERE — Website Portofolio Dinamis

ADIBHERE merupakan website portofolio pribadi dinamis yang dikembangkan sebagai proyek Ujian Tengah Semester (UTS) mata kuliah Pemrograman Web.

Website ini dibuat untuk menampilkan informasi pribadi, keterampilan, riwayat pendidikan, pengalaman, dan proyek dalam satu halaman portofolio. Selain itu, tersedia halaman admin yang memungkinkan pengelola memperbarui informasi portofolio secara langsung melalui dashboard.

 1. Fitur Website
 A. Halaman Publik
- Menampilkan profil dan informasi pribadi.
- Menampilkan keterampilan beserta tingkat penguasaan.
- Menampilkan riwayat pendidikan.
- Menampilkan pengalaman.
- Menampilkan daftar proyek yang pernah dibuat.
- Menampilkan informasi kontak.
- Tampilan responsif untuk desktop maupun perangkat mobile.

B. Halaman Admin
- Login admin.
- Dashboard untuk mengelola konten portofolio.
- Pengelolaan informasi profil.
- Pengelolaan keterampilan.
- Pengelolaan riwayat pendidikan.
- Pengelolaan pengalaman.
- Pengelolaan proyek.
- Fitur unggah gambar.

C. Fitur CRUD

Website menyediakan fitur CRUD (*Create, Read, Update, Delete*) untuk mengelola data portofolio.

- **Create:** Menambahkan data baru.
- **Read:** Menampilkan data yang tersimpan.
- **Update:** Mengubah data yang sudah ada.
- **Delete:** Menghapus data yang tidak diperlukan.

2. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman backend |
| Flask | Framework pengembangan website |
| SQLite | Basis data untuk menyimpan informasi |
| HTML5 | Membuat struktur halaman website |
| CSS3 | Mengatur tampilan dan tata letak |
| JavaScript | Menambahkan interaksi pada website |
| Jinja2 | Menghubungkan data Python dengan HTML |
| Git & GitHub | Mengelola dan menyimpan kode program |

3. Struktur Folder

```text
WebPorto/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── admin.css
│   │
│   ├── js/
│   │
│   └── uploads/
│
└── templates/
    ├── index.html
    │
    └── admin/
        ├── base.html
        ├── dashboard.html
        ├── skills.html
        ├── experiences.html
        ├── education.html
        └── education_form.html
```

4. Cara Instalasi dan Menjalankan Website

A. Persiapan

Pastikan perangkat sudah memiliki:
- Python
- Git
- Code Editor, seperti Visual Studio Code

B. Mengunduh Repository

Jalankan perintah berikut pada terminal:

```bash
git clone https://github.com/adbcorv/adibhere-portfolio.git
```

Masuk ke folder proyek:

```bash
cd adibhere-portfolio
```

C. Membuat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment menggunakan PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

D. Menginstal Library

Jalankan perintah:

```bash
pip install -r requirements.txt
```

E. Menjalankan Website

Jalankan aplikasi dengan perintah:

```bash
python app.py
```

Setelah aplikasi berjalan, buka browser dan akses alamat berikut:

```text
http://127.0.0.1:5000
```

5. Basis Data

Website ADIBHERE menggunakan SQLite sebagai sistem penyimpanan data.

Data yang dikelola meliputi:
- Informasi profil.
- Data keterampilan.
- Riwayat pendidikan.
- Pengalaman.
- Informasi proyek.

Basis data dikelola melalui aplikasi Flask sehingga perubahan data pada dashboard dapat disimpan dan ditampilkan kembali pada halaman publik.
6. Konfigurasi Keamanan

Untuk menjalankan aplikasi pada lingkungan produksi, gunakan variabel lingkungan berikut:

```env
SECRET_KEY=isi_dengan_secret_key
ADMIN_USERNAME=isi_username_admin
ADMIN_PASSWORD=isi_password_yang_aman
```

Jangan membagikan informasi akun administrator maupun file konfigurasi rahasia ke publik.

7. Deployment

Website ADIBHERE direncanakan untuk dipublikasikan menggunakan layanan hosting PythonAnywhere.

Dengan proses deployment, website dapat diakses secara online melalui browser tanpa harus menjalankan aplikasi dari komputer pribadi.

8. Repository GitHub

Repository proyek:

https://github.com/adbcorv/adibhere-portfolio

9. Pengembang

ADIBHERE

Proyek Website Portofolio Dinamis  
Mata Kuliah Pemrograman Web — Ujian Tengah Semester (UTS)

© 2026 ADIBHERE. Seluruh hak cipta dilindungi.