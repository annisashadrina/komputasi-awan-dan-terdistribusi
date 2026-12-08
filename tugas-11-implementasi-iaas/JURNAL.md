# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario yang digunakan adalah backup folder `/data` ke `/backup` secara terjadwal. Skenario ini memperlihatkan otomasi pemeliharaan data yang dapat dijalankan tanpa tindakan manual setiap kali backup dibuat.

## Kendala saat build/run
- Pada uji ulang 8 Desember 2026, image berhasil dibangun, tetapi container awalnya gagal start karena `provision.sh` memiliki akhir baris CRLF di Windows. Berkas dikembalikan ke LF dan `.gitattributes` ditambahkan agar Git mempertahankan format tersebut. Setelah build ulang, container berhasil berjalan.

## Bukti otomasi berjalan
- Screenshot `06-backup-log.png` menunjukkan backup awal dan beberapa backup berikutnya dengan jarak sekitar satu menit. Screenshot `07-backup-file-verification.png` memperlihatkan perintah `diff` untuk tiga file tanpa output perbedaan yang terlihat. Pada uji ulang 8 Desember 2026, backup awal dan backup terjadwal berhasil dibuat; file contoh pada backup terjadwal identik dengan sumber berdasarkan `cmp`. Detail uji ulang ada di `bukti/08-uji-ulang-cron.txt`.

## Fungsi bagian provision.sh

- `set -euo pipefail` mengaktifkan pemeriksaan kesalahan shell, variabel yang belum ditetapkan, dan kegagalan dalam pipeline.
- Variabel `LOG_FILE`, `SOURCE_DIR`, dan `BACKUP_DIR` menentukan lokasi log, sumber data, dan hasil backup. `mkdir -p` menyiapkan direktori tersebut.
- Fungsi `log` mencatat waktu dan pesan ke terminal dan file log.
- Blok `cat` membuat `/usr/local/bin/backup.sh`. Skrip ini membuat direktori berdasarkan timestamp, menyalin isi sumber dengan `cp -a`, dan mencatat keberhasilan atau kegagalan.
- `chmod +x` memberikan izin eksekusi pada skrip backup. Baris `/etc/cron.d/backup-cron` menjadwalkan backup setiap menit dan `chmod 0644` mengatur izin berkas jadwal cron.
- Pemanggilan `backup.sh` menjalankan backup pertama saat startup. `exec /usr/sbin/cron -f` menjalankan cron di foreground agar jadwal berjalan dan container tetap hidup.

### Percobaan menghapus satu baris

Pada 8 Desember 2026, bagian skrip backup diekstrak ke berkas sementara dan baris `if cp -a "$SOURCE_DIR/." "$DEST_DIR/"; then` dihapus dari salinan tersebut. Pemeriksaan `bash -n` menghasilkan kesalahan sintaks pada `else` dan exit code 2 karena pembuka `if` ikut terhapus. Skrip asli tidak diubah. Percobaan ini memeriksa sintaks, bukan menjalankan backup tanpa penyalinan; uji cron dalam container dilakukan terpisah dan hasilnya dicatat di atas.
## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 05-12-2026 | Gemini | saya diminta menghitung estimasi biaya jika menggunakan AWS EC2 (misalnya t2.micro) dan menjelaskan apakah layanan tersebut gratis melalui Free Tier atau berbayar. Saya masih belum terlalu memahami AWS EC2. jelaskan pengertian dan cara kerjanya, jenis instance, spesifikasi server yang dibutuhkan, fungsi Ubuntu Server dan Amazon EBS, cara menghitung biaya penggunaan, serta ketentuan Free Tier untuk akun baru. Gunakan informasi dan harga terbaru dari sumber resmi AWS agar saya dapat memahami konsep dan cara perhitungannya terlebih dahulu. | AI memberikan penjelasan mengenai AWS EC2, jenis instance, spesifikasi server, fungsi Ubuntu Server dan Amazon EBS, serta cara menghitung estimasi biaya berdasarkan penggunaan dan penyimpanan. AI juga menjelaskan ketentuan Free Tier dan layanan berbayar. Informasi tersebut digunakan sebagai referensi untuk menyusun estimasi biaya pada README.md. | Informasi dari AI dipelajari dan dipahami terlebih dahulu, kemudian diolah kembali menggunakan bahasa sendiri untuk menjelaskan spesifikasi server, perhitungan estimasi biaya, serta ketentuan Free Tier AWS pada README.md. |
| 8 Desember 2026 | Chatfpt | jelaskan cara kerja Dockerfile dan setiap bagian skrip provisioning dengan bahasa yang mudah dipahami. Pandu saya untuk membangun image, menjalankan container, membuat file contoh, memeriksa apakah backup otomatis berjalan, dan membandingkan file hasil backup dengan file sumber. | saya memeriksa skrip dan bukti, menjalankan percobaan sintaks pada salinan sementara, dan melengkapi jurnal. | Jurnal ditulissetelahsemuaberhasildiujicoba        |
| 8 Desember 2026 | Chatgpt | memberikan step untuk melanjutkan uji setelah Docker aktif. |  membangun image, memperbaiki format baris skrip, menjalankan uji backup terjadwal, dan menyimpan log. | Perubahan dan catatan dibuat dengan bantuan AI; perlu ditinjau kelompok sesuai ketentuan tugas. |
