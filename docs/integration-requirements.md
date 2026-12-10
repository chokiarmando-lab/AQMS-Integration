# AQMS - Kebutuhan Integrasi

## 1. Kebutuhan Umum

Sistem integrasi harus mampu:
- Menghubungkan AI 1, AI 2, dan Telegram Bot.
- Mengatur pertukaran data antar modul.
- Memastikan format data tetap konsisten.
- Menangani kegagalan komunikasi antar modul.
- Menyediakan mekanisme pencatatan aktivitas (logging) untuk kebutuhan debugging.

## 2. Integrasi AI 1

PIC: Farhan dan Panji

| Kebutuhan | Status |
|---|---|
| Bahasa pemrograman | Menunggu konfirmasi |
| Framework | Menunggu konfirmasi |
| Data masukan (Input) | Menunggu konfirmasi |
| Data keluaran (Output) | Menunggu konfirmasi |
| Ketersediaan REST API | Menunggu konfirmasi |
| Endpoint API | Menunggu konfirmasi |
| Format respons JSON | Menunggu konfirmasi |
| Kebutuhan database | Menunggu konfirmasi |
| Metode pelaksanaan analisis | Menunggu konfirmasi |
| Komunikasi dengan Telegram Bot | Menunggu konfirmasi |

## 3. Integrasi AI 2

PIC: Dimas dan Gheiza

| Kebutuhan | Status |
|---|---|
| Bahasa pemrograman | Terkonfirmasi: Python |
| Framework | Terkonfirmasi: Flask |
| Data masukan (Input) | Menunggu konfirmasi |
| Data keluaran (Output) | Terkonfirmasi: Hasil deteksi anomali (format JSON sementara) |
| Ketersediaan REST API | Direncanakan |
| Endpoint API | Diusulkan |
| Format respons JSON | Tersedia (contoh sementara) |
| Kebutuhan database | Menunggu keputusan |
| Metode pelaksanaan deteksi | Diusulkan: Permintaan otomatis ketika data sensor baru tersedia |
| Mekanisme notifikasi anomali | Menunggu koordinasi dengan tim Integrasi dan Telegram Bot |

### Algoritma yang Digunakan

- Isolation Forest
- Rule-Based Detection

### Library yang Digunakan

- pandas
- numpy
- scikit-learn
- matplotlib
- joblib

### Rencana Endpoint API

- `GET /api/health` — Memeriksa status layanan AI 2.
- `POST /api/detect` — Menerima data sensor dan menjalankan proses deteksi anomali.
- `GET /api/model-info` — Mengambil informasi model AI.

### Contoh Sementara Respons JSON

```json
{
  "status": "success",
  "data": {
    "session_id": 52,
    "suhu": 30.5,
    "kelembaban": 65,
    "pm10": 120,
    "pm25": 55,
    "barometer": 705,
    "kategori_hybrid": "Anomali",
    "severity_score": 25.5,
    "severity_level": "Sedang",
    "metode_deteksi": "Rule-Based + AI"
  }
}
```

### Catatan Tambahan

- Data sensor saat ini disimpan di MySQL melalui backend sistem monitoring.
- Hasil deteksi dan evaluasi AI saat ini disimpan dalam file CSV di folder `outputs`.
- Penyimpanan hasil deteksi AI ke MySQL masih dalam tahap pembahasan.
- Nama field JSON dan struktur respons akhir harus disepakati bersama tim Integrasi.
- Mekanisme pengiriman notifikasi Telegram harus dikoordinasikan dengan tim Telegram Bot (Galang).

## 4. Kebutuhan Integration Layer

PIC: Choki

| Kebutuhan | Status |
|---|---|
| Metode komunikasi API | Menunggu keputusan |
| Format pertukaran data | Menunggu keputusan |
| Database terpusat | Belum diputuskan |
| Penanganan kesalahan komunikasi | Akan dirancang |
| Pencatatan aktivitas (Logging) | Akan dirancang |
| Autentikasi | Menunggu keputusan |
| Pengujian integrasi | Direncanakan |

## 5. Catatan

1. Seluruh kebutuhan yang masih berstatus menunggu konfirmasi akan diperbarui setelah diskusi teknis dengan masing-masing tim.
2. Informasi yang sudah tersedia akan diperbarui sesuai perkembangan implementasi.
3. Status usulan tidak berarti fitur atau mekanisme tersebut sudah selesai diimplementasikan.
4. Arsitektur integrasi dan kontrak API akhir belum ditetapkan dan masih memerlukan kesepakatan seluruh tim.