# Landing Page Abon Ayam Krakatau

Landing page resmi **Krakatau Abon Indonesia**, dibuat dengan Streamlit.
Tampilannya responsif untuk desktop, tablet, dan HP.

## Isi folder

```
krakatau-landing/
├── app.py                 # halaman web + KONFIGURASI di bagian atas
├── requirements.txt       # daftar library (hanya streamlit)
├── .streamlit/config.toml # tema hitam-oranye & penyajian gambar statis
└── static/                # foto produk, logo, QR, favicon
```

## Mengubah isi (tanpa paham HTML)

Buka `app.py`, lalu ubah bagian **KONFIGURASI** paling atas:

| Yang diubah | Variabel |
|---|---|
| Nomor WhatsApp (tombol WA & tombol melayang muncul otomatis) | `WHATSAPP_NUMBER = "6281234567890"` |
| Akun Instagram | `INSTAGRAM_USERNAME = "namaakun"` |
| Harga, nama, deskripsi, foto produk | daftar `PRODUCTS` |
| Promo (otomatis hilang setelah tanggal `end`) | `PROMO` |
| Link toko Shopee | `SHOPEE_URL` |

Foto baru cukup ditaruh di folder `static/` lalu tulis nama filenya di `PRODUCTS`.

## Coba di komputer sendiri

```bash
pip install -r requirements.txt
streamlit run app.py
```

Buka http://localhost:8501

## Deploy gratis ke Streamlit Community Cloud

1. Buat repository baru di GitHub (mis. `krakatau-landing`), lalu upload **semua isi folder ini**,
   termasuk folder `.streamlit` dan `static`.
2. Buka https://share.streamlit.io dan login dengan akun GitHub.
3. Klik **Create app** → pilih repository tadi → *Main file path*: `app.py` → **Deploy**.
4. Setelah jadi, atur alamat web di **Settings → General → App URL**,
   mis. `krakatau-abon.streamlit.app`.

Setiap kali Anda mengubah `app.py` di GitHub, website ikut ter-update otomatis.

> Catatan: aplikasi gratis di Streamlit Cloud bisa "tertidur" bila lama tidak dikunjungi.
> Pengunjung pertama akan melihat tombol untuk membangunkannya (beberapa detik).
