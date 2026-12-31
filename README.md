# QR Code Generator

Web app pembuat QR code persegi yang berjalan sepenuhnya di browser — hasil generate tidak disimpan di server.

**Live:** https://hendricsimarmata.github.io/qr-code-generator/

## Fitur

- **Jenis QR:** Link, Teks, WhatsApp, Telepon (pilihan bendera/kode negara), Google Maps, WiFi, Email, Sosial Media (pilih logo platform, isi username saja)
- **Desain:** 22 bentuk body, 12 eye frame, dan 19 eye ball (kotak, membulat, titik, belah ketupat, hati, bintang, kilau, bunga, daun, tetes, tanda tambah, silang, segitiga, segi enam/delapan, donat, kapsul, garis, bantal, titik-titik, garis putus, dll) dengan contoh gambar di dropdown, warna + gradasi + latar, peringatan kontras, logo di tengah (popup potong gambar: petak, bulat, atau utuh + ruang kosong transparan/putih/hitam, bisa digeser & zoom)
- **Bingkai:** garis tepi, garis ganda, sudut saja, badge + teks
- **Animasi:** gradasi bergerak, denyut halus, kilau menyapu — dengan contoh bergerak di dropdown
- **Save As:** PNG, JPG, SVG, EPS, PDF dengan pengaturan ukuran (px/cm/mm/inch + DPI); mode animasi hanya GIF dan SVG animasi
- **Privasi:** data dan logo tidak dikirim ke server. Draf pengaturan tersimpan otomatis di browser pengguna saja (password WiFi tidak disimpan) dan bisa dihapus kapan saja.

## Teknologi

Satu file `index.html` tanpa build step. Library via CDN: [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) untuk QR, [gifenc](https://github.com/mattdesl/gifenc) untuk ekspor GIF, dan [Simple Icons](https://simpleicons.org) untuk logo platform sosial media.

Dibuat oleh [Hendric Simarmata](https://github.com/HendricSimarmata).

## Pengembangan

Tidak ada build step: buka `index.html` di browser, atau jalankan smoke test-nya:

```bash
python3 tests/smoke_test.py
```

## Lisensi

[MIT](LICENSE) — bebas dipakai, diubah, dan disebarluaskan.

## Sponsor

Sandcovery sponsors this repository. Sandbox compute for testing this project is provided by [Sandcovery](https://www.sandcovery.com).
