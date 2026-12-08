"""
Landing page Krakatau Abon Indonesia — dibangun dengan Streamlit.

Jalankan lokal :  streamlit run app.py
Deploy         :  lihat README.md

Semua data yang sering diubah (harga, kontak, promo) ada di bagian
KONFIGURASI di bawah ini. Ubah di sana saja, tidak perlu menyentuh HTML/CSS.
"""

import base64
from datetime import date, datetime
from html import escape
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

import streamlit as st
from PIL import Image

# ============================================================================
# KONFIGURASI — ubah bagian ini sesuai kebutuhan
# ============================================================================

BRAND = "Krakatau Abon Indonesia"
COMPANY = "PT Krakatau Abon Indonesia"
ADDRESS = "Serang, Banten 42167"
PIRT = "2013604020447-31"
SHOPEE_URL = "https://id.shp.ee/2EABafJf"

# Isi dengan format internasional tanpa "+" atau "0" di depan, mis. "6281234567890".
# Kosongkan ("") jika belum ada: tombol WhatsApp otomatis disembunyikan.
WHATSAPP_NUMBER = ""
WHATSAPP_GREETING = "Halo Krakatau Abon, saya mau tanya soal abon ayamnya."

# Isi username tanpa "@", mis. "krakatauabon". Kosongkan jika belum ada.
INSTAGRAM_USERNAME = ""

# Promo otomatis tampil sampai PROMO_END (zona waktu WIB), lalu hilang sendiri.
PROMO = {
    "show": True,
    "label": "Spesial Harbolnas",
    "title": "Diskon 10% + Rp25.000",
    "period": "10–16 Desember 2026",
    "end": date(2026, 12, 16),
    "terms": "Minimal pembelian Rp100.000 setelah diskon, selama voucher masih tersedia. "
             "Belanja via harbolnas.idea.or.id atau toko Shopee kami.",
}

PRODUCTS = [
    {
        "name": "Abon Ayam 350 gr",
        "badge": "Terlaris",
        "price": "Rp69.000",
        "image": "pouch350.jpg",
        "alt": "Abon Ayam Krakatau 350 gram dalam standing pouch",
        "rating": "★ 5.0 · 3 penilaian · 14 terjual",
        "desc": "Ukuran pas untuk stok harian. Gurih, berserat halus, enak untuk camilan dan bekal.",
        "specs": ["Standing pouch", "Netto 350 g", "Simpan di kulkas, tahan 3 bulan"],
        "featured": False,
    },
    {
        "name": "Paket Dua Hemat 2 × 300 gr",
        "badge": "Paling hemat",
        "price": "Rp109.000",
        "image": "paket.jpg",
        "alt": "Paket Dua Hemat Abon Ayam Krakatau, dua pouch 300 gram",
        "rating": "Cocok untuk hadiah & hampers",
        "desc": "Total 600 g, Rp11.000 lebih hemat daripada toples 600 g. Satu untuk di rumah, satu untuk dibagi.",
        "specs": ["2 standing pouch @300 g", "Masa simpan 6 bulan"],
        "featured": True,
    },
    {
        "name": "Abon Ayam 600 gr Toples",
        "badge": "Ukuran keluarga",
        "price": "Rp120.000",
        "image": "jar600.jpg",
        "alt": "Abon Ayam Krakatau 600 gram dalam toples",
        "rating": "Toples, mudah dibuka-tutup",
        "desc": "Rasa ayam yang bikin nostalgia, dalam toples besar untuk keluarga yang doyan abon.",
        "specs": ["Toples plastik", "Netto 600 g", "Masa simpan 6 bulan"],
        "featured": False,
    },
]
PRICE_NOTE = "Harga mengikuti etalase Shopee per 8 Desember 2026 dan dapat berubah."

# ============================================================================
# Akhir konfigurasi
# ============================================================================

HERE = Path(__file__).parent
STATIC = HERE / "static"


@st.cache_data(show_spinner=False)
def src(name: str) -> str:
    """Gambar di folder ./static dimuat langsung ke halaman (data URI).

    Cara ini tidak bergantung pada pengaturan static serving Streamlit,
    jadi gambar tetap tampil walau folder .streamlit tidak ikut ter-upload
    atau aplikasi diletakkan di subfolder repository.
    """
    path = STATIC / name
    if not path.exists():
        return ""
    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
            ".webp": "image/webp", ".svg": "image/svg+xml"}.get(path.suffix.lower(), "image/jpeg")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()

st.set_page_config(
    page_title="Abon Ayam Krakatau — Lezat di Setiap Seratnya",
    page_icon=Image.open(STATIC / "favicon.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)


def wa_link(text: str = WHATSAPP_GREETING) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(text)}" if WHATSAPP_NUMBER else ""


def promo_active() -> bool:
    today = datetime.now(ZoneInfo("Asia/Jakarta")).date()
    return PROMO["show"] and today <= PROMO["end"]


# ---------------------------------------------------------------------------
# Ikon (SVG garis, warna mengikuti currentColor)
# ---------------------------------------------------------------------------
def icon(name: str, size: int = 28, color: str = "#F7931E") -> str:
    """Ikon garis sebagai <img> data-URI (st.html tidak mengizinkan <svg> inline)."""
    paths = {
        "chicken": '<path d="M15.5 4.5a5 5 0 0 1 0 7.1l-4.6 4.6a3 3 0 0 1-4.2-4.2l4.6-4.6"/><path d="M6.7 16.2 4 19a1.5 1.5 0 1 0 2.1 2.1L8.8 18"/><path d="M11.3 7.4a5 5 0 0 1 4.2-2.9"/>',
        "leaf": '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19 13 11"/>',
        "nopreserve": '<path d="M9 3h6"/><path d="M10 3v6L5 18a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3"/><path d="M4 4l16 16"/>',
        "bowl": '<path d="M3 12h18"/><path d="M5 12a7 7 0 0 0 14 0"/><path d="M9 3c0 2 2 2 2 4M14 3c0 2 2 2 2 4"/>',
        "family": '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.2"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0"/><path d="M13.5 20a3.8 3.8 0 0 1 7.5-.5"/>',
        "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
        "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 3h3l2.6 12.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6"/>',
        "chat": '<path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4A8 8 0 1 1 20 11.5z"/>',
        "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
        "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    }
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{color}" '
           f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>')
    uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
    return f'<img class="ic" src="{uri}" width="{size}" height="{size}" alt="" aria-hidden="true">'


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

/* --- sembunyikan elemen bawaan Streamlit --- */
#MainMenu, header[data-testid="stHeader"], .stApp > footer, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], [data-testid="stSidebar"],
[data-testid="collapsedControl"] { display: none !important; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #0E0E0E !important; }
.block-container, [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }
[data-testid="stElementContainer"], .element-container { margin: 0 !important; width: 100% !important; }
html { scroll-behavior: smooth; }

/* --- token --- */
.kr { --or: #F7931E; --or-d: #C25E00; --ink: #0E0E0E; --ink-2: #161616; --line: #2E2E2E;
      --cream: #FFF8EF; --mut: #C9C9C9;
      font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #fff; background: var(--ink);
      line-height: 1.6; -webkit-font-smoothing: antialiased; }
.kr *, .kr *::before, .kr *::after { box-sizing: border-box; }
.kr img { max-width: 100%; display: block; }
.kr img:not(.ic) { height: auto; }
.kr a { color: inherit; text-decoration: none; }
.kr h1, .kr h2, .kr h3 { font-family: 'Anton', Impact, sans-serif; padding: 0; color: inherit; font-weight: 400; text-transform: uppercase;
      letter-spacing: .005em; line-height: 1.02; margin: 0; text-wrap: balance; }
.kr p { margin: 0; }
.wrap { width: 100%; max-width: 1180px; margin: 0 auto; padding: 0 24px; }
.sec { padding: 96px 0; scroll-margin-top: 72px; }
.eyebrow { font-size: 13px; font-weight: 800; letter-spacing: .2em; text-transform: uppercase; color: var(--or); }
.lead { font-size: 18px; color: #E4E4E4; max-width: 560px; }
.sec-head { display: flex; flex-direction: column; gap: 12px; margin-bottom: 44px; }
.sec-head h2 { font-size: clamp(36px, 5vw, 60px); }
.or { color: var(--or); }

/* --- tombol --- */
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px;
       padding: 0 26px; border-radius: 999px; font-weight: 800; font-size: 16px; transition: transform .15s, background .15s, box-shadow .15s; }
.btn:hover { transform: translateY(-2px); }
.btn:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
.btn-or { background: var(--or); color: #111 !important; box-shadow: 0 10px 30px -10px rgba(247,147,30,.7); }
.btn-or:hover { background: #FFA43B; }
.btn-ghost { border: 2px solid #fff; color: #fff !important; }
.btn-ghost:hover { background: rgba(255,255,255,.14); }
.kr .ic { flex-shrink: 0; display: inline-block; }
.btn-dark { background: #111; color: #fff !important; }
.btn-dark:hover { background: #2a2a2a; }
.btn-sm { min-height: 44px; padding: 0 18px; font-size: 14px; }

/* --- nav --- */
.nav { position: sticky; top: 0; z-index: 50; background: rgba(14,14,14,.92); backdrop-filter: blur(10px);
       border-bottom: 1px solid var(--line); }
.nav .wrap { display: flex; align-items: center; justify-content: space-between; gap: 16px; height: 72px; }
.kr .nav-logo img { height: 44px; width: auto; border-radius: 6px; }
.nav-links { display: flex; gap: 28px; font-size: 15px; font-weight: 600; color: #DADADA; }
.nav-links a:hover { color: var(--or); }

/* --- promo bar --- */
.promo-bar { background: var(--or); color: #111; font-size: 14px; font-weight: 700; text-align: center; padding: 10px 16px; }
.promo-bar a { text-decoration: underline !important; text-underline-offset: 3px; }

/* --- hero --- */
.hero { position: relative; overflow: hidden; padding: 72px 0 88px; }
.hero::after { content: ""; position: absolute; right: -180px; top: 120px; width: 620px; height: 620px;
               border-radius: 50%; background: var(--or); z-index: 0; }
.hero .wrap { position: relative; z-index: 1; display: grid; grid-template-columns: 1.1fr .9fr; gap: 48px; align-items: center; }
.hero h1 { font-size: clamp(56px, 8.4vw, 112px); line-height: .96; margin: 16px 0 22px; }
.hero .cta { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 32px; }
.trust { display: flex; flex-wrap: wrap; gap: 10px 26px; margin-top: 36px; font-size: 14px; font-weight: 600; color: #DCDCDC; }
.trust span { display: inline-flex; align-items: center; gap: 8px; }
.trust .ic { color: var(--or); }
.hero-visual { position: relative; }
.hero-visual img { width: 100%; aspect-ratio: 4/5; object-fit: cover; object-position: center 80%; border-radius: 28px; border: 6px solid #0E0E0E;
                   box-shadow: 0 40px 80px -30px rgba(0,0,0,.8); }
.price-tag { position: absolute; left: -22px; bottom: 34px; background: #111; border: 2px solid var(--or); border-radius: 18px;
             padding: 14px 20px; box-shadow: 0 20px 40px -16px rgba(0,0,0,.7); }
.price-tag small { display: block; font-size: 12px; font-weight: 700; color: var(--mut); letter-spacing: .08em; text-transform: uppercase; }
.price-tag b { font-family: 'Anton', sans-serif; font-weight: 400; font-size: 32px; color: var(--or); }

/* --- stats strip --- */
.stats { background: var(--or); color: #111; }
.stats .wrap { display: grid; grid-template-columns: repeat(4, 1fr); }
.stat { padding: 28px 20px; border-left: 1px solid rgba(0,0,0,.25); }
.stat:first-child { border-left: 0; padding-left: 0; }
.stat b { display: block; font-family: 'Anton', sans-serif; font-weight: 400; font-size: 42px; line-height: 1; }
.stat span { display: block; margin-top: 6px; font-size: 14px; font-weight: 700; }

/* --- keunggulan --- */
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.feat { background: var(--ink-2); border: 1px solid var(--line); border-radius: 20px; padding: 26px; transition: border-color .2s, transform .2s; }
.feat:hover { border-color: var(--or); transform: translateY(-3px); }
.feat .ic { color: var(--or); }
.kr .feat h3 { font-family: 'Plus Jakarta Sans', sans-serif !important; font-weight: 800; text-transform: none; font-size: 19px; margin: 14px 0 6px; letter-spacing: 0; }
.feat p { font-size: 15px; color: var(--mut); }

/* --- produk --- */
.light { background: var(--cream); color: #141414; }
.light .eyebrow { color: var(--or-d); }
.light .lead { color: #3A3A3A; }
.products { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; align-items: stretch; }
.card { background: #fff; border: 2px solid #111; border-radius: 24px; overflow: hidden; display: flex; flex-direction: column; }
.card.featured { background: #111; color: #fff; border-color: #111; box-shadow: 0 30px 60px -30px rgba(0,0,0,.6); }
.card-img { position: relative; }
.card-img img { width: 100%; aspect-ratio: 1/1; object-fit: cover; }
.badge { position: absolute; left: 16px; top: 16px; background: var(--or); color: #111; font-size: 12px; font-weight: 800;
         letter-spacing: .12em; text-transform: uppercase; padding: 6px 12px; border-radius: 999px; }
.card-body { padding: 22px 22px 24px; display: flex; flex-direction: column; gap: 8px; flex: 1; }
.card-meta { font-size: 13px; font-weight: 700; color: #555; }
.card.featured .card-meta { color: #CFCFCF; }
.card h3 { font-size: 28px; line-height: 1.1; }
.price { font-size: 28px; font-weight: 800; color: var(--or-d); }
.card.featured .price { color: var(--or); }
.card-desc { font-size: 15px; color: #3A3A3A; }
.card.featured .card-desc { color: #E6E6E6; }
.kr .specs { list-style: none; padding: 0 !important; margin: 4px 0 0 !important; display: flex; flex-wrap: wrap; gap: 6px; }
.kr .specs li { margin: 0 !important; font-size: 12.5px; font-weight: 700; padding: 5px 10px; border-radius: 999px; background: #F3ECE2; color: #333; }
.card.featured .specs li { background: #262626; color: #E6E6E6; }
.card .btn { margin-top: auto; width: 100%; }
.card-body .spacer { flex: 1; min-height: 8px; }
.note { margin-top: 36px; font-size: 13px; color: #555; text-align: center; }

/* --- semua umur --- */
.ages { display: grid; grid-template-columns: .9fr 1.1fr; gap: 48px; align-items: center; }
.ages-img img { width: 100%; aspect-ratio: 4/5; object-fit: cover; border-radius: 28px; }
.moments { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
.moment { border-top: 3px solid var(--or); padding-top: 14px; }
.moment b { display: block; font-size: 17px; }
.moment span { font-size: 15px; color: var(--mut); }

/* --- tentang --- */
.about { display: grid; grid-template-columns: 1.1fr .9fr; gap: 56px; align-items: center; }
.about p { font-size: 17px; color: #2B2B2B; }
.about p + p { margin-top: 14px; }
.about-img { position: relative; }
.about-img img { width: 100%; aspect-ratio: 4/5; object-fit: cover; border-radius: 28px; }
.vm { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 28px; }
.vm div { background: #111; color: #fff; border-radius: 18px; padding: 20px 22px; }
.vm h3 { color: var(--or); font-size: 24px; margin-bottom: 8px; }
.vm p, .vm li { font-size: 14.5px; color: #E6E6E6; }
.vm ul { margin: 0; padding-left: 18px; }
.legal { margin-top: 22px; display: inline-flex; gap: 10px; align-items: center; font-size: 14px; font-weight: 700; color: #141414;
         background: #fff; border: 2px solid #111; border-radius: 999px; padding: 8px 16px; }
.legal .ic { color: var(--or-d); }

/* --- komposisi & FAQ --- */
.faq-wrap { display: grid; grid-template-columns: .8fr 1.2fr; gap: 48px; align-items: start; }
.compo { background: var(--ink-2); border: 1px solid var(--line); border-radius: 20px; padding: 26px; }
.compo h3 { font-size: 26px; color: var(--or); margin-bottom: 12px; }
.compo p { font-size: 15px; color: #DADADA; }
.compo p + p { margin-top: 10px; }
.faq details { border-bottom: 1px solid var(--line); padding: 18px 0; }
.faq summary { cursor: pointer; list-style: none; font-size: 17px; font-weight: 700; display: flex; justify-content: space-between; gap: 16px; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 700; font-size: 26px; color: var(--or); line-height: 1; }
.faq details[open] summary::after { content: "–"; }
.faq details p { margin-top: 10px; font-size: 15.5px; color: var(--mut); }

/* --- cara pesan --- */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.step { background: #fff; border: 2px solid #111; border-radius: 20px; padding: 24px; }
.step b { font-family: 'Anton', sans-serif; font-weight: 400; font-size: 44px; color: var(--or-d); line-height: 1; }
.kr .step h3 { font-family: 'Plus Jakarta Sans', sans-serif !important; text-transform: none; font-weight: 800; font-size: 19px; margin: 10px 0 4px; letter-spacing: 0; }
.step p { font-size: 15px; color: #3A3A3A; }
.order-box { margin-top: 22px; display: grid; grid-template-columns: auto 1fr; gap: 28px; align-items: center; background: #111; color: #fff;
             border-radius: 24px; padding: 26px; }
.kr .order-box > img { width: 150px; height: 150px; border-radius: 12px; background: #fff; padding: 8px; }
.order-box h3 { font-size: 30px; }
.order-box p { color: #D6D6D6; margin-top: 6px; }
.order-box .cta { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 16px; }

/* --- CTA akhir & footer --- */
.final { background: var(--or); color: #111; text-align: center; padding: 88px 0; }
.final h2 { font-size: clamp(40px, 6.4vw, 84px); }
.final p { font-size: 18px; font-weight: 600; margin: 14px auto 28px; max-width: 560px; }
.foot { padding: 48px 0 40px; border-top: 1px solid var(--line); font-size: 14px; color: #BDBDBD; }
.foot .wrap { display: grid; grid-template-columns: 1.4fr 1fr 1fr; gap: 32px; }
.foot h4 { margin: 0 0 10px; color: #fff; font-size: 14px; letter-spacing: .12em; text-transform: uppercase; }
.foot a:hover { color: var(--or); }
.kr .foot ul { list-style: none; padding: 0 !important; margin: 0 !important; display: grid; gap: 6px; }
.copy { text-align: center; font-size: 13px; color: #8A8A8A; padding: 0 24px 32px; }
.fab { position: fixed; right: 20px; bottom: 20px; z-index: 60; width: 60px; height: 60px; border-radius: 50%;
       background: #25D366; color: #fff !important; display: flex; align-items: center; justify-content: center;
       box-shadow: 0 12px 30px -8px rgba(0,0,0,.6); }

/* --- responsive --- */
@media (max-width: 960px) {
  .nav-links { display: none; }
  .hero .wrap, .ages, .about, .faq-wrap { grid-template-columns: 1fr; }
  .hero { padding: 48px 0 64px; }
  .hero::after { width: 420px; height: 420px; right: -160px; top: auto; bottom: -60px; }
  .hero-visual { max-width: 440px; margin: 0 auto; width: 100%; }
  .price-tag { left: 12px; }
  .grid3, .products, .steps { grid-template-columns: 1fr 1fr; }
  .stats .wrap { grid-template-columns: repeat(2, 1fr); }
  .stat:nth-child(3) { border-left: 0; padding-left: 0; }
  .stat:nth-child(n+3) { border-top: 1px solid rgba(0,0,0,.25); }
  .foot .wrap { grid-template-columns: 1fr 1fr; }
  .ages-img { order: 2; }
  .about-img { max-width: 440px; }
}
@media (max-width: 620px) {
  .sec { padding: 64px 0; }
  .wrap { padding: 0 18px; }
  .nav .wrap { height: 64px; }
  .kr .nav-logo img { height: 38px; }
  .lead { font-size: 16.5px; }
  .grid3, .products, .steps, .moments, .vm { grid-template-columns: 1fr; }
  .hero .cta .btn { width: 100%; }
  .stat { padding: 20px 12px; }
  .stat b { font-size: 34px; }
  .order-box { grid-template-columns: 1fr; text-align: center; justify-items: center; }
  .order-box .cta { justify-content: center; }
  .order-box .cta .btn { width: 100%; }
  .foot .wrap { grid-template-columns: 1fr; }
  .hero-visual img, .ages-img img, .about-img img { aspect-ratio: 1 / 1; }
}
</style>
"""


# ---------------------------------------------------------------------------
# Bagian-bagian halaman
# ---------------------------------------------------------------------------
def shop_btn(label: str = "Beli di Shopee", cls: str = "btn-or") -> str:
    color = "#111111" if cls == "btn-or" else "#FFFFFF"
    return (f'<a class="btn {cls}" href="{SHOPEE_URL}" target="_blank" rel="noopener">'
            f'{icon("cart", 20, color)}{label}</a>')


def wa_btn(label: str = "Chat WhatsApp", cls: str = "btn-ghost", text: str = WHATSAPP_GREETING) -> str:
    link = wa_link(text)
    return (f'<a class="btn {cls}" href="{link}" target="_blank" rel="noopener">{icon("chat", 20, "#FFFFFF")}{label}</a>'
            if link else "")


def nav() -> str:
    return f"""
<nav class="nav" aria-label="Navigasi utama"><div class="wrap">
  <a class="nav-logo" href="#top" aria-label="Krakatau Abon Indonesia, kembali ke atas">
    <img src="{src('logo.jpg')}" alt="Logo Abon Ayam Krakatau" width="122" height="44"></a>
  <div class="nav-links">
    <a href="#produk">Produk</a><a href="#keunggulan">Keunggulan</a>
    <a href="#tentang">Tentang Kami</a><a href="#faq">FAQ</a><a href="#pesan">Cara Pesan</a>
  </div>
  <a class="btn btn-or btn-sm" href="{SHOPEE_URL}" target="_blank" rel="noopener">{icon("cart", 18, "#111111")}Beli Sekarang</a>
</div></nav>"""


def promo_bar() -> str:
    if not promo_active():
        return ""
    return (f'<div class="promo-bar">{escape(PROMO["label"])} {escape(PROMO["period"])}: '
            f'<strong>{escape(PROMO["title"])}*</strong> · '
            f'<a href="{SHOPEE_URL}" target="_blank" rel="noopener">Belanja sekarang</a></div>')


def hero() -> str:
    return f"""
<header class="hero" id="top"><div class="wrap">
  <div>
    <div class="eyebrow">{escape(COMPANY)} · Serang, Banten</div>
    <h1>Lezat di setiap <span class="or">seratnya.</span></h1>
    <p class="lead">Abon ayam asli dari dada ayam fillet, dimasak dengan santan, gula aren, dan bumbu rempah.
      Gurihnya cocok untuk anak-anak sampai kakek-nenek.</p>
    <div class="cta">
      {shop_btn("Beli di Shopee")}
      <a class="btn btn-ghost" href="#produk">Lihat produk {icon("arrow", 20, "#FFFFFF")}</a>
    </div>
    <div class="trust">
      <span>{icon("check", 18)}60% daging dada ayam</span>
      <span>{icon("check", 18)}Tanpa pengawet</span>
      <span>{icon("check", 18)}Terdaftar P-IRT</span>
    </div>
  </div>
  <div class="hero-visual">
    <img src="{src('paket.jpg')}" alt="Kemasan Abon Ayam Krakatau hitam dan oranye" width="800" height="1000">
    <div class="price-tag"><small>Mulai dari</small><b>Rp69.000</b></div>
  </div>
</div></header>"""


def stats() -> str:
    items = [("10 thn", "berjualan di Shopee"), ("5.0 ★", "rating pembeli 350 gr"),
             ("60%", "daging dada ayam"), ("6 bln", "masa simpan pouch & toples")]
    cells = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in items)
    return f'<section class="stats" aria-label="Fakta singkat"><div class="wrap">{cells}</div></section>'


def features() -> str:
    data = [
        ("chicken", "Dada ayam asli", "Fillet dada ayam jadi bahan utama, 60% dari komposisi. Seratnya terasa, bukan sekadar tepung."),
        ("leaf", "Rempah alami", "Santan, gula aren, dan bumbu rempah untuk gurih-manis khas abon rumahan."),
        ("nopreserve", "Tanpa pengawet", "Dimasak lalu disangrai kering perlahan dengan cara tradisional."),
        ("bowl", "Siap santap", "Tinggal tabur ke nasi hangat, bubur, atau roti. Tidak perlu dimasak lagi."),
        ("family", "Ramah semua umur", "Serat halus dan lembut, mudah dikunyah anak sampai lansia."),
        ("shield", "Terdaftar P-IRT", f"Diproduksi {COMPANY}, Serang, Banten. P-IRT No. {PIRT}."),
    ]
    cards = "".join(f'<div class="feat">{icon(i, 32)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in data)
    return f"""
<section class="sec" id="keunggulan"><div class="wrap">
  <div class="sec-head"><div class="eyebrow">Kenapa Krakatau</div>
    <h2>Enak buat si kecil, <span class="or">pas buat eyang.</span></h2></div>
  <div class="grid3">{cards}</div>
</div></section>"""


def products() -> str:
    cards = []
    for p in PRODUCTS:
        specs = "".join(f"<li>{escape(s)}</li>" for s in p["specs"])
        cls = "card featured" if p["featured"] else "card"
        btn_cls = "btn-or" if p["featured"] else "btn-dark"
        cards.append(f"""
<article class="{cls}">
  <div class="card-img"><img src="{src(p['image'])}" alt="{escape(p['alt'])}" loading="lazy" width="600" height="600">
    <span class="badge">{escape(p['badge'])}</span></div>
  <div class="card-body">
    <div class="card-meta">{escape(p['rating'])}</div>
    <h3>{escape(p['name'])}</h3>
    <div class="price">{escape(p['price'])}</div>
    <p class="card-desc">{escape(p['desc'])}</p>
    <ul class="specs">{specs}</ul>
    <div class="spacer"></div>
    <a class="btn {btn_cls}" href="{SHOPEE_URL}" target="_blank" rel="noopener">{icon("cart", 20, "#111111" if p["featured"] else "#FFFFFF")}Beli di Shopee</a>
  </div>
</article>""")
    return f"""
<section class="sec light" id="produk"><div class="wrap">
  <div class="sec-head"><div class="eyebrow">Katalog produk</div><h2>Pilih ukuranmu.</h2>
    <p class="lead">Varian rasa Original. Semua produk dikirim langsung dari dapur kami di Serang, Banten.</p></div>
  <div class="products">{''.join(cards)}</div>
  <p class="note">{escape(PRICE_NOTE)}</p>
</div></section>"""


def ages() -> str:
    data = [
        ("Anak sekolah", "Bekal nasi abon yang disukai anak, siap dalam semenit."),
        ("Pekerja & mahasiswa", "Sarapan kilat dan stok lauk anak kos atau perantau."),
        ("Orang tua & lansia", "Teman bubur dan nasi hangat yang lembut di mulut."),
        ("Ibu rumah tangga", "Isian roti, lemper, risoles, dan taburan nasi goreng."),
        ("Usaha kuliner", "Topping bubur ayam, nasi uduk, dan nasi kuning."),
        ("Hadiah & oleh-oleh", "Paket hemat yang pas untuk hampers dan buah tangan."),
    ]
    m = "".join(f'<div class="moment"><b>{escape(a)}</b><span>{escape(b)}</span></div>' for a, b in data)
    return f"""
<section class="sec" style="background:#111" aria-labelledby="ages-h"><div class="wrap ages">
  <div class="ages-img"><img src="{src('pour350.jpg')}" alt="Abon ayam Krakatau dituang ke mangkuk" loading="lazy" width="676" height="900"></div>
  <div>
    <div class="sec-head" style="margin-bottom:28px"><div class="eyebrow">Untuk semua umur</div>
      <h2 id="ages-h">Satu abon, untuk <span class="or">seisi rumah.</span></h2></div>
    <div class="moments">{m}</div>
  </div>
</div></section>"""


def about() -> str:
    return f"""
<section class="sec light" id="tentang"><div class="wrap about">
  <div>
    <div class="sec-head" style="margin-bottom:24px"><div class="eyebrow">Tentang kami</div>
      <h2>Dari dapur Serang, untuk meja makan Indonesia.</h2></div>
    <p><strong>{escape(BRAND)}</strong> adalah produsen abon ayam dari Serang, Banten, di bawah
      <strong>{escape(COMPANY)}</strong>. Kami memasak abon dari daging dada ayam fillet, kacang tolo, santan,
      gula aren, dan bumbu rempah, lalu menyangrainya perlahan dengan cara tradisional sampai kering, berserat halus,
      dan gurih merata.</p>
    <p>Toko kami sudah 10 tahun hadir di Shopee. Pembeli datang untuk satu hal sederhana: lauk praktis yang
      rasanya seperti buatan rumah, yang bisa dinikmati seisi keluarga.</p>
    <div class="vm">
      <div><h3>Visi</h3><p>Menjadi abon ayam pilihan keluarga Indonesia: lauk praktis yang lezat, jujur bahannya,
        dan cocok untuk semua umur.</p></div>
      <div><h3>Misi</h3><ul><li>Memakai daging dada ayam asli sebagai bahan utama.</li>
        <li>Menjaga resep dan proses masak tradisional.</li>
        <li>Menghadirkan kemasan praktis dengan harga ramah keluarga.</li></ul></div>
    </div>
    <div class="legal">{icon("shield", 20, "#C25E00")}P-IRT No. {PIRT}</div>
  </div>
  <div class="about-img"><img src="{src('bowl600.jpg')}" alt="Abon ayam Krakatau dalam mangkuk" loading="lazy" width="676" height="900"></div>
</div></section>"""


def faq() -> str:
    reseller = ("Bisa. Untuk reseller, hampers kantor, atau kebutuhan usaha kuliner, "
                + ("hubungi kami lewat WhatsApp untuk penawaran harga." if WHATSAPP_NUMBER
                   else "kirim pesan lewat fitur chat di toko Shopee kami untuk penawaran harga."))
    qa = [
        ("Berapa lama abon bisa disimpan?",
         "Pouch 300 g dan toples 600 g memiliki masa simpan 6 bulan. Pouch 350 g tahan 3 bulan bila disimpan di kulkas. "
         "Setelah dibuka, tutup rapat kembali dan simpan di kulkas agar tetap renyah."),
        ("Apakah cocok untuk anak-anak dan lansia?",
         "Tekstur abon kami halus dan lembut sehingga mudah dikunyah. Perhatikan bahwa abon mengandung kacang tolo; "
         "hindari bila ada alergi kacang."),
        ("Apa bedanya ketiga produk?",
         "Isinya sama, varian Original. Bedanya di ukuran dan kemasan: pouch 350 g untuk stok harian, "
         "Paket Dua Hemat 2 × 300 g paling hemat per gram dan pas untuk hadiah, toples 600 g untuk keluarga besar."),
        ("Dikirim dari mana dan bagaimana cara bayarnya?",
         "Semua pesanan dikemas dan dikirim dari Serang, Banten melalui Shopee. Pembayaran memakai metode yang tersedia di Shopee."),
        ("Bisa pesan dalam jumlah banyak?", reseller),
    ]
    items = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in qa)
    return f"""
<section class="sec" id="faq"><div class="wrap faq-wrap">
  <div>
    <div class="sec-head" style="margin-bottom:24px"><div class="eyebrow">Transparan soal bahan</div>
      <h2>Yang sering ditanyakan.</h2></div>
    <div class="compo"><h3>Komposisi</h3>
      <p>Daging dada ayam (60%), kacang tolo, santan, minyak nabati, gula aren, garam, bumbu rempah,
        penguat rasa (mononatrium glutamat).</p>
      <p><strong style="color:#fff">Info alergen:</strong> mengandung kacang tolo.</p></div>
  </div>
  <div class="faq">{items}</div>
</div></section>"""


def order() -> str:
    contacts = []
    if WHATSAPP_NUMBER:
        contacts.append(wa_btn("Chat WhatsApp", "btn-ghost"))
    if INSTAGRAM_USERNAME:
        contacts.append(f'<a class="btn btn-ghost" href="https://instagram.com/{escape(INSTAGRAM_USERNAME)}" '
                        f'target="_blank" rel="noopener">@{escape(INSTAGRAM_USERNAME)}</a>')
    steps = [
        ("1", "Buka toko kami", "Klik tombol Beli, scan kode QR, atau cari “Krakatau Abon Indonesia” di Shopee."),
        ("2", "Pilih ukuran", "350 gr, Paket Dua Hemat 2 × 300 gr, atau toples 600 gr. Masukkan ke keranjang."),
        ("3", "Checkout", "Bayar dengan metode favoritmu. Pesanan dikemas dan dikirim dari Serang, Banten."),
    ]
    s = "".join(f'<div class="step"><b>{a}</b><h3>{b}</h3><p>{c}</p></div>' for a, b, c in steps)
    return f"""
<section class="sec light" id="pesan"><div class="wrap">
  <div class="sec-head"><div class="eyebrow">Cara pesan</div><h2>Tiga langkah, abon sampai rumah.</h2></div>
  <div class="steps">{s}</div>
  <div class="order-box">
    <img src="{src('qr.png')}" alt="Kode QR menuju toko Shopee Krakatau Abon Indonesia" width="150" height="150">
    <div>
      <h3>Scan &amp; belanja di Shopee</h3>
      <p>Toko resmi: {escape(BRAND)} · {SHOPEE_URL.replace("https://", "")}</p>
      <div class="cta">{shop_btn("Buka toko Shopee")}{''.join(contacts)}</div>
    </div>
  </div>
</div></section>"""


def final_cta() -> str:
    terms = (f'<p style="font-size:13px;font-weight:600;margin:18px auto 0;max-width:640px">'
             f'*{escape(PROMO["label"])} {escape(PROMO["period"])}: {escape(PROMO["terms"])}</p>'
             if promo_active() else "")
    return f"""
<section class="final"><div class="wrap">
  <h2>Yang lain udah nyobain,<br>kamu kapan?</h2>
  <p>Mulai dari Rp69.000. Gurihnya dada ayam asli, siap menemani nasi hangatmu besok pagi.</p>
  <a class="btn btn-dark" href="{SHOPEE_URL}" target="_blank" rel="noopener">{icon("cart", 20, "#FFFFFF")}Pesan di Shopee sekarang</a>
  {terms}
</div></section>"""


def footer() -> str:
    contact = [f'<li><a href="{SHOPEE_URL}" target="_blank" rel="noopener">Shopee: {escape(BRAND)}</a></li>']
    if WHATSAPP_NUMBER:
        contact.append(f'<li><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp: +{WHATSAPP_NUMBER}</a></li>')
    if INSTAGRAM_USERNAME:
        contact.append(f'<li><a href="https://instagram.com/{escape(INSTAGRAM_USERNAME)}" target="_blank" '
                       f'rel="noopener">Instagram: @{escape(INSTAGRAM_USERNAME)}</a></li>')
    fab = (f'<a class="fab" href="{wa_link()}" target="_blank" rel="noopener" aria-label="Chat WhatsApp">'
           f'{icon("chat", 28, "#FFFFFF")}</a>' if WHATSAPP_NUMBER else "")
    return f"""
<div class="foot" role="contentinfo"><div class="wrap">
  <div><img src="{src('logo.jpg')}" alt="Logo Abon Ayam Krakatau" width="150" height="54" style="height:54px;width:auto;border-radius:6px">
    <p style="margin-top:14px">{escape(COMPANY)}<br>{escape(ADDRESS)}<br>P-IRT No. {PIRT}</p></div>
  <div><h4>Jelajahi</h4><ul><li><a href="#produk">Produk</a></li><li><a href="#keunggulan">Keunggulan</a></li>
    <li><a href="#tentang">Tentang Kami</a></li><li><a href="#faq">FAQ</a></li><li><a href="#pesan">Cara Pesan</a></li></ul></div>
  <div><h4>Belanja &amp; kontak</h4><ul>{''.join(contact)}</ul></div>
</div></div>
<div class="copy">© {date.today().year} {escape(COMPANY)}. Lezat di setiap seratnya.</div>
{fab}"""


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------
page = "".join([
    CSS,
    '<div class="kr">',
    promo_bar(), nav(), hero(), stats(), products(), features(), ages(), about(), faq(), order(),
    final_cta(), footer(),
    "</div>",
])
st.html(page)
