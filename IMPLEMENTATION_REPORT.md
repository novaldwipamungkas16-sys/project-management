# Implementasi

Existing dipertahankan. Tambahan20produk simulasi, akun3aktor, timezoneJakarta diterapkan di salinan test. POS+Inventory native digunakan; offline engine tidak diubah. Addon kopma_pos_inventory hanya guard write field konfigurasi, bukan engine penyelesaian konflik. Belum dipromosikan ke utama karena pengujian hak akses belum menyeluruh. Cash journal tiap terminal terpisah; stok shared. Transaksi online mengurangi stok sebelum sesi ditutup.

Lihat AUDIT_EXISTING_SYSTEM.md dan testing/test_results.
