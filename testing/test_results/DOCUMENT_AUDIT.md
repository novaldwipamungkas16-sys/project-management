# Audit klaim dokumentasi terhadap bukti JSON

## Ruang lingkup
Audit statis dokumen baru: FINAL_REPORT.md, AUDIT_EXISTING_SYSTEM.md, documentation/paper/DRAFT_BAB_IV_HASIL_DAN_PEMBAHASAN.md, testing/test_results/BLACK_BOX_RESULTS.md, black_box.csv, summary.json, metrics.json dan metrics.csv. Sumber pembanding: testing/raw_data/*.json yang disebut di bawah. Tidak menjalankan ulang transaksi, tidak mengakses database, backup atau kredensial, tidak mengubah paper asli maupun screenshot. RTM dan manifest screenshot dikerjakan terpisah oleh agen induk.

## Temuan dan koreksi

| ID | Temuan persis | Bukti | Tindakan |
|---|---|---|---|
| DA01 | Klaim BB14 PASS dan kembalian positif Rp4.000 tidak didukung. ui_extra.json BB14 berstatus FAIL, actual pembayaran Rp6.000/kembalian Rp0; ADDON_POS_REGRESSION terpotong pada `Kemb`, tidak membuktikan nilai akhir. Hasil pemeriksaan visual yang disampaikan agen induk atas 13_receipt_change.png: Total Rp6.000, Tunai Rp10.000, Kembalian Rp -4.000. | testing/raw_data/ui_extra.json; hasil pemeriksaan visual agen induk | BB14 menjadi PARTIAL sampai interpretasi tanda dan rekonsiliasi pembayaran selesai. Klaim sampling terlalu dini sebagai kepastian dihapus. Raw FAIL tidak diubah. |
| DA02 | Ringkasan 18 PASS/1 FAIL/8 PARTIAL menjadi usang setelah koreksi BB14. | Hitung programatik 27 baris black_box.csv | Summary dan tabel/ringkasan terkait diselaraskan: 17 PASS, 1 FAIL, 9 PARTIAL, 0 BLOCKED, 0 NOT TESTED. PARTIAL bukan kelulusan. |
| DA03 | Pernyataan semua order offline run tidak lengkap tidak diklaim diterima terlalu luas. Kedua file incomplete memuat A/B/C PASS dan orders_after pada B/C; kegagalan memuat Kasir2 menghalangi tahap konflik berikutnya. | browser_scenarios_run2_incomplete.json; browser_scenarios_run3_incomplete.json | Audit existing diperjelas: keberhasilan parsial A/B/C tetap diakui, D/E belum lengkap, file incomplete tidak masuk indikator dua run lengkap. |
| DA04 | Snapshot jumlah tidak membuktikan seluruh isi DB utama identik sebelum/sesudah. Snapshot test juga bukan bukti tepat satu pembayaran per order. | main_preservation_snapshot.json: orders=1, payments=1, moves=1, products=10, sessions=1; final_test_snapshot.json: orders=47, payments=48, moves=47, products=30, sessions=3 | Angka dan batas pembuktian ditambahkan pada laporan. `moves` disebut dalam lingkup query snapshot, bukan semua stock.move. Rekonsiliasi pembayaran per order belum dilakukan; selisih jumlah bukan otomatis bug. |
| DA05 | Klaim arsip backup dibaca ulang saat validasi dokumen tidak diverifikasi dalam audit ini dan berlawanan dengan batas akses tugas. | Tidak ada pembacaan backup dalam audit ini | Kalimat diganti: backup/restore adalah catatan audit sebelumnya, bukan validasi ulang arsip oleh audit dokumen. Keberhasilan restore tidak dibatalkan maupun diklaim diuji ulang. |
| DA06 | Label run 2 pada metrics berpotensi tertukar dengan file run2_incomplete; `None` pada durasi E bukan waktu nol. | browser_scenarios_run1.json; browser_scenarios.json; metrics.json; metrics.csv | Draft BAB IV menjelaskan pemetaan dua run lengkap dan menulis durasi E `tidak diukur`. |

## Verifikasi programatik yang berhasil

- black_box.csv: 27 ID kasus; status terhitung 17 PASS, 1 FAIL, 9 PARTIAL. Nilai sesuai summary.json.
- metrics.json dan metrics.csv: 8 baris, semua field bersesuaian; null durasi/seconds_per_transaction E sesuai sel CSV kosong.
- Run lengkap 1 = browser_scenarios_run1.json. Run lengkap 2 = browser_scenarios.json. Masing-masing skenario B/C/D/E menerima 1/5/5/1 order offline, total 24 order offline pada dua run lengkap. Skenario A online tidak termasuk denominator tersebut.
- Penerimaan dihitung dari UUID baru orders_after dibanding orders_before; skenario D memiliki 6 UUID baru, termasuk 1 transaksi online sehingga offline diterima 5. E dibanding after_second_reconnect. Durasi B/C/D serta stok awal/akhir cocok dengan metrics.
- Kedua D: initial=3, online_units=1, offline_units=5, theoretical=-3, actual=-3, difference=0. Sinkronisasi diterima, tetapi kriteria mencegah overselling tetap FAIL.
- E: after_first_reconnect dan after_second_reconnect tidak menambah jumlah order lagi pada dua run lengkap. Bukti ini terbatas reconnect, bukan retry payload identik atau semua kondisi concurrency.

## Hasil backend tidak boleh diratakan menjadi semua PASS

- backend_results_baseline.json: ACL_CONFIG FAIL; BB18 FAIL `Invalid field 'name' in 'stock.move'`; BB19 PASS 30 menjadi31; BB25 PASS sesi7 closed, journal3 posted oleh administrator.
- backend_results.json: ACL_CONFIG PASS; BB18 PASS picking26 done, 31 menjadi33; BB19 PASS 33 menjadi34; BB25 FAIL `This session is already closed.`
- Hasil baseline dan pemanggilan ulang merupakan peristiwa berbeda. Gagal runner BB18 baseline tidak boleh dihapus dari sejarah. Uji ulang ORM berhasil tidak membuktikan penerimaan UI selesai. BB25 pemanggilan ulang gagal pada sesi sudah closed bukan bukti semua penutupan sesi gagal. BB18/BB19/BB25 tetap PARTIAL untuk cakupan black-box UI.
- Screenshot_pages merekam tampilan historis 19 order dan 52 baris riwayat pergerakan; backend_results memuat 18 order dan 18 moves. Snapshot akhir kemudian 47 order/47 moves. Jangan menyamakan waktu tangkap atau lingkup query, atau mengklaim semua angka harus identik.

## Batas klaim dan privasi

Belum membuktikan evaluasi delapan peserta nyata, stok fisik, printer/scanner hardware, penutupan/penerimaan/opname UI lengkap, replay payload identik, semua field ACL, rekonsiliasi agregat laporan atau kesiapan produksi. Definition of Done belum lengkap. Pemeriksaan ini membandingkan artefak tersimpan, bukan validasi runtime baru.

Struk berisi QR/kode akses. Screenshot asli tetap tidak diedit dan lokal privat; jangan kirim lampiran publik. Pembatasan folder dan catatan privasi dikerjakan agen induk. Audit ini tidak menyentuh file screenshot.

## File diubah

- FINAL_REPORT.md
- AUDIT_EXISTING_SYSTEM.md
- documentation/paper/DRAFT_BAB_IV_HASIL_DAN_PEMBAHASAN.md
- testing/test_results/BLACK_BOX_RESULTS.md
- testing/test_results/black_box.csv
- testing/test_results/summary.json
- testing/test_results/DOCUMENT_AUDIT.md (baru)

Raw JSON, metrics.json, metrics.csv, paper asli, database dan screenshot dipertahankan. Tidak ada klaim seluruh Definition of Done selesai.
