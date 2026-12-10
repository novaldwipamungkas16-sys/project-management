# Requirements Traceability Matrix

ID AUD- dibuat saat audit, bukan nomor kebutuhan asli paper. Lokasi P mengacu PAPER_REFERENCE_INDEX.txt, bukan nomor halaman Word.

| ID | Kebutuhan paper | Lokasi | Implementasi | Existing | Perbaikan | Verifikasi/bukti |
|---|---|---|---|---|---|---|
|AUD-01|Sprint|P57, P58, P59, P60, P61|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-02|kasir|P11, P13, P14, P15, P16, P17, P18, P19, P31, P41, P42, P45, P49, P54, P55, P58, P59, P60, P61, P65|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-03|sinkron|P14, P15, P16, P18, P19, P20, P30, P31, P39, P45, P46, P47, P50, P54, P55, P60, P61, P66, P78, P80|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-04|konflik|P15, P16, P19, P46|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-05|Black Box|P77, P78|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-06|Task|P35, P79, P84|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|
|AUD-07|persediaan|P1, P11, P12, P13, P15, P16, P17, P19, P20, P26, P27, P29, P31, P33, P34, P35, P38, P39, P45, P49|Odoo POS/Inventory standar; addon hanya guard konfigurasi|10produk,2kasir,belumgudang|30produk dan3aktor di DB test|testing/test_results/BLACK_BOX_RESULTS.md; metrics.csv|

## Pemetaan terperinci

Baris AUD di atas adalah indeks topik, bukan bukti bahwa semua topik memiliki implementasi identik. Matriks terperinci berikut menjadi acuan status.

| ID | Kebutuhan paper | Referensi | Implementasi | Existing | Perbaikan/status | Verifikasi/bukti |
|---|---|---|---|---|---|---|
| REQ-01 | Community POS dan Inventory | P16,P55 | point_of_sale,stock | Terpasang | Dipertahankan | existing_audit.json; main_preservation_snapshot.json |
| REQ-02 | Produk,kategori,barcode,harga,stok | P58 | product.product,stock.quant,pos.category | 10 produk | 30 produk simulasi di test; kategori belum konsisten | final_test_snapshot.json; 05_products.png |
| REQ-03 | Admin,kasir,gudang | P65 | res.users,groups,ACL | Admin dan 2 kasir | 4 akun demo baru di test; guard konfigurasi; audit akses belum menyeluruh | ui_extra.json; backend_results.json |
| REQ-04 | Dua terminal satu backend | P19,P81 | pos.config1 dan 2 | Tersedia | Dua context Chrome, bukan dua laptop fisik | browser_scenarios_run1.json; browser_scenarios.json |
| REQ-05 | Buka/tutup sesi | P59,P66 | pos.session | Kasir1 terbuka | Pembukaan UI teruji; tutup UI kasir belum lengkap | browser_scenarios_run1.json; backend_results_baseline.json |
| REQ-06 | Cari dan pindai produk | P59,P78 | Search/barcode POS | Barcode tersedia | Search PASS; input scanner PARTIAL | ui_extra.json |
| REQ-07 | Keranjang,kuantitas,total | P66,P78 | pos.order.line | Tersedia | 2 Air Mineral,total6000 | ui_extra.json; 11_cart_quantity2.png |
| REQ-08 | Tunai,kembalian,struk | P16,P59,P78 | pos.payment,receipt | Biskuit6000 paid | Struk tunai10000,kembalian4000; printer fisik belum diuji | 13_receipt_change.png; ui_extra.json |
| REQ-09 | Penjualan terintegrasi stok | P13,P20,P59 | stock.picking,stock.move,stock.quant | Biskuit19 | Move done; stok berubah sebelum sesi tutup | final_test_snapshot.json; 17_stock_moves.png |
| REQ-10 | Offline,cache,indikator | P14,P30,P60 | IndexedDB native | Belum bukti awal | Offline context nyata,struk lokal | browser_scenarios.json; screenshot offline |
| REQ-11 | Sinkronisasi dan durasi | P18,P60,P83,P84 | Native sync dan polling UUID | Belum bukti awal | Lima order diterima pada dua run lengkap | metrics.csv; browser_scenarios.json |
| REQ-12 | Stok3,limaoffline,kasir2online | P81,P82 | Native POS Inventory | Produk uji stok3 | Dua run akhir-3; FAIL pencegahan overselling; selisih matematis0 | metrics.csv; final_test_snapshot.json |
| REQ-13 | Tanpa transaksi hilang/duplikat | P82,P84 | UUID,payment,picking | Belum bukti awal | UUID target run lengkap diterima; reconnect ulang tanpa duplikat; replay payload identik belum diuji | browser_scenarios.json; final_test_snapshot.json |
| REQ-14 | Gudang dan pemeriksaan stok | P65,P82 | Incoming picking,adjustment | Belum staf gudang | ORM penerimaan/adjustment teruji; UI PARTIAL; bukan stok fisik | backend_results.json |
| REQ-15 | Black Box | P77,P78 | UI dan bukti backend pendukung | Terbatas | 27 kasus; ORM tidak disamakan UI penuh | black_box.csv; BLACK_BOX_RESULTS.md |
| REQ-16 | 8 kasir,pengalaman minimal1bulan,TCR | P80,P83-P85 | Protokol task-based | Belum peserta | PENDING REAL PARTICIPANTS; TCR belum dihitung | testing/user_evaluation |
| REQ-17 | Empat sprint | P57-P61 | Backlog dan rencana relatif | Proyek8tugas | Dokumentasi audit,bukan riwayat sprint fiktif | documentation/project_management |
| REQ-18 | Usecase,activity,sequence,ERD | P64-P67 dan bagian model | ORM dan alur nyata | Rancangan paper | SVG konseptual,ERD subset | documentation/diagrams; verified_relations.json |
| REQ-19 | Tunai,nontimbangan,tanpaQRIS/limit/SHU | P16,P19,P55 | Pembayaran tunai,unit | Sesuai | Tidak menambah fitur luar scope | existing_audit.json; IMPLEMENTATION_REPORT.md |

REQ-* juga ID buatan audit, bukan nomor asli paper. Nama JSON mengacu testing/raw_data; metrics.csv dan black_box.csv mengacu testing/test_results; PNG mengacu documentation/screenshots. Nilai stok konflik dibuktikan snapshot backend, bukan dianggap terlihat pada screenshot kasir pascareconnect.

Evaluasi delapan kasir: PENDING REAL PARTICIPANTS. Diagram BABIII merupakan rancangan; diagram dokumentasi dibuat dari model ORM dan alur yang dieksekusi.
