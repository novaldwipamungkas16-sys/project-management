# Protokol dan Formulir Evaluasi Pengguna

**Jenis:** instrumen rencana, bukan laporan hasil.  
**Status peserta:** PENDING REAL PARTICIPANTS. Delapan kasir nyata dengan pengalaman operasional minimal satu bulan belum tersedia. Tidak ada respons, durasi, atau nilai hasil yang dibuat.  
**Acuan:** paper `Paper_Odoo19_Kopma_Padang_Bulan_Lanjutan_BAB_II_III.docx`, §3.4; rencana PM `../../documentation/project_management/PROJECT_PLAN.md`. Ini bukan kuesioner SUS dan tidak menghasilkan skor SUS.

## 1. Tujuan dan unit pencatatan

Amati penyelesaian tugas kasir, kebutuhan bantuan, durasi pemulihan antrean, kelengkapan pesanan, serta integritas stok Odoo 19 Community POS–Inventory. Lingkup: tunai, produk non-timbangan, dua terminal kasir. Pisahkan evaluasi manusia dari pengujian teknis: satu run race bersama tidak boleh dihitung sebagai dua run independen atau bukti delapan peserta.

Target delapan peserta diatur dalam empat pasangan; tiap pasangan dapat bertukar peran Kasir 1 dan Kasir 2 pada run baru agar setiap peserta mengalami peran luring. Ini rencana pengaturan, bukan jadwal pelaksanaan yang telah terjadi. Setiap run baru membutuhkan baseline stok dan antrean bersih di lingkungan uji berizin; dilarang mereset pesanan yang belum tersinkron.

## 2. Rekrutmen, persetujuan, dan privasi

1. Pengelola mengundang delapan staf kasir dengan pengalaman minimal satu bulan; tidak menggantinya dengan anggota pembeli atau jawaban tim teknis.
2. Fasilitator menjelaskan tujuan, tugas, perkiraan waktu sesi yang disepakati, risiko ketidaknyamanan, dan hak berhenti tanpa sanksi. Evaluasi menilai sistem, bukan prestasi kerja peserta.
3. Minta persetujuan ikut serta. Persetujuan foto/rekaman terpisah; menolak rekaman tidak berarti menolak evaluasi. Jika tidak setuju ikut, jangan jalankan tugas atau masukkan ke analisis peserta.
4. Gunakan kode peserta tanpa nama/NIM/nomor telepon pada CSV. Daftar penghubung identitas, jika diperlukan, disimpan terpisah dengan akses terbatas.
5. Gunakan data dan pembayaran simulasi; jangan gunakan uang pelanggan atau DB produksi. Jangan simpan sandi, token, OTP, atau isi pribadi pada bukti.
6. Tentukan penanggung jawab penyimpanan, pihak berakses, dan tanggal penghapusan sebelum sesi. Sampaikan kepada peserta. Semua masih perlu konfirmasi pengelola.

Naskah persetujuan: “Saya memahami tujuan dan tugas evaluasi ini. Keikutsertaan sukarela; saya boleh berhenti tanpa sanksi. Data akan dicatat memakai kode peserta. Saya menyetujui keikutsertaan.” Catat setuju/tidak pada formulir; persetujuan rekaman dicatat terpisah.

## 3. Prasyarat dan lembar persiapan

Sebelum sesi, penguji harus mengisi metadata berikut pada catatan sesi/bukti:

| Isian | Nilai sebelum pelaksanaan |
|---|---|
| Tanggal, fasilitator, pemeriksa bukti | Belum diisi |
| Versi/build Odoo, edisi, modul dan konfigurasi stok | Belum diverifikasi melalui protokol ini |
| Lingkungan uji berizin dan rencana pemulihan | Belum dikonfirmasi |
| Terminal, browser, sesi POS, kasir dan lokasi stok | Belum diisi |
| SKU produk sama, harga tunai, pelacakan kuantitas | Belum diisi |
| Batas observasi sinkronisasi (detik) dan alasan | Wajib disepakati sebelum run; bukan target performa |
| Jalur koneksi backend dan cara isolasi Kasir 1 | Wajib diuji sebelum run |
| Cara membuktikan backend menerima pesanan | Belum diisi |
| Kapan konfigurasi memperbarui stok/pergerakan | Wajib dipastikan agar tidak salah membaca stok tertunda |
| Rencana penyimpanan/penghapusan data dan persetujuan | Belum dikonfirmasi |

Jika prasyarat tidak aman atau tidak lengkap, catat BLOCKED dan jangan jalankan. Mematikan internet saja mungkin tidak memutus akses ke server lokal; isolasi harus benar-benar memutus komunikasi terminal Kasir 1 ke backend, tetapi Kasir 2 tetap daring. Gunakan cara yang diizinkan pengelola.

Peringatan operasional: jangan menutup, memuat ulang peramban, menghapus cache, atau mengganti sesi ketika masih ada antrean luring. Jangan mengubah DB atau konfigurasi produksi. Penyiapan/pemulihan stok hanya oleh petugas berwenang di lingkungan uji; dokumentasi ini sendiri tidak memberi izin eksekusi perubahan.

## 4. Urutan tugas dan kriteria observasi

Berikan instruksi sama kepada semua peserta. Demonstrasi singkat dilakukan sebelum tugas dan dicatat sebagai pelatihan, bukan hasil mandiri. Setelah tugas dimulai, bantuan isi tugas harus dicatat.

| ID tugas | Instruksi bagi peserta | Kriteria penyelesaian yang diamati |
|---|---|---|
| T01 | Buka sesi POS yang ditentukan dan temukan produk uji | Sesi dan produk benar; bukan akun/produk lain |
| T02 | Lakukan satu transaksi daring tunai satu unit pada produk uji | Pesanan dan pembayaran benar, bukti transaksi tersedia; penguji cocokkan backend |
| T03 | Pada peran Kasir 1, kenali status terputus dan buat lima pesanan terpisah, masing-masing satu unit | Lima referensi lokal tercatat; bukan satu pesanan berisi lima unit |
| T04 | Pada peran Kasir 2, selama Kasir 1 masih luring, lakukan minimal satu penjualan daring satu unit produk yang sama | Pesanan daring unik tercatat; jumlah aktual dicatat jika lebih dari satu |
| T05 | Pada peran Kasir 1, setelah koneksi dipulihkan, perhatikan proses sinkronisasi tanpa menutup sesi | Lima pesanan dapat dipetakan ke backend; bantuan, pesan, dan waktu dicatat |
| T06 | Bersama penguji, periksa catatan pesanan dan stok; jelaskan tindakan ketika ada peringatan/selisih | Peserta dapat menemukan informasi atau kesulitannya tercatat; verifikasi stok akhir tanggung jawab penguji |

T02 adalah run dasar terpisah. Jangan mengurangi stok baseline race memakai T02 tanpa menyiapkan ulang baseline berizin. Tugas di luar peran peserta pada suatu run dicatat **TIDAK_DITUGASKAN**, bukan gagal dan bukan pembagi TCR. Setelah pertukaran peran, gunakan run baru.

## 5. Skenario race wajib, bukan hasil yang diasumsikan

1. Penguji memastikan produk uji sama pada dua terminal, stok awal server tepat **3 unit**, kuantitas dilacak, dan tidak ada pesanan lama belum tersinkron. Catat bukti sebelum run.
2. Buka kedua sesi secara daring dan muat produk. Tentukan kode run, peserta Kasir 1/Kasir 2, dan pencatat waktu.
3. Putus komunikasi Kasir 1 ke backend saja. Buktikan status luring dan Kasir 2 tetap dapat mengirim pesanan.
4. Kasir 1 membuat **5 order terpisah, masing-masing 1 unit**, pembayaran tunai. Simpan referensi lokal dan bukti tiap order. Jika aplikasi menolak order, catat penolakan apa adanya; jangan memaksa bypass atau mengklaim lima berhasil dibuat.
5. Selama Kasir 1 masih luring, Kasir 2 membuat **minimal 1 order daring 1 unit produk yang sama**. Catat waktu, referensi backend, dan jumlah sebenarnya. Pastikan ada tumpang tindih interval; jika tidak, tandai deviasi skenario.
6. Pulihkan koneksi Kasir 1. Catat t0 sesuai definisi pengukuran di bawah. Jangan klik ulang pembayaran yang berisiko membuat transaksi baru.
7. Amati antrean, lalu cocokkan setiap referensi lokal ke pesanan backend. Catat t1 hanya ketika seluruh pesanan luring benar-benar diterima backend. Indikator hijau saja tidak cukup membuktikan kelengkapan.
8. Periksa jumlah pesanan unik, hilang, ganda, pergerakan stok, stok akhir pada lokasi yang sama, dan pesan kesalahan. Ikuti waktu posting stok sesuai konfigurasi dan catat jika butuh langkah tambahan setelah sinkronisasi; jangan masukkan langkah itu diam-diam ke waktu unggah.
9. Jika batas observasi tercapai sebelum selesai, hentikan pengukuran keberhasilan; catat belum selesai, durasi observasi, antrean tersisa, dan bukti. Pertahankan sesi agar petugas dapat memulihkan data secara aman.
10. Pemeriksa bukti menilai dimensi sinkronisasi, rekonsiliasi, dan pencegahan stok negatif secara terpisah. Semua deviasi dicatat; run yang tidak memenuhi prasyarat tidak dijadikan bukti skenario standar.

Jika seluruh penjualan melebihi stok diterima, stok dapat menjadi negatif. Hal itu harus dicatat sebagai temuan. Kelengkapan unggah tidak sama dengan pencegahan overselling. Pemeriksaan fisik hanya dilakukan bila barang fisik benar-benar digunakan; jika simulasi, catat tidak diukur dan jangan menciptakan angka stok fisik. Jangan menyatakan bahwa stok awal tiga unit memungkinkan enam penyerahan fisik tanpa tambahan stok.

## 6. Definisi pengukuran dan status

- **t0:** saat komunikasi Kasir 1 ke backend dinyatakan pulih; jika skenario memakai sinkronisasi manual, waktu perintah dijalankan dicatat dengan mode MANUAL. Pilih satu mode sebelum run; jangan mencampur mode tanpa penjelasan.
- **t1:** saat pesanan luring terakhir dari run dipastikan diterima backend. Simpan referensi bukti waktu. Gunakan satu stopwatch monoton untuk durasi; timestamp membantu penelusuran.
- **Durasi batch (detik):** selang t1 terhadap t0. Jika belum seluruh pesanan diterima, kosongkan durasi sukses dan isi durasi observasi serta jumlah diterima pada batas observasi. Kosong tidak sama dengan nol.
- **Durasi rata-rata per transaksi luring:** durasi batch dibagi jumlah order luring yang tersinkron pada batch lengkap. Ini rata-rata alokasi waktu batch, bukan latency masing-masing order. Jangan gabungkan batch terpotong ke rata-rata batch lengkap tanpa penjelasan.
- **Completion sinkronisasi:** jumlah referensi pesanan luring unik yang diterima backend dibagi jumlah referensi luring yang benar-benar dibuat. Untuk skenario standar harus ada lima; kurang dari lima adalah deviasi, bukan otomatis sukses skenario.
- **MANDIRI:** tugas selesai tanpa arahan setelah mulai. **DENGAN_BANTUAN:** selesai dengan arahan, isi bantuan wajib dicatat. **BELUM_SELESAI:** tugas telah dicoba tetapi belum selesai/gagal. **TIDAK_DITUGASKAN:** bukan tugas peserta pada run tersebut. **TIDAK_DIJALANKAN:** belum dicoba karena blokir/penundaan; bukan sukses.
- **TCR keseluruhan:** jumlah tugas MANDIRI ditambah DENGAN_BANTUAN dibagi tugas yang benar-benar dicoba, dinyatakan persen. Laporkan pula TCR mandiri dengan pembagi sama. Laporkan jumlah TIDAK_DIJALANKAN dan alasannya terpisah agar pengecualian tidak menyembunyikan kegagalan kesiapan. Jangan memasukkan TIDAK_DITUGASKAN.
- **Rekonsiliasi stok:** stok teoritis = stok awal + penerimaan/retur masuk sah − kuantitas penjualan keluar yang diposting. Untuk skenario standar tidak direncanakan penerimaan/retur; jika terjadi, catat deviasi dan movement terkait. Bandingkan stok aktual dengan stok teoritis pada lokasi dan waktu posting sama.
- **PASS/FAIL sinkronisasi:** PASS hanya bila semua lima order unik diterima tanpa hilang/ganda dan bukti lengkap; selain itu FAIL atau BLOCKED/NOT RUN sesuai sebab.
- **PASS/FAIL rekonsiliasi:** kesesuaian catatan stok dengan movement aktual; stok negatif yang aritmetis konsisten tetap temuan, tidak membuktikan ketersediaan barang fisik.
- **PASS/FAIL pencegahan negatif:** stok negatif berarti FAIL. PASS memerlukan bukti kendali nyata pada skenario; jangan simpulkan PASS hanya karena skenario tidak berjalan atau penjualan sedikit. Gunakan NOT RUN/BLOCKED jika belum dapat dinilai.

Tidak ada nilai hasil, ambang performa, rerata, atau tingkat keberhasilan yang disajikan sebelum data nyata tersedia. Jumlah peserta, tugas, order, dan run harus dilaporkan terpisah.

## 7. Formulir CSV kosong dan kamus ringkas

CSV disimpan UTF-8, pemisah koma; kolom berisi koma/kalimat panjang harus diberi tanda kutip oleh aplikasi CSV. Berkas awal **hanya header, nol baris data**. Tambahkan baris hanya setelah observasi/persetujuan nyata. Gunakan titik untuk desimal dan format waktu ISO 8601 beserta zona waktu. Sel kosong = belum diukur/tidak berlaku; jelaskan pada catatan, jangan isi nol rekaan.

| Berkas | Satu baris mewakili | Panduan pengisian |
|---|---|---|
| `PESERTA.csv` | Satu calon/peserta nyata berkode | Bulan pengalaman, kelayakan YA/TIDAK, persetujuan YA/TIDAK, rekaman YA/TIDAK; jangan isi nama |
| `OBSERVASI_TUGAS.csv` | Satu peserta × tugas × run | Status sesuai §6, bantuan, waktu tugas, bukti; hasil peran yang tidak ditugaskan harus jelas |
| `RUN_SINKRONISASI.csv` | Satu run bersama dua terminal | Tidak digandakan per peserta; metadata, t0/t1, stok, jumlah order, status tiap dimensi |
| `PESANAN.csv` | Satu order aktual | Terminal K1/K2, ONLINE/OFFLINE, referensi lokal/backend, jumlah unit, status penerimaan dan dugaan ganda |
| `UMPAN_BALIK.csv` | Satu peserta setelah sesi | Skala ad hoc 1–5 dan komentar, bukan SUS; kosong jika peserta tidak menjawab |

Pada `RUN_SINKRONISASI.csv`, `jumlah_luring_diterima_unik` menghitung ID lokal unik terpetakan; `jumlah_duplikat` menghitung pencatatan backend berlebih untuk identitas order yang sama. `jumlah_hilang` ditetapkan setelah verifikasi, bukan sekadar antrean menunggu. Status menunggu sampai batas waktu masuk catatan dan keputusan pemeriksa. Kolom stok fisik kosong jika tidak diperiksa. `stok_negatif` memakai YA/TIDAK hanya jika diobservasi.

Skala umpan balik: 1 sangat tidak setuju; 2 tidak setuju; 3 netral; 4 setuju; 5 sangat setuju. Pertanyaan:

1. “Alur transaksi tunai mudah saya ikuti.”
2. “Status koneksi dan antrean pesanan mudah saya pahami.”
3. “Saya memahami tindakan yang harus dilakukan saat koneksi pulih.”
4. “Secara keseluruhan saya puas dengan alur yang dicoba.”

Tanya terbuka: bagian tersulit, pesan/peringatan membingungkan, saran. Fasilitator tidak mengarahkan jawaban positif. Instrumen ad hoc ini belum diklaim tervalidasi; jangan membuat kategori kepuasan atau skor gabungan tanpa metode yang disepakati.

## 8. Penutupan dan pemeriksaan mutu

1. Beri peserta kesempatan bertanya dan menarik diri sesuai persetujuan; catat perubahan status tanpa mengarang respons pengganti.
2. Verifikasi semua antrean sebelum menutup sesi. Tangani antrean gagal oleh petugas berwenang tanpa menghapus bukti.
3. Periksa konsistensi ID peserta/run/order, status bantuan, bukti, dan satuan detik. Identifikasi nilai kosong dan deviasi.
4. Pisahkan hasil uji tim teknis, hasil peserta nyata, dan uji ulang. Jangan menganggap delapan baris formulir sebagai delapan peserta valid tanpa persetujuan/kelayakan.
5. Buat analisis hanya setelah data nyata tersedia. Jika kurang dari delapan peserta valid, tulis jumlah aktual dan status belum memenuhi target; jangan mengisi sisa secara sintetis.
6. Simpan temuan negatif dan keputusan penerimaan. Laporan hasil merupakan pekerjaan berikutnya, bukan isi dokumen ini.
