"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "josjis"
ANGGOTA_KELOMPOK = [
    "Annisa Nur Shadrina / 103072400134",
    "Alexandria Febrianti K.P / 103072400086",
    "Wahyu Puji Riski Purwanto / 103072400050",
]


@app.route("/")
def index():
    server_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    anggota_items = "".join(f"<li>{nama}</li>" for nama in ANGGOTA_KELOMPOK)
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tugas 12 PaaS - {NAMA_KELOMPOK}</title>
    <style>
        body {{ font-family: system-ui, sans-serif; max-width: 640px; margin: 48px auto; padding: 0 20px; color: #1f2937; }}
        .card {{ border: 1px solid #e5e7eb; border-radius: 10px; padding: 24px; background: #f9fafb; }}
        h1 {{ margin-top: 0; color: #111827; }}
        .meta {{ color: #4b5563; font-size: 0.95rem; }}
        a {{ color: #2563eb; text-decoration: none; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>FoodGo PaaS — Kelompok {NAMA_KELOMPOK}</h1>
        <p class="meta"><strong>Waktu Server:</strong> {server_time}</p>
        <h3>Anggota Kelompok:</h3>
        <ul>{anggota_items}</ul>
        <p><a href="/health">Cek Endpoint /health</a></p>
    </div>
</body>
</html>"""


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "kelompok": NAMA_KELOMPOK,
        "timestamp": datetime.datetime.now().isoformat(),
    }), 200


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
