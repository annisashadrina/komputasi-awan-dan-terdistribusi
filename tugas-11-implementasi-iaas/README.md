# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

## JAWABAN KELOMPOK
1. Implementasi ini termasuk IaaS karena pengguna dapat mengatur sendiri lingkungan server sesuai kebutuhan. Pengguna menggunakan Ubuntu 22.04 sebagai sistem operasi, memasang beberapa tools, serta membuat script untuk menjalankan backup data secara otomatis. Dalam model IaaS, terdapat dua pihak yang memiliki tanggung jawab berbeda:
- Penyedia Layanan (Cloud Provider): Bertanggung jawab menyediakan dan mengelola kebutuhan infrastruktur, seperti perangkat keras server, jaringan, penyimpanan, dan teknologi virtualisasi.
- Pengguna (Customer): Bertanggung jawab mengelola lingkungan server yang digunakan, mulai dari menginstal dan mengatur sistem operasi Linux, memasang tools seperti Docker dan Cron, hingga menjalankan aplikasi atau script otomatis serta mengelola datanya.
Berbeda dengan IaaS, PaaS menyediakan platform untuk menjalankan aplikasi tanpa pengguna perlu mengatur server dan sistem operasinya secara langsung. Sementara itu, SaaS menyediakan aplikasi yang sudah siap digunakan. Jadi, implementasi ini termasuk simulasi IaaS karena pengguna mengatur sendiri sistem operasi, tools, dan kebutuhan server sesuai dengan tujuan penggunaannya.
2. Docker Container dan Virtual Machine (VM) memiliki perbedaan dalam cara menjalankan sistem operasi dan menggunakan sumber daya komputer.
- Kernel Isolation: Docker Container menggunakan kernel yang sama dengan sistem operasi utama (host), sedangkan VM memiliki kernel sendiri melalui sistem virtualisasi.
- Overhead: Docker Container lebih ringan dan cepat dijalankan karena tidak perlu menjalankan sistem operasi secara penuh. Sementara itu, VM membutuhkan lebih banyak sumber daya seperti RAM, CPU, dan penyimpanan.
- Use Case: Docker cocok digunakan untuk menjalankan aplikasi atau script otomatis dengan lebih ringan. Sedangkan VM lebih cocok jika membutuhkan sistem operasi sendiri atau konfigurasi kernel yang berbeda.
Simulasi Docker tidak cukup jika perusahaan membutuhkan pengaturan kernel Linux secara khusus, menggunakan sistem operasi dengan kernel yang berbeda dari host, atau membutuhkan lingkungan virtual yang lebih menyerupai server fisik secara penuh. Dalam kondisi tersebut, penggunaan VM asli lebih sesuai. Jadi, Docker cukup untuk simulasi menjalankan server dan menguji script otomatis pada tugas ini. Namun, Docker belum sepenuhnya menggambarkan cara kerja VM asli dalam layanan IaaS.
3. Estimasi Kebutuhan dan Biaya Jika Di-deploy ke Cloud (AWS EC2)
Jika server backup otomatis ini dipindahkan dari simulasi lokal ke layanan cloud seperti Amazon Web Services (AWS EC2), maka spesifikasi dan perkiraan biayanya dapat dijelaskan sebagai berikut:

   Spesifikasi Instance yang Dibutuhkan:
   - **Tipe Instance:** AWS EC2 `t3.micro` dengan spesifikasi 2 vCPU dan 1 GiB RAM. Spesifikasi ini cukup untuk menjalankan script Bash, Cron, dan proses backup sederhana.
   - **Operating System (AMI):** Ubuntu Server 22.04 LTS.
   - **Penyimpanan:** Amazon EBS tipe `gp3` sebesar 20 GB untuk menyimpan sistem operasi, data, hasil backup, dan file log.

   Estimasi Biaya Penggunaan:
   Dengan asumsi server menyala selama 730 jam dalam satu bulan, perkiraan biayanya adalah:

   A. Komputasi (EC2):
   - Harga sekitar $0,0104 per jam.
   - Perhitungan: $0,0104 × 730 jam = $7,59/bulan.

   B. Penyimpanan (Amazon EBS):
   - Harga sekitar $0,08 per GB per bulan.
   - Perhitungan: 20 GB × $0,08 = $1,60/bulan.

   C. Transfer Data:
   - Tidak ada biaya transfer internet jika proses backup hanya dilakukan dan disimpan di dalam server.
   - Biaya tambahan dapat muncul jika data dikirim ke luar server melalui internet atau ke wilayah AWS lain.

   Total Estimasi Biaya:
   $7,59 + $1,60 = $9,19 per bulan.
   Jika dikonversikan dengan asumsi kurs Rp16.700 per dolar, totalnya sekitar Rp153.000 per bulan. Biaya tersebut belum termasuk pajak dan biaya tambahan lainnya.

   Ketentuan Free Tier:
   AWS menyediakan program Free Tier bagi pengguna yang memenuhi persyaratan. Untuk akun baru sejak 15 Juli 2025, AWS memberikan kredit awal sebesar $100 dan kesempatan memperoleh tambahan kredit hingga $100. Masa penggunaan kredit berlaku hingga 6 bulan atau sampai kredit habis. Setelah kredit habis atau masa berlaku berakhir, penggunaan layanan akan dikenakan biaya sesuai pemakaian. Dengan demikian, AWS EC2 tidak selalu gratis. Jika kredit atau batas penggunaan gratis sudah habis, pengguna perlu membayar sesuai layanan yang digunakan.

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
