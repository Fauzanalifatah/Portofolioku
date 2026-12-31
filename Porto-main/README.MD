# ZanWeb Portfolio & Admin Dashboard

Situs portofolio yang sudah ada tetap tersedia di `/`. Backend Django
menggunakan MySQL untuk login admin dan menyimpan katalog aset yang diunggah.
Dashboard menampilkan inventaris folder situs dan mengelola unggahan gambar
langsung di folder kategori yang dipilih.

## Menjalankan dengan Docker

1. Salin `.env.example` menjadi `.env`, lalu ganti secret key dan password
   database dengan nilai lokal yang kuat.
2. Jalankan:

   ```powershell
   docker compose up --build -d
   docker compose exec web python manage.py createsuperuser
   ```

3. Buka situs di `http://localhost:8000/`, lalu dashboard di
   `http://localhost:8000/dashboard/`. Masuk menggunakan akun superuser.
4. Admin Django untuk pengelolaan data lengkap tersedia di
   `http://localhost:8000/django-admin/`.

Sumber gambar dan audio situs disusun di `media/site/`, template portofolio
berada di `templates/portfolio/`, sedangkan CSS dan JavaScript situs berada di
`assets/static/portfolio/`. Folder media tetap menggunakan volume Docker yang
sudah ada agar data lama tidak hilang. Dashboard menerima
unggahan gambar maksimal 5 MB ke folder Blog, Profil, Artikel, Latar belakang,
Pendidikan, atau Portofolio, dan menyediakan penghapusan gambar yang diunggah.
Bagian **Menu situs** di dashboard dapat mengubah label, tujuan bagian, urutan,
dan visibilitas tautan navigasi publik tanpa mengedit HTML. Label awal menu
disiapkan lewat migrasi database.

Untuk menghentikan layanan tanpa menghapus data:

```powershell
docker compose down
```

Jangan gunakan `docker compose down -v` kecuali memang ingin menghapus database
dan media yang tersimpan di volume. Nilai bawaan pada `compose.yaml` hanya
ditujukan untuk pengembangan lokal; ganti semua secret sebelum deployment.