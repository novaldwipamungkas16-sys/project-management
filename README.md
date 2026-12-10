# KOPMA Padang Bulan — Sistem POS & Inventory (Odoo 19)

Proyek implementasi, audit, dan pengujian sistem **Point of Sale (POS)** terintegrasi **Inventory** menggunakan **Odoo 19 Community** untuk studi kasus **KOPMA Padang Bulan** (Mata Kuliah *Project Management*, UIN Maulana Malik Ibrahim Malang).

> **Status Proyek:** `PARSIAL TERUJI` — Siap bersyarat untuk demonstrasi teknis POS, Inventory, dan temuan sinkronisasi offline–online pada database uji (`kopma_paper19_v1_test`). Bukan sistem produksi dan belum mencakup evaluasi empiris 8 responden kasir nyata.

---

## Ringkasan Ruang Lingkup

- **Platform:** Odoo 19 Community (`odoo:19`) + PostgreSQL (`postgres:18`) berjalan di Docker.
- **Modul Utama:** `point_of_sale` (POS), `stock` (Inventory), `l10n_id`, `project`, dan `account` pendukung.
- **Custom Addon:** [`addons/kopma_pos_inventory`](addons/kopma_pos_inventory) (*KOPMA POS Configuration Guard* `v19.0.1.0.0`, LGPL-3) — membatasi perubahan konfigurasi sensitif POS hanya untuk POS Manager tanpa mengubah *native offline sync engine* Odoo.
- **Konfigurasi Lingkungan Uji:**
  - Mata uang `IDR`, pembayaran tunai, 2 terminal kasir dengan jurnal kas terpisah, dan stok terpusat (*shared stock*).
  - 30 produk simulasi non-timbangan dengan pelacakan kuantitas stok.
  - 4 akun uji untuk 3 peran aktor: `audit_admin`, `audit_kasir1`, `audit_kasir2`, dan `audit_gudang`.

---

## Struktur Repository

| Path | Deskripsi |
| --- | --- |
| [`FINAL_REPORT.md`](FINAL_REPORT.md) | Laporan akhir audit teknis, temuan, dan status kesiapan demo |
| [`START_ODOO.md`](START_ODOO.md) | Panduan menjalankan, menghentikan, dan rollback Odoo Docker |
| [`AUDIT_EXISTING_SYSTEM.md`](AUDIT_EXISTING_SYSTEM.md) | Hasil audit sistem Odoo existing sebelum eksperimen |
| [`IMPLEMENTATION_REPORT.md`](IMPLEMENTATION_REPORT.md) | Ringkasan perubahan dan konfigurasi yang diterapkan |
| [`REQUIREMENTS_TRACEABILITY_MATRIX.md`](REQUIREMENTS_TRACEABILITY_MATRIX.md) | Matriks keterlacakan kebutuhan (*Requirements Traceability Matrix*) |
| [`CHANGELOG.md`](CHANGELOG.md) | Catatan perubahan proyek |
| [`addons/kopma_pos_inventory/`](addons/kopma_pos_inventory/) | Modul kustom guard konfigurasi POS untuk Odoo 19 |
| [`documentation/project_management/`](documentation/project_management/) | Dokumen rencana proyek ([`PROJECT_PLAN.md`](documentation/project_management/PROJECT_PLAN.md)) & status aktual |
| [`documentation/diagrams/`](documentation/diagrams/) | Diagram sistem (Use Case, Activity, Sequence, ERD dalam format `.svg`) |
| [`documentation/screenshots/`](documentation/screenshots/) | Bukti tangkapan layar pengujian online, offline, dan konflik stok |
| [`documentation/paper/`](documentation/paper/) | Draft BAB IV Hasil & Pembahasan serta indeks referensi |
| [`scripts/`](scripts/) | Script otomasi audit, backend test, browser test, dan capture |
| [`testing/`](testing/) | Rencana uji ([`TEST_PLAN.md`](testing/test_cases/TEST_PLAN.md)), hasil Black Box, metrik, data mentah, dan instrumen evaluasi pengguna |

---

## Ringkasan Hasil Pengujian

### 1. Black-Box Testing (27 Kasus Uji)
Detail lengkap tersedia di [`testing/test_results/black_box.csv`](testing/test_results/black_box.csv) dan [`testing/test_results/BLACK_BOX_RESULTS.md`](testing/test_results/BLACK_BOX_RESULTS.md):

| Status | Jumlah |
| --- | :---: |
| **PASS** | 17 |
| **PARTIAL** | 9 |
| **FAIL** | 1 |
| **BLOCKED** | 0 |

### 2. Pengujian Offline–Online & Konflik Stok
- **Sinkronisasi Luring:** Transaksi yang dibuat saat terminal kasir terputus dari server dapat tersinkronisasi kembali ke backend saat koneksi pulih.
- **Konflik Stok (*Overselling*):** Pada skenario race dengan stok awal `3` unit (Kasir 1 membuat `5` transaksi luring dan Kasir 2 membuat `1` transaksi daring), hasil akhir stok menjadi **`-3`** (`3 - 5 - 1 = -3`) pada 2 run lengkap. Sinkronisasi tercatat konsisten secara matematis, namun pencegahan *overselling* berstatus **FAIL** pada perilaku standar Odoo 19 (dicatat sebagai temuan observasi objektif).

---

## Cara Menjalankan (Quick Start)

Panduan lengkap tersedia di [`START_ODOO.md`](START_ODOO.md).

1. Buka **Docker Desktop** dan pastikan Docker Engine sudah aktif.
2. Jalankan container database dan Odoo:
   ```powershell
   docker start odoo-19-db-1 odoo-19-odoo19-1
   ```
3. Akses Odoo melalui browser:
   - Database utama: `http://localhost:10019/web/login?db=kopma_paper19_v1`
   - Database demo/audit: `http://localhost:10019/web/login?db=kopma_paper19_v1_test`
4. Untuk menghentikan layanan dengan aman (pastikan antrean sinkronisasi POS sudah selesai dan sesi kasir ditutup terlebih dahulu):
   ```powershell
   docker stop odoo-19-odoo19-1
   docker stop odoo-19-db-1
   ```
   *(Jangan gunakan `docker compose down -v` agar volume data tidak terhapus.)*

---

## Diagram Sistem

- [Use Case Diagram](documentation/diagrams/use_case.svg)
- [Activity Diagram](documentation/diagrams/activity.svg)
- [Sequence Diagram](documentation/diagrams/sequence.svg)
- [Conceptual ERD](documentation/diagrams/erd_conceptual.svg)

---

## Keamanan & Integritas Akademik

- Seluruh eksperimen dijalankan pada database salinan uji (`kopma_paper19_v1_test`), bukan data asli koperasi.
- Folder `backups/`, dump database, arsip konfigurasi, serta file kredensial (`*credentials*`) dikecualikan melalui `.gitignore` dan **tidak diunggah** ke repository publik.
- Hasil pengujian hanya melaporkan temuan teknis yang benar-benar dijalankan; evaluasi 8 kasir nyata masih berstatus *pending* dan tidak diisi angka rekaan.
