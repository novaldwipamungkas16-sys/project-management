# Hasil black box

| ID | Fitur | Status | Hasil aktual | Bukti |
|---|---|---|---|---|
|BB01|Login administrator|PASS|Dashboard admin terautentikasi|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB02|Login kasir|PASS|Dashboard kasir terautentikasi|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB03|Login staf gudang|PASS|Dashboard gudang terautentikasi|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB04|Login tidak valid|PASS|Wrong login/password, tetap login|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB05|Pembatasan hak akses kasir|PARTIAL|RPC penggantian footer ditolak; cakupan semua field/URL belum lengkap|testing/raw_data/backend_results.json; testing/raw_data/backend_results_baseline.json|
|BB06|Penambahan produk|PARTIAL|20 produk dibuat ORM admin; UI create belum diuji|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB07|Pencarian produk|PASS|Pencarian Air Mineral menampilkan produk|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB08|Barcode|PARTIAL|Input scanner belum terbukti menambah keranjang; perlu uji fokus keyboard|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB09|Pembukaan sesi POS|PASS|Kasir2 buka kasir dan kontrol pembukaan lewat UI pada run1|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB10|Keranjang|PASS|Produk masuk keranjang|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB11|Perubahan kuantitas|PASS|Kuantitas 2 tampil|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB12|Total transaksi|PASS|Air Mineral 2 x3000 =6000|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB13|Pembayaran tunai|PASS|Pembayaran Berhasil pada browser dan paid backend|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB14|Kembalian|PARTIAL|Struk final: Total Rp6.000, Tunai Rp10.000, Kembalian Rp -4.000; interpretasi tanda belum tervalidasi; raw BB14 FAIL dipertahankan|testing/raw_data/ui_extra.json; documentation/screenshots|
|BB15|Tampilan struk|PASS|Struk HTML tampil; printer fisik tidak diuji|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB16|Penyimpanan online|PASS|UUID order ditemukan backend|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB17|Pergerakan stok|PASS|Stock moves done; kuantitas berkurang sesuai|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB18|Penerimaan barang|PARTIAL|Penerimaan ORM staf gudang done, 31 menjadi33; UI belum diuji|testing/raw_data/backend_results.json; testing/raw_data/backend_results_baseline.json|
|BB19|Stock opname|PARTIAL|Penyesuaian digital ORM 33 menjadi34; bukan hitung fisik|testing/raw_data/backend_results.json; testing/raw_data/backend_results_baseline.json|
|BB20|Riwayat transaksi|PASS|Daftar backend order tampil|testing/raw_data/screenshot_pages.json|
|BB21|Transaksi offline|PASS|Context offline menghasilkan struk|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB22|Sinkronisasi|PASS|Lima UUID offline diterima server|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB23|Duplikasi|PARTIAL|Reconnect dua kali tidak menambah duplikat; retry payload identik belum diuji|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB24|Konflik stok|FAIL|3-5-1=-3; overselling tidak dicegah; FAIL untuk kriteria mencegah overselling, bukan kegagalan sinkronisasi|testing/raw_data/browser_scenarios.json; testing/raw_data/final_test_snapshot.json|
|BB25|Penutupan sesi|PARTIAL|Admin ORM closed dan posted pada baseline; tutup sesi melalui UI kasir belum diuji|testing/raw_data/backend_results.json; testing/raw_data/backend_results_baseline.json|
|BB26|Laporan penjualan|PARTIAL|Halaman analisis tampil; rekonsiliasi nilai agregat laporan belum diuji|testing/raw_data/screenshot_pages.json|
|BB27|Laporan persediaan|PASS|Laporan stok 30 produk tampil|testing/raw_data/screenshot_pages.json|

PASS hanya untuk lingkup aktual di kolom hasil. PARTIAL bukan PASS. Raw ui_extra BB14 FAIL dipertahankan; tidak cukup bukti untuk menyebutnya hanya sampling terlalu dini. Pemeriksaan visual struk final menunjukkan Total Rp6.000, Tunai Rp10.000, Kembalian Rp -4.000. BB14 PARTIAL sampai interpretasi tanda dan rekonsiliasi pembayaran terverifikasi. BB25 baseline berhasil; pemanggilan ulang pada sesi closed ditolak dengan benar, bukan regresi aplikasi.
