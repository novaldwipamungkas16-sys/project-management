# Audit existing system

Audit aktual 2026-11-26T16:42:49.233867+07:00.
- Host Windows11; Docker Desktop; instalasi C:/odoo-19.
- Image odoo:19; versi 19.0-20260908; PostgreSQL image postgres:18 (detail versi perlu dibaca dari container).
- Community: modul web_enterprise tidak terpasang; tidak menggunakan fitur Enterprise.
- Python container dan versi PostgreSQL lihat log terminal audit; tidak memakai virtualenv host untuk server.
- Source /usr/lib/python3/dist-packages/odoo; standard addons di source/addons; custom /mnt/extra-addons, bind C:/odoo-19/addons.
- Config /etc/odoo/odoo.conf; data_dir /etc/odoo; filestore /etc/odoo/filestore; log /etc/odoo/odoo-server.log.
- Config eksplisit: addons_path=/mnt/extra-addons; db_name/dbfilter/db_host/db_port tidak ditetapkan di file. Koneksi berasal argumen entrypoint (rahasia tidak dicetak). Network service PostgreSQL internal, bukan wajib port host.
- HTTP localhost:10019, container8069; live Chrome login dan POS berfungsi.
- DB utama kopma_paper19_v1 valid, POS/stock/project terpasang; jumlahproduk10, jumlahpesanan1. Biskuit19, order261-1-000001 paid.
- Backup D:\KULIAH_UIN_MALANG\SMT 5\PROJECT MANAGEMENT\KOPMA_ODOO19_PROJECT\backups\20261126_154905. pg_dump custom berhasil direstore ke kopma_paper19_v1_test; registry ORM dan login UI test berhasil. Filestore test disalin. Isi backup dan kredensial tidak dibaca dalam audit dokumen ini; keberhasilan backup/restore merupakan catatan audit sebelumnya, bukan validasi ulang arsip.
- Zona waktu admin utama Asia/Bangkok; admin test Asia/Jakarta. Indonesia tersedia dan UI test terverifikasi.
- DB test:30produk,4akun demo baru (admin,2kasir,gudang). Modul guard konfigurasi hanya dipasang test.

## Masalah
1. POS User standar punya write pos.config: hak lebih luas dari kebutuhan. Guard field sensitif ditambahkan sebagai varian test. Hak operasional native dipertahankan.
2. Overselling: dua percobaan lengkap menghasilkan -3. Bukan diperbaiki menjadi0 karena itu akan menghilangkan temuan baseline.
3. Uji backend menutup sesi langsung tanpa stop_at memicu UI currency_id undefined. Akar pada compute last_session yang memanggil bool.astimezone. Perbaikan data sesi test saja menggunakan write_date sebagai timestamp pemulihan, bukan diklaim waktu penutupan presisi.
4. Sebagian menu masih Inggris, kategori Alat Tulis/Alat tulis terduplikasi; belum konsolidasi.
5. Root process warning saat shell; deployment localhost simulasi, bukan produksi aman.
6. Run2/3 terhenti sebelum sync konflik karena Kasir2 gagal muat; context sementara ditutup. Skenario A/B/C pada masing-masing raw run tercatat PASS dan B/C memiliki orders_after; tidak benar menganggap semua order offline run tersebut tidak diterima. Skenario konflik D/E belum lengkap. Raw run tidak lengkap disimpan; bukan digabung ke indikator run lengkap.

## Integritas existing
Tidak drop/reset/overwrite DB utama. Snapshot akhir mencatat 1 pesanan, 1 pembayaran, 1 move dalam lingkup query snapshot, 10 produk dan 1 sesi. Kesamaan jumlah bukan bukti seluruh isi DB identik sebelum/sesudah. Paper asli tidak diedit; hash saat akhir dicatat, hash pra-audit belum dicatat sehingga tidak diklaim perbandingan hash sebelum/sesudah.
