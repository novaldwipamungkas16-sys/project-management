# Rencana 27 kasus

- BB01: Login administrator
- BB02: Login kasir
- BB03: Login staf gudang
- BB04: Login tidak valid
- BB05: Pembatasan hak akses kasir
- BB06: Penambahan produk
- BB07: Pencarian produk
- BB08: Barcode
- BB09: Pembukaan sesi POS
- BB10: Keranjang
- BB11: Perubahan kuantitas
- BB12: Total transaksi
- BB13: Pembayaran tunai
- BB14: Kembalian
- BB15: Tampilan struk
- BB16: Penyimpanan online
- BB17: Pergerakan stok
- BB18: Penerimaan barang
- BB19: Stock opname
- BB20: Riwayat transaksi
- BB21: Transaksi offline
- BB22: Sinkronisasi
- BB23: Duplikasi
- BB24: Konflik stok
- BB25: Penutupan sesi
- BB26: Laporan penjualan
- BB27: Laporan persediaan

Ekspektasi pengujian dipisahkan dari observasi raw data. Offline: context.set_offline(True), server tetap hidup; 2 context terisolasi pada satu laptop, bukan 2 laptop fisik. Ukur perf_counter sejak pemulihan sampai polling UUID backend (resolusi sekitar0,7detik). Run1 probe network kurang tegas; run berikut memperbaiki assert hasil fetch blocked.
