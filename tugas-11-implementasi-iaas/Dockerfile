# Simulasi VM Linux kustom
FROM ubuntu:22.04

# Instalasi tools untuk backup otomatis
RUN apt-get update && apt-get install -y \
    cron \
    rsync \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Menentukan direktori kerja
WORKDIR /opt/provision

# Menyalin script provisioning
COPY provision.sh .

# Memberikan izin eksekusi
RUN chmod +x provision.sh

# Menjalankan provisioning saat container dimulai
ENTRYPOINT ["./provision.sh"]