# Menjalankan Odoo

1. Buka Docker Desktop dan tunggu engine ready.
2. Jalankan `docker start odoo-19-db-1 odoo-19-odoo19-1`.
3. Buka database utama: http://localhost:10019/web/login?db=kopma_paper19_v1
4. Untuk audit demo: http://localhost:10019/web/login?db=kopma_paper19_v1_test
5. Login akun sesuai database. Akun `audit_admin`, `audit_kasir1`, `audit_kasir2`, `audit_gudang` hanya DB test. Password ada lokal terbatas di backups/test_credentials.json, tidak dibagikan dalam laporan.
6. Kasir: Dashboard POS, pilih register, Buka Kasir, kas awal sesuai uang, produk, Pembayaran, uang diterima, Validasi, tunggu struk. Pastikan antrean sinkron selesai sebelum logout/reload.
7. Gudang: Persediaan, penerimaan atau stok; adjustment hanya sesuai otorisasi. Data test bukan stok fisik.
8. Admin: Produk, pengguna, laporan; jangan ubah konfigurasi saat sesi belum selesai.

## Menghentikan
Selesaikan sinkronisasi dan tutup sesi melalui UI dahulu. `docker stop odoo-19-odoo19-1` menghentikan Odoo tanpa menghapus data. Bila perlu `docker stop odoo-19-db-1` sesudah Odoo berhenti. Jangan gunakan down -v.

## Rollback
Utamakan restore backup ke database BARU, bukan overwrite utama. Dump custom gunakan pg_restore, lalu salin filestore sesuai nama baru. Restore ini telah dicoba pada DB test. Archive konfigurasi memuat rahasia: jangan unggah publik. Addon test dapat di-uninstall lewat Apps hanya setelah backup baru; source core tidak diubah.
