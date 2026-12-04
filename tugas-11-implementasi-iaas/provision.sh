#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
# Skenario: Backup otomatis terjadwal menggunakan cron

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data"
BACKUP_DIR="/backup"

# Membuat folder yang dibutuhkan
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR" "/opt/provision"

# Fungsi untuk mencatat aktivitas
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"
log "Menyiapkan sistem backup otomatis"

# Membuat script backup
cat > /usr/local/bin/backup.sh <<'EOF'
#!/bin/bash

set -euo pipefail

SOURCE_DIR="/data"
BACKUP_DIR="/backup"
LOG_FILE="/opt/provision/provision.log"

TIMESTAMP=$(date '+%Y%m%d-%H%M%S')
DEST_DIR="$BACKUP_DIR/backup-$TIMESTAMP"

mkdir -p "$DEST_DIR"

if cp -a "$SOURCE_DIR/." "$DEST_DIR/"; then
    echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup berhasil: $DEST_DIR" >> "$LOG_FILE"
else
    echo "$(date '+%Y-%m-%d %H:%M:%S') - PERINGATAN: Backup gagal" >> "$LOG_FILE"
    exit 1
fi
EOF

# Memberikan izin eksekusi
chmod +x /usr/local/bin/backup.sh

# Menjadwalkan backup setiap satu menit
echo "* * * * * root /usr/local/bin/backup.sh" > /etc/cron.d/backup-cron
chmod 0644 /etc/cron.d/backup-cron

# Menjalankan backup pertama saat provisioning
/usr/local/bin/backup.sh

log "Backup otomatis berhasil dikonfigurasi"
log "Jadwal backup: setiap satu menit"
log "Provisioning selesai"

# Menjalankan cron di foreground agar container tetap hidup
exec /usr/sbin/cron -f