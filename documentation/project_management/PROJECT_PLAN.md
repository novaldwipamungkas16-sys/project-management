# Rencana Proyek POS–Inventory KOPMA Padang Bulan

**Jenis dokumen:** rencana kerja, bukan laporan hasil.  
**Status:** DRAFT — menunggu penetapan penanggung jawab dan persetujuan pengelola.  
**Acuan:** `Paper_Odoo19_Kopma_Padang_Bulan_Lanjutan_BAB_II_III.docx`, terutama §3.2–3.4. Dokumen sumber dibaca sebagai rancangan, bukan bukti pelaksanaan. Paper dan basis data tidak diubah melalui penyusunan dokumen ini.

## 1. Tujuan dan batas ruang lingkup

Menyiapkan konfigurasi serta evaluasi pencatatan penjualan POS yang terhubung dengan kuantitas Inventory pada Odoo 19 Community, termasuk pemulihan transaksi setelah gangguan koneksi.

**Termasuk:** dua terminal kasir; produk non-timbangan dengan pelacakan kuantitas; pembayaran tunai; konfigurasi POS dan Inventory standar; transaksi daring; pesanan luring; sinkronisasi kembali; pemeriksaan pesanan hilang/ganda dan stok; instrumen evaluasi delapan kasir dengan pengalaman minimal satu bulan; pencatatan keterbatasan.

**Tidak termasuk:** QRIS/terminal pembayaran, limit belanja anggota, SHU, akuntansi lengkap, pengadaan otomatis, e-commerce, penerapan produksi, perubahan basis data produksi, serta pengembangan modul kustom tanpa persetujuan perubahan ruang lingkup. Barcode dan struk diuji sesuai perangkat yang tersedia; ketiadaan perangkat harus dinyatakan, bukan diganti klaim lulus.

**Prinsip:** kemampuan mencatat pesanan saat luring tidak membuktikan pencegahan penjualan melebihi stok. Stok negatif adalah temuan, bukan PASS pencegahan stok negatif. Dokumen ini tidak menetapkan hasil uji.

## 2. Peran dan tata kelola

| Peran rencana | Tanggung jawab | Penetapan orang |
|---|---|---|
| Koordinator proyek | Prioritas, jadwal, issue, persetujuan perubahan | Belum ditetapkan |
| Pengelola Kopma/pemilik proses | Validasi kebutuhan, izin lingkungan dan peserta, penerimaan | Belum dikonfirmasi |
| Konfigurator | Catat lingkungan, konfigurasi POS–Inventory di lingkungan uji berizin | Belum ditetapkan |
| Penguji/fasilitator | Jalankan protokol, catat waktu dan bukti, pisahkan bantuan | Belum ditetapkan |
| Pemeriksa bukti | Cocokkan pesanan, pergerakan stok, dan keputusan penerimaan | Belum ditetapkan |
| Peserta kasir | Tugas dan umpan balik sukarela | PENDING REAL PARTICIPANTS |

Satu orang boleh memegang beberapa peran jika dicatat; keputusan penerimaan sebaiknya diperiksa pihak selain pelaksana. Pertemuan rencana: pembukaan dan tinjauan setiap sprint. Tidak ada rapat atau persetujuan yang dianggap telah terjadi.

## 3. Work Breakdown Structure (WBS)

| WBS | Paket kerja | Keluaran rencana | Ketergantungan |
|---|---|---|---|
| 1.1 | Konfirmasi kebutuhan dan batasan | Daftar kebutuhan disetujui, peran | Izin pengelola |
| 1.2 | Audit awal dan baseline | Versi/build, modul, perangkat, konfigurasi jaringan, bukti awal | Akses sah |
| 1.3 | Siapkan lingkungan dan data uji | Rencana pemulihan, produk dan stok uji teridentifikasi | 1.2; izin tertulis sebelum perubahan |
| 2.1 | Konfigurasi POS | Dua terminal/sesi, tunai, produk non-timbangan | 1.3 |
| 2.2 | Konfigurasi Inventory | Pelacakan kuantitas, lokasi, alur pergerakan stok | 1.3 |
| 2.3 | Verifikasi alur daring | Catatan uji dan bukti transaksi–stok | 2.1–2.2 |
| 3.1 | Susun skenario luring dan race | Langkah, ID pesanan, definisi waktu, batas tunggu | 2.3 |
| 3.2 | Eksekusi teknis berizin | Log mentah, waktu, bukti backend, issue aktual | 3.1 |
| 3.3 | Rekonsiliasi dan perbaikan | Pesanan unik, stok, akar masalah dan uji ulang | 3.2 |
| 4.1 | Rekrut dan beri persetujuan | Delapan peserta memenuhi syarat | Izin pengelola, sukarela |
| 4.2 | Evaluasi berbasis tugas | Formulir asli, observasi, umpan balik | 3.3 dan 4.1 |
| 4.3 | Analisis dan serah terima | Ringkasan berbukti, daftar batasan, keputusan penerimaan | 4.2 |

## 4. Backlog empat sprint

Prioritas P0 = wajib untuk evaluasi inti; P1 = pendukung; P2 = pengembangan kelak. Semua item berikut berstatus **PLANNED**, bukan selesai.

| ID | Sprint | Prioritas | Kebutuhan/backlog | Kriteria item selesai |
|---|---|---|---|---|
| B01 | 1 | P0 | Tetapkan kebutuhan, peran, izin, scope | Baseline kebutuhan disetujui dan penanggung jawab bernama |
| B02 | 1 | P0 | Audit lingkungan dan rencana pemulihan | Versi/modul/perangkat/lokasi data dan batas akses tercatat |
| B03 | 1 | P0 | Siapkan produk uji berkuantitas | SKU, harga, lokasi dan stok awal dapat ditelusuri di lingkungan uji berizin |
| B04 | 2 | P0 | Siapkan dua terminal POS dan pembayaran tunai | Sesi/terminal dapat dibedakan dan transaksi daring dapat ditelusuri |
| B05 | 2 | P0 | Hubungkan transaksi dengan pergerakan stok | Bukti pesanan dan pergerakan stok cocok untuk uji daring |
| B06 | 2 | P1 | Periksa barcode dan struk | Bukti aktual tersedia atau keterbatasan perangkat dicatat |
| B07 | 3 | P0 | Uji lima pesanan luring dan pemulihan | Lima ID lokal dipetakan ke backend; waktu dan status aktual dicatat |
| B08 | 3 | P0 | Uji race stok awal tiga unit | Kasir 2 menjual minimal satu unit daring saat Kasir 1 luring; rekonsiliasi lengkap |
| B09 | 3 | P0 | Investigasi temuan dan uji ulang | Issue aktual punya bukti, dampak, tindak lanjut; hasil lama tidak ditimpa |
| B10 | 4 | P0 | Rekrut delapan kasir berpengalaman | Kelayakan dan persetujuan dicatat; saat ini PENDING REAL PARTICIPANTS |
| B11 | 4 | P0 | Evaluasi tugas dan umpan balik | Formulir asli lengkap; bantuan dan kegagalan tetap dicatat |
| B12 | 4 | P0 | Analisis dan penerimaan | Semua klaim punya bukti; issue terbuka dan keputusan pengelola terdokumentasi |
| B13 | Di luar empat sprint | P2 | Kustomisasi pencegahan overselling | Hanya setelah persetujuan perubahan scope; bukan janji fitur standar |

## 5. Timeline relatif sejak audit

**T0** adalah titik selesainya audit awal yang nanti dikonfirmasi koordinator. Tanggal kalender T0 belum ditetapkan dalam dokumen ini. Jadwal usulan delapan minggu berikut bukan rekonstruksi sejarah proyek; durasi adalah estimasi dan perlu disepakati.

| Rentang relatif | Sprint/milestone | Gerbang keluar |
|---|---|---|
| T0 | Baseline audit | Lingkungan, izin, batasan dan penanggung jawab jelas |
| Minggu 1–2 setelah T0 | Sprint 1: kebutuhan dan data | B01–B03 diperiksa; lingkungan uji berizin siap |
| Minggu 3–4 setelah T0 | Sprint 2: POS–Inventory | Alur daring dapat ditelusuri; instrumen disiapkan |
| Minggu 5–6 setelah T0 | Sprint 3: luring dan race | Data teknis dan issue tercatat; risiko sesi pengguna ditinjau |
| Minggu 7–8 setelah T0 | Sprint 4: evaluasi pengguna | Delapan peserta nyata selesai atau status tetap pending; analisis dan serah terima |

Rekrutmen dapat dimulai sejak Sprint 1, tetapi pengujian pengguna menunggu lingkungan aman dan izin. Jika peserta/akses belum tersedia, geser milestone dan dokumentasikan alasan; jangan mengisi data rekaan agar jadwal tampak selesai.

## 6. Risk register (risiko potensial, bukan temuan uji)

Penilaian rendah/sedang/tinggi bersifat awal dan perlu ditinjau pemilik risiko.

| ID | Risiko | Peluang | Dampak | Mitigasi/pemicu | Pemilik peran |
|---|---|---|---|---|---|
| R01 | Delapan kasir memenuhi syarat belum tersedia | Tinggi | Tinggi | Rekrut lebih awal; jadwal alternatif; tetap pending bila belum lengkap | Koordinator/pengelola |
| R02 | Pesanan luring hilang akibat reload/penutupan/cache dibersihkan | Sedang | Tinggi | Larang tindakan tersebut sampai backend terverifikasi; identifikasi setiap pesanan | Penguji |
| R03 | Overselling dan stok negatif saat race | Tinggi | Tinggi | Lingkungan uji terpisah, produk simulasi, catat temuan; jangan janji pencegahan | Konfigurator/penguji |
| R04 | Wi-Fi diputus tetapi jalur ke server lokal masih aktif | Sedang | Tinggi | Verifikasi keterjangkauan backend dan status terminal; isolasi hanya Kasir 1 | Penguji |
| R05 | Data produksi berubah atau sesi kasir lain terganggu | Sedang | Tinggi | Izin dan lingkungan uji terpisah, rencana pemulihan; hentikan jika scope salah | Koordinator |
| R06 | Waktu/pergerakan stok ditafsirkan tidak konsisten | Sedang | Tinggi | Tetapkan t0/t1, satu pencatat waktu, catat kapan stok diposting menurut konfigurasi | Pemeriksa bukti |
| R07 | Klaim lulus tanpa bukti atau jawaban peserta dibuat | Sedang | Tinggi | Pisahkan rencana, data mentah, dan hasil; audit ID bukti; CSV awal tanpa data | Pemeriksa bukti |
| R08 | Identitas/kredensial bocor pada bukti | Sedang | Tinggi | ID samaran, persetujuan rekaman, penyamaran tangkapan layar, tanpa sandi/token | Fasilitator |
| R09 | Perangkat barcode/printer tidak tersedia | Sedang | Sedang | Catat keterbatasan; uji pencarian manual secara terpisah, bukan bukti barcode | Konfigurator |

## 7. Issue awal dan keputusan yang diperlukan

Issue berikut berkaitan kesiapan rencana; bukan hasil pengujian fungsi.

| ID | Status | Issue | Tindak lanjut/penanggung jawab |
|---|---|---|---|
| I01 | PENDING REAL PARTICIPANTS | Delapan kasir berpengalaman minimal satu bulan belum tersedia | Pengelola konfirmasi rekrutmen dan jadwal; jangan membuat delapan baris jawaban |
| I02 | OPEN | T0 kalender, pemilik peran, izin eksekusi, dan jadwal belum ditetapkan di rencana | Koordinator minta konfirmasi |
| I03 | OPEN — perlu klarifikasi | §I paper menyebut tidak ada stok negatif sebagai syarat; §3.4 mengarah pada pencatatan temuan | Gunakan pemisahan sinkronisasi vs pencegahan stok negatif; konfirmasi dengan pembimbing, tanpa mengedit paper |
| I04 | OPEN — belum diverifikasi melalui dokumen ini | Bukti pelaksanaan dan ambang durasi yang disepakati belum menjadi dasar rencana | Penguji tetapkan baseline, batas observasi, dan bukti sebelum eksekusi |

Issue baru wajib mencatat ID, waktu, skenario, perilaku aktual, bukti, dampak, pemilik, tindakan, dan hasil uji ulang. Jangan menulis dugaan sebagai akar masalah terverifikasi.

## 8. Acceptance criteria dan aturan keputusan

| ID | Kriteria penerimaan | Bukti yang harus dikumpulkan |
|---|---|---|
| AC01 | Scope Odoo Community 19, POS–Inventory, tunai, non-timbangan, dua terminal terkonfirmasi | Metadata lingkungan dan konfigurasi aktual |
| AC02 | Alur daring dapat dicocokkan dari pesanan hingga pergerakan stok | ID pesanan, jumlah, pembayaran, bukti stok |
| AC03 | Seluruh lima pesanan luring unik diterima backend tanpa hilang/ganda | Pemetaan lima ID lokal ke ID backend, antrean terminal, pemeriksaan backend |
| AC04 | Durasi pemulihan diukur dengan definisi t0/t1 yang sama | Timestamp dan stopwatch; jika tidak selesai, durasi observasi dan alasan, bukan durasi sukses |
| AC05 | Race menggunakan stok awal 3, Kasir 1 lima order masing-masing 1 unit saat luring, Kasir 2 minimal satu order 1 unit daring pada produk sama | Log urutan dan bukti masing-masing kasir; kuantitas aktual Kasir 2 dicatat |
| AC06 | Stok akhir direkonsiliasi dengan transaksi/pergerakan yang benar-benar tercatat | Stok awal/akhir, order unik, stock move, lokasi, selisih, dan temuan |
| AC07 | Pencegahan stok negatif hanya boleh dinyatakan PASS bila benar-benar terbukti pada skenario | Jika stok negatif: FAIL untuk pencegahan; sinkronisasi dinilai terpisah; jika belum teramati: NOT RUN/BLOCKED |
| AC08 | Evaluasi pengguna melibatkan delapan kasir nyata, pengalaman minimal satu bulan, persetujuan sukarela | Daftar berkode, formulir tugas dan umpan balik asli; saat ini PENDING REAL PARTICIPANTS |
| AC09 | Serah terima tidak menyembunyikan issue, data hilang atau keterbatasan | Matriks klaim–bukti dan persetujuan pengelola |

Status pelaksanaan: **NOT RUN** sebelum diuji; **BLOCKED** jika prasyarat gagal; **PASS/FAIL** hanya setelah bukti diperiksa. Penyelesaian dokumentasi bukan kelulusan produk. Evaluasi dapat selesai dengan temuan kegagalan, tetapi produk tidak otomatis diterima untuk produksi. Tidak ada ambang durasi performa yang diklaim telah disepakati; sebelum eksekusi, pengelola menentukan ambang bila diperlukan. Batas tunggu pengamatan bukan target performa.

## 9. Perubahan, bukti, dan serah terima

Perubahan scope memerlukan catatan permintaan, alasan, dampak waktu/risiko, dan persetujuan pengelola sebelum diterapkan. Simpan data asli; koreksi hasil dengan versi baru dan alasan. Dilarang menimpa hasil gagal menggunakan hasil uji ulang.

Instrumen: `../../testing/user_evaluation/PROTOKOL_DAN_FORM.md`. Formulir CSV awal hanya header. Keluaran berikutnya harus memisahkan pengujian teknis oleh tim dari evaluasi pengguna nyata. Tidak ada perubahan DB maupun paper yang diizinkan oleh dokumen rencana ini.
