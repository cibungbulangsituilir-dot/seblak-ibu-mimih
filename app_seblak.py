import streamlit as st
import urllib.parse

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Warung Seblak Ibu Mimih - Order Online",
    page_icon="🍜",
    layout="wide"
)

# 2. Custom CSS untuk mempercantik kartu menu, banner, dan tombol
st.markdown("""
<style>
    /* Banner Header */
    .hero-banner {
        background: linear-gradient(135deg, #D62828 0%, #F77F00 100%);
        padding: 28px 32px;
        border-radius: 16px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 8px 20px rgba(214, 40, 40, 0.25);
    }
    .hero-banner h1 {
        color: white !important;
        margin: 0;
        font-size: 2.2rem;
        font-weight: 800;
    }
    .hero-banner p {
        margin: 8px 0 0 0;
        font-size: 1.05rem;
        opacity: 0.95;
    }
    /* Kartu Menu */
    .menu-card {
        background-color: #FFFFFF;
        border: 1px solid #F1D4D4;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04);
    }
    .menu-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #1D1D1F;
        margin-bottom: 4px;
    }
    .menu-desc {
        font-size: 0.88rem;
        color: #666666;
        margin-bottom: 10px;
        min-height: 38px;
    }
    .menu-price {
        font-size: 1.05rem;
        font-weight: 800;
        color: #D62828;
    }
    .badge-best {
        background-color: #FFD166;
        color: #5C3A00;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-left: 6px;
    }
</style>
""", unsafe_allow_html=True)

# 3. Data Menu Lengkap dengan Deskripsi & Gambar Unsplash
daftar_menu = [
    {
        "kode": "1",
        "nama": "Seblak Original",
        "deskripsi": "Kerupuk aci kenyal, makaroni, telur orak-arik, dan kuah kencur autentik.",
        "harga": 12000,
        "pedas": True,
        "badge": "",
        "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600&q=80"
    },
    {
        "kode": "2",
        "nama": "Seblak Ceker Mercon",
        "deskripsi": "Seblak gurih pedas dengan ceker ayam empuk bumbu mercon melimpah.",
        "harga": 15000,
        "pedas": True,
        "badge": "Favorit",
        "gambar": "https://images.unsplash.com/photo-1555126634-323283e090fa?w=600&q=80"
    },
    {
        "kode": "3",
        "nama": "Seblak Tulang Rangu",
        "deskripsi": "Perpaduan kuah seblak hangat dengan potongan tulang rangu sapi renyah.",
        "harga": 17000,
        "pedas": True,
        "badge": "",
        "gambar": "https://images.unsplash.com/photo-1617093727343-374698b1b08d?w=600&q=80"
    },
    {
        "kode": "4",
        "nama": "Seblak Seafood",
        "deskripsi": "Isian udang segar, cumi, dumpling keju, chikuwa, dan sosis bakar.",
        "harga": 20000,
        "pedas": True,
        "badge": "",
        "gambar": "https://images.unsplash.com/photo-1548943487-a2e4e43b4853?w=600&q=80"
    },
    {
        "kode": "5",
        "nama": "Seblak Komplit Spesial Ibu Mimih",
        "deskripsi": "Porsi jumbo isi lengkap: ceker, tulang rangu, seafood, telur, & sayuran.",
        "harga": 23000,
        "pedas": True,
        "badge": "Best Seller",
        "gambar": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600&q=80"
    },
    {
        "kode": "6",
        "nama": "Es Teh Manis Jumbo",
        "deskripsi": "Teh melati wangi dingin ukuran jumbo, pas untuk meredakan pedas.",
        "harga": 5000,
        "pedas": False,
        "badge": "Segar",
        "gambar": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600&q=80"
    },
]

# Inisialisasi Keranjang
if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

# 4. Banner Header
st.markdown("""
<div class="hero-banner">
    <h1>🍜 Warung Seblak Ibu Mimih</h1>
    <p>Pedasnya Nampol, Kuah Kencurnya Bikin Nagih! Pesan langsung dari HP, siap antar hangat.</p>
</div>
""", unsafe_allow_html=True)

# 5. Layout Utama: Kolom Kiri (Katalog Menu) & Kolom Kanan (Keranjang & Checkout)
col_katalog, col_keranjang = st.columns([2.2, 1.3], gap="large")

with col_katalog:
    st.subheader("🔥 Daftar Menu Pilihan")
    
    # Tampilkan menu dalam grid 2 kolom
    cols = st.columns(2)
    for idx, item in enumerate(daftar_menu):
        with cols[idx % 2]:
            with st.container(border=True):
                st.image(item["gambar"], use_container_width=True)
                
                badge_html = f'<span class="badge-best">{item["badge"]}</span>' if item["badge"] else ""
                st.markdown(f'<div class="menu-title">{item["nama"]}{badge_html}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="menu-desc">{item["deskripsi"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="menu-price">Rp {item["harga"]:,}</div>', unsafe_allow_html=True)
                
                c_qty, c_lvl = st.columns(2)
                with c_qty:
                    qty = st.number_input("Porsi", min_value=1, max_value=20, value=1, key=f"qty_{item['kode']}")
                with c_lvl:
                    if item["pedas"]:
                        lvl = st.selectbox("Level Pedas", [0, 1, 2, 3, 4, 5], index=2, key=f"lvl_{item['kode']}")
                        ket_lvl = f"Level {lvl}"
                    else:
                        st.text_input("Level", value="-", disabled=True, key=f"lvl_{item['kode']}")
                        ket_lvl = "-"
                
                if st.button("🛒 Tambah Pesanan", key=f"btn_{item['kode']}", use_container_width=True):
                    st.session_state.keranjang.append({
                        "nama": item["nama"],
                        "harga": item["harga"],
                        "jumlah": qty,
                        "level": ket_lvl,
                        "subtotal": item["harga"] * qty
                    })
                    st.toast(f"✅ {qty}x {item['nama']} masuk keranjang!", icon="🍜")

with col_keranjang:
    with st.container(border=True):
        st.subheader("🛍️ Keranjang Anda")
        
        if len(st.session_state.keranjang) == 0:
            st.info("Keranjang masih kosong. Yuk pilih menu seblak di sebelah kiri!")
        else:
            total_belanja = 0
            for i, item in enumerate(st.session_state.keranjang):
                c1, c2 = st.columns([4, 1])
                with c1:
                    st.write(f"**{item['nama']}** ({item['level']})")
                    st.caption(f"{item['jumlah']} x Rp {item['harga']:,} = **Rp {item['subtotal']:,}**")
                with c2:
                    if st.button("❌", key=f"del_{i}", help="Hapus"):
                        st.session_state.keranjang.pop(i)
                        st.rerun()
                total_belanja += item["subtotal"]

            st.divider()

            # Indikator Progress Promo Interaktif
            if total_belanja < 30000:
                kurang_ongkir = 30000 - total_belanja
                st.warning(f"🚚 Tambah **Rp {kurang_ongkir:,}** lagi untuk **GRATIS ONGKIR**!")
            elif total_belanja < 50000:
                kurang_diskon = 50000 - total_belanja
                st.success(f"🎉 Selamat! Anda dapat **GRATIS ONGKIR**. Tambah **Rp {kurang_diskon:,}** lagi untuk **DISKON 10%**!")
            else:
                st.success("🎉 Mantap! Anda mendapat **GRATIS ONGKIR + DISKON 10%**!")

            # Perhitungan Akhir
            diskon = int(total_belanja * 0.10) if total_belanja >= 50000 else 0
            ongkir = 0 if total_belanja >= 30000 else 5000
            total_akhir = total_belanja - diskon + ongkir

            st.write(f"Subtotal Menu : **Rp {total_belanja:,}**")
            st.write(f"Diskon Promo  : **-Rp {diskon:,}**")
            st.write(f"Ongkos Kirim  : **Rp {ongkir:,}**")
            st.markdown(f"### Total Bayar: Rp {total_akhir:,}")

            st.divider()
            st.write("**Data Pengiriman**")
            nama_pemesan = st.text_input("Nama Pemesan *", placeholder="Masukkan nama Anda")
            alamat_kirim = st.text_area("Alamat Lengkap *", placeholder="Jalan, RT/RW, Patokan rumah", height=80)
            metode_bayar = st.selectbox("Metode Pembayaran", ["COD (Bayar di Tempat)", "Transfer / QRIS"])
            catatan = st.text_input("Catatan (Opsional)", placeholder="Misal: Kuah dipisah")

            if st.button("✅ Pesan Sekarang via WhatsApp", type="primary", use_container_width=True):
                if not nama_pemesan.strip() or not alamat_kirim.strip():
                    st.error("Nama dan Alamat pengiriman wajib diisi!")
                else:
                    rincian = ""
                    for item in st.session_state.keranjang:
                        rincian += f"- {item['nama']} ({item['level']}) x{item['jumlah']} = Rp {item['subtotal']:,}\n"

                    pesan_wa = (
                        f"*PESANAN ONLINE - WARUNG SEBLAK IBU MIMIH*\n"
                        f"----------------------------------------\n"
                        f"*Nama:* {nama_pemesan}\n"
                        f"*Alamat:* {alamat_kirim}\n"
                        f"*Catatan:* {catatan if catatan else '-'}\n"
                        f"*Pembayaran:* {metode_bayar}\n"
                        f"----------------------------------------\n"
                        f"*Pesanan:*\n{rincian}"
                        f"----------------------------------------\n"
                        f"Subtotal: Rp {total_belanja:,}\n"
                        f"Diskon: -Rp {diskon:,}\n"
                        f"Ongkir: Rp {ongkir:,}\n"
                        f"*TOTAL TAGIHAN: Rp {total_akhir:,}*"
                    )
                    # Ganti dengan nomor WhatsApp Warung Seblak Ibu Mimih (format 628...)
                    nomor_wa = "6285817760307"
                    url_wa = f"https://wa.me/{nomor_wa}?text={urllib.parse.quote(pesan_wa)}"

                    st.success("Pesanan siap dikirim!")
                    st.link_button("📲 Buka WhatsApp & Kirim Pesanan", url_wa, use_container_width=True)
