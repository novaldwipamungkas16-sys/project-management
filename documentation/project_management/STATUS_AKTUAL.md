# Status aktual audit

Rencana PROJECT_PLAN.md dipertahankan sebagai rencana, bukan riwayat pelaksanaan.

| Sprint | Hasil aktual | Sisa |
|---|---|---|
| 1 | Audit,backup,restore,30produk test | Validasi master oleh pengelola,konsolidasi kategori |
| 2 | Dua POS,tunai,struk,move,3aktor test | Barcode,UI gudang,closekasirUI,ACL lengkap |
| 3 | Dua run lengkap offline/sync/konflik,rawdata | Replay payload identik,perangkat nyata,resolusi overselling |
| 4 | Form kosong dan draft hasil teknis | PENDING REAL PARTICIPANTS;8kasir nyata |

## Issue log aktual
- BUG-01 OPEN: BB24 stok-3; pencegahan overselling FAIL. Bukti metrics.csv. Tidak ada perubahan engine native.
- BUG-02 RESOLVED IN TEST: sesi closed tanpa stop_at dari harness ORM; perbaikan timestamp clone saja. Bukan waktu tutup historis presisi.
- BUG-03 OPEN: barcode belum terbukti masuk keranjang; input awal masuk pencarian.
- BUG-04 OPEN: struk menampilkan kembalian bertanda negatif; perlu pastikan konvensi dan UX.
- SECURITY-01 PARTIAL: guard field konfigurasi diuji RPC; bukan audit keamanan menyeluruh.

Perubahan dan acceptance per kasus lihat CHANGELOG.md, REQUIREMENTS_TRACEABILITY_MATRIX.md, testing/test_results. Belum ada penerimaan resmi pengelola atau dosen.
