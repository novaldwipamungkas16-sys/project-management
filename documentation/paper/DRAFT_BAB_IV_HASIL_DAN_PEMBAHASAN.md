# DRAFT BAB IV HASIL DAN PEMBAHASAN

Dokumen baru, tidak mengubah paper asli. Hasil simulasi teknis lokal, bukan observasi operasional KOPMA atau penilaian8responden.

## 4.1 Implementasi Sistem
Odoo Community 19.0-20260908 dalam Docker dan PostgreSQL18. Existing10produk dan2kasir dipertahankan. Salinan test30produk, IDR, bahasaIndonesia, timezoneJakarta. Aktor admin, kasir, gudang dikonfigurasi. Gudang menerima2unit dan adjustment digital1unit lewat ORM; UI kedua operasi belum lengkap. Addon guard melarang perubahan field konfigurasi sensitif oleh kasir, diverifikasi RPC, tanpa menyentuh engine offline.

## 4.2 Implementasi Antarmuka
UI Odoo native minimarket, bukan restoran. Gambar10produk existing berupa ilustrasi simulasi. Bukti login, produk, kasir, pembayaran, struk, Inventory dan laporan di documentation/screenshots. Screenshot diambil browser asli; tidak mengedit pixel. Sebagian nama masih Inggris dan kategori belum konsisten.

## 4.3 Hasil Black Box Testing
Status ringkas: {"PASS": 17, "FAIL": 1, "PARTIAL": 9, "BLOCKED": 0, "NOT TESTED": 0}. PARTIAL tidak dihitung lulus. Pengujian ORM pendukung tidak disamakan dengan blackboxUI penuh.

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

## 4.4 Hasil Pengujian POS Offline-to-Online
Dua context Chrome independen pada satu perangkat, satu backend dan DB test. Jaringan context kasir1 diputus memakai Playwright set_offline, server tetap hidup. Produk dimuat dahulu. Run lengkap pertama baseline native; run lengkap kedua dengan guard konfigurasi tanpa perubahan sync. Waktu memakai perf_counter dan polling backend sekitar0,7detik; durasi ini bukan benchmark jaringan lapangan.

| Run | Skenario | Offline dibuat/diterima | Durasi detik | Stok awal/akhir | Selisih |
|---|---|---|---|---|---|
|1|B|1/1|0.7986287999956403|26.0/25.0|0.0|
|1|C|5/5|4.116599400003906|25.0/20.0|0.0|
|1|D|5/5|3.3313190000044415|3.0/-3.0|0.0|
|1|E|1/1|tidak diukur|20.0/19.0|0.0|
|2|B|1/1|3.5632310999935726|29.0/28.0|0.0|
|2|C|5/5|4.238003400008893|28.0/23.0|0.0|
|2|D|5/5|5.234154200006742|3.0/-3.0|0.0|
|2|E|1/1|tidak diukur|23.0/22.0|0.0|

Run pertama network_blocked dicatat oleh script yang belum mengassert hasil fetch; run kedua memperketat assert hasil blocked. Status offline context merupakan mekanisme nyata pada keduanya. Label tabel run 1 merujuk browser_scenarios_run1.json; run 2 merujuk browser_scenarios.json (run lengkap kedua, bukan file run2_incomplete). Delapan baris B/C/D/E memuat 24 transaksi offline diterima; skenario A online tidak termasuk denominator. Run2/3 tidak lengkap disimpan terpisah: A/B/C tercatat PASS, tetapi D/E belum lengkap dan tidak dicampur ke indikator run lengkap. Durasi E tidak diukur. Snapshot akhir test mencatat 47 pesanan dan 48 pembayaran, sehingga tidak boleh disimpulkan tepat satu record pembayaran per pesanan; rekonsiliasi pembayaran per order belum dilakukan.

## 4.5 Analisis Konflik Stok
Kedua run lengkap: stok3, online1, offline5, stokteoritis-3, aktual-3. Selisih0, tetapi negatif dan overselling terjadi. Semua transaksi target run lengkap diterima; UUID unik dibandingkan sebelum/sesudah. Pemeriksaan pembayaran dan move snapshot tersedia. Uji ini bukan bukti semua kemungkinan race atau retry aman. Koneksi dipulihkan setelah kasir2 menjual1unit; ini konflik stok tertunda, bukan uji dua commit SQL simultan.

## 4.6 Hasil Task-Based Evaluation
PENDING REAL PARTICIPANTS. Delapan staf kasir pengalaman minimal1bulan belum diuji. TCR manusia tidak dihitung. Form kosong disiapkan dalam testing/user_evaluation. Tidak ada pemeriksaan stok fisik.

## 4.7 Pembahasan
Integrasi transaksi dan stok berjalan pada skenario yang diuji. Offline memungkinkan struk lokal lalu penerimaan backend saat jaringan pulih. Kesamaan stok matematis tidak menjamin ketersediaan barang nyata. POS standar pada konfigurasi ini menerima penjualan melebihi stok. Perlu aturan operasional reservasi atau eskalasi pesanan sudah dibayar; varian resolusi konflik belum dibuat. Evaluasi manusia, printer fisik, barcode hardware, retry payload identik dan rekonsiliasi semua laporan masih diperlukan. Hasil terbatas simulasi satu laptop.
