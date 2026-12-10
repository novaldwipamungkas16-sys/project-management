# Laporan akhir audit — status PARSIAL TERUJI

## A. Kondisi sebelumnya
Odoo existing berjalan;10produk,2kasir,1pesanan Biskuit paid. Belum role gudang dan evaluasi offline yang terdokumentasi saat awal audit.
## B. Lokasi
C:/odoo-19; dokumentasi D:\KULIAH_UIN_MALANG\SMT 5\PROJECT MANAGEMENT\KOPMA_ODOO19_PROJECT.
## C. Database
kopma_paper19_v1 dipertahankan; kopma_paper19_v1_test hasil restore digunakan semua eksperimen. Snapshot akhir utama 1 pesanan/1 pembayaran/1 move dalam lingkup query/10 produk/1 sesi; test 47 pesanan/48 pembayaran/47 move dalam lingkup query/30 produk/3 sesi. Jumlah saja tidak membuktikan seluruh isi DB identik atau satu pembayaran per pesanan.
## D. Backup
D:\KULIAH_UIN_MALANG\SMT 5\PROJECT MANAGEMENT\KOPMA_ODOO19_PROJECT\backups\20261126_154905; dump dan archive konfigurasi/filestore/addons; ACL lokal terbatas. Restore diuji lewat registry dan UI.
## E. Masalah
Overselling -3; ACL pos.config native luas; timestamp sesi test kosong setelah close ORM; kategori duplikat; beberapa uji belum penuh.
## F. Perubahan
30produk simulasi,4akun3aktor,test guard konfigurasi; tidak mengubah core/engine sync atau paper asli. Perubahan belum dipromosikan ke DB utama.
## G. Modul/fungsi
POS, stock, l10n_id, project, account pendukung. Login, keranjang, tunai, struk, online/offline sync, stock moves teruji lingkup tercatat.
## H. Akun
Test: audit_admin, audit_kasir1, audit_kasir2, audit_gudang. Password tidak dicantumkan; file lokal terbatas backups/test_credentials.json.
## I. URL
http://localhost:10019/web/login?db=kopma_paper19_v1 ; demo test gunakan db=kopma_paper19_v1_test.
## J. Service
Lihat START_ODOO.md. Jangan stop sebelum transaksi antrean tersinkron.
## K. Black Box
{"PASS": 17, "FAIL": 1, "PARTIAL": 9, "BLOCKED": 0, "NOT TESTED": 0}. Detail27kasus di testing/test_results/black_box.csv.
## L. Offline-online
Dua run lengkap dan beberapa run tidak lengkap dipisah. Ringkasan metrics.csv; tidak mengklaim dua laptop fisik.
## M. Konflik
3-5-1=-3 pada2run lengkap. Sinkronisasi diterima, stok konsisten matematis, pencegahan overselling FAIL.
## N. Screenshot/diagram
Documentation/screenshots dan documentation/diagrams; manifest membedakan bukti dan kekurangan.
## O. Dokumentasi/BABIV
Documentation/paper/DRAFT_BAB_IV_HASIL_DAN_PEMBAHASAN.md. File asli tidak ditimpa.
## P. Belum selesai
8responden nyata; barcode hardware; UI penerimaan/opname/closekasir penuh; retry payload identik; interpretasi tanda kembalian BB14 dan rekonsiliasi pembayaran; audit seluruh fieldACL; screenshot setiap tahap; promosi aman keutama; hardening produksi.
## Q. Rekomendasi
Dahulukan barcode dan closeUI, evaluasi manusia; sepakati kebijakan pesanan sudah dibayar saat stokhabis. Jangan mengubah hasil standar menjadi klaim antinegatif.
## R. Kesiapan demo
SIAP BERSYARAT untuk demonstrasi teknis POS+Inventory+temuan offline pada DBtest. BUKAN selesai seluruh Definition of Done, bukan siap produksi atau submit paper empiris final.
