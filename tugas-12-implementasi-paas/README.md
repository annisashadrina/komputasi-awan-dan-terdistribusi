# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Jawaban Kelompok
1. Pada tugas ini, kelompok kami memilih PythonAnywhere sebagai platform untuk melakukan deployment aplikasi FoodGo. Aplikasi berbasis Flask yang telah dikembangkan berhasil dijalankan dan dapat diakses secara online melalui browser menggunakan URL publik. Halaman aplikasi menampilkan judul FoodGo PaaS, nama kelompok Josjis, waktu server, daftar anggota kelompok, serta tautan untuk mengakses endpoint /health.
- Link aplikasi: https://wahyuriski.pythonanywhere.com/
- Tampilan halaman utama aplikasi FoodGo
![Tampilan halaman utama FoodGo](bukti/MainPage.png) 
- Proses deployment PythonAnywhere
![Proses deployment PythonAnywhere](bukti/deploy_pythonanywhere.png)
![Konfigurasi deployment PythonAnywhere](bukti/deploy_pythonanywhere2.png)
- Pengujian endpoint /health
![Hasil pengujian endpoint health](bukti/health.png)

2. Kelompok kami berfokus pada pengembangan aplikasi FoodGo, sedangkan pengelolaan infrastruktur ditangani oleh PythonAnywhere.
Berikut tabel perbandingan tanggung jawab keduanya:

   | **Aspek** | **Tanggung Jawab Pengembang** | **Tanggung Jawab Platform PaaS** |
   |---|---|---|
   | Kode aplikasi | Membuat, mengembangkan, dan memperbaiki kode aplikasi Flask. | Menyediakan lingkungan untuk menjalankan aplikasi. |
   | Dependensi | Menentukan dan memasang library yang dibutuhkan melalui `requirements.txt`. | Menyediakan lingkungan untuk instalasi dan menjalankan dependensi. |
   | Sistem operasi | Tidak perlu mengelola sistem operasi server secara langsung. | Mengelola sistem operasi dan pembaruan keamanan infrastruktur. |
   | Web server | Tidak perlu memasang dan mengelola web server secara manual. | Menyediakan dan mengelola layanan web server. |
   | Jaringan dan akses | Menyesuaikan aplikasi dengan konfigurasi platform. | Mengatur akses aplikasi melalui URL publik. |
   | Keamanan | Menjaga keamanan kode, konfigurasi, dan data aplikasi. | Menjaga keamanan infrastruktur dan layanan yang dikelola. |
   | HTTPS/TLS | Menggunakan domain yang disediakan platform. | Menyediakan dukungan HTTPS pada domain yang didukung. |
   | Data | Mengelola data aplikasi dan kebutuhan pencadangannya. | Menyediakan fasilitas penyimpanan sesuai layanan yang tersedia. |
   
   Berdasarkan tabel tersebut, penggunaan PaaS membuat kelompok kami tidak perlu mengelola infrastruktur server secara langsung. Jika dibandingkan dengan implementasi IaaS pada Tugas 11, pengelolaan server pada PaaS menjadi lebih sederhana karena sebagian besar kebutuhan infrastruktur telah ditangani oleh penyedia platform. Dengan demikian, kelompok kami dapat lebih berfokus pada pengembangan aplikasi. Pembagian tanggung jawab ini berkaitan dengan konsep Shared Responsibility, yaitu pembagian tanggung jawab antara pengguna dan penyedia layanan dalam pengelolaan serta keamanan sistem.

3. PaaS memiliki keterbatasan dalam mengatur sistem operasi karena sebagian besar infrastruktur dikelola oleh penyedia platform. Oleh karena itu, apabila aplikasi membutuhkan library atau komponen sistem operasi khusus, seperti driver tertentu yang tidak didukung oleh PythonAnywhere, aplikasi mungkin tidak dapat berjalan dengan baik. Jika kebutuhan tersebut tidak dapat dipenuhi oleh PaaS, pengembang dapat menggunakan IaaS atau custom container. Melalui IaaS, pengembang memiliki akses lebih luas untuk mengatur sistem operasi dan memasang komponen tambahan. Selain itu, custom container seperti Docker pada Tugas 11 dapat digunakan untuk menentukan library dan konfigurasi lingkungan aplikasi melalui Dockerfile. Dengan demikian, PaaS lebih cocok untuk aplikasi yang dapat berjalan menggunakan fasilitas yang telah disediakan platform. Sementara itu, IaaS atau custom container lebih tepat digunakan apabila aplikasi membutuhkan pengaturan sistem operasi dan komponen khusus yang tidak didukung oleh PaaS.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
