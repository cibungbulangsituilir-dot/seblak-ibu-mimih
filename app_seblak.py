import streamlit as st
import urllib.parse
import json
import os
import base64

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Warung Seblak Ibu Mimih - Order Online",
    page_icon="🍜",
    layout="wide"
)

# File penyimpanan data menu
DATA_FILE = "data_menu.json"
FOLDER_GAMBAR = "gambar_menu"
os.makedirs(FOLDER_GAMBAR, exist_ok=True)

# Password Admin (Silakan ubah sesuai keinginan Anda)
ADMIN_PASSWORD = "mimih123"

# Data Menu Default (Jika file JSON belum ada)
MENU_DEFAULT = [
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

# Fungsi Load & Save Data Menu
def load_menu():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return MENU_DEFAULT

def save_menu(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# Inisialisasi Session State
if "daftar_menu" not in st.session_state:
    st.session_state.daftar_menu = load_menu()

if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

# 2. Custom CSS
st.markdown("""
<style>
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

# 3. Sidebar Login Admin
with st.sidebar:
    st.header("🔐 Pengaturan Warung")
    if not st.session_state.is_admin:
        with st.expander("Login Admin (Ubah Foto & Menu)"):
            pwd = st.text_input("Masukkan Password Admin:", type="password")
            if st.button("Masuk sebagai Admin", use_container_width=True):
                if pwd == ADMIN_PASSWORD:
                    st.session_state.is_admin = True
                    st.rerun()
                else:
                    st.error("Password salah!")
    else:
        st.success("✅ Anda masuk sebagai **Admin**")
        if st.button("🚪 Keluar Mode Admin", use_container_width=True):
            st.session_state.is_admin = False
            st.rerun()

# 4. Banner Header
st.markdown("""
<div class="hero-banner">
    <h1>🍜 Warung Seblak Ibu Mimih</h1>
    <p>Pedasnya Nampol, Kuah Kencurnya Bikin Nagih! Pesan langsung dari HP, siap antar hangat.</p>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# HALAMAN KHUSUS ADMIN (JIKA SUDAH LOGIN)
# ==============================================================================
if st.session_state.is_admin:
    st.subheader("🛠️ Panel Admin: Kelola Foto & Daftar Menu")
    st.info("Ubah foto menu dengan mengunggah file gambar dari HP/Laptop atau menempelkan link URL gambar baru.")

    for idx, item in enumerate(st.session_state.daftar_menu):
        with st.expander(f"Edit Menu #{idx+1}: {item['nama']} (Rp {item['harga']:,})", expanded=False):
            col_img, col_form = st.columns([1, 2])
            
            with col_img:
                st.write("**Foto Saat Ini:**")
                st.image(item["gambar"], use_container_width=True)
            
            with col_form:
                nama_baru = st.text_input("Nama Menu", value=item["nama"], key=f"edit_nama_{idx}")
                harga_baru = st.number_input("Harga (Rp)", value=int(item["harga"]), step=1000, key=f"edit_harga_{idx}")
                desc_baru = st.text_area("Deskripsi Menu", value=item["deskripsi"], height=70, key=f"edit_desc_{idx}")
                badge_baru = st.text_input("Label Badge (Opsional: Favorit / Best Seller)", value=item["badge"], key=f"edit_badge_{idx}")
                
                st.markdown("**Ganti Foto Menu (Pilih salah satu cara):**")
                uploaded_file = st.file_uploader(
                    "1. Upload Foto dari Galeri HP / Laptop (JPG/PNG)",
                    type=["jpg", "jpeg", "png", "webp"],
                    key=f"upload_{idx}"
                )
                url_baru = st.text_input(
                    "2. Atau Tempel Link URL Foto Baru",
                    value=item["gambar"] if item["gambar"].startswith("http") else "",
                    key=f"edit_url_{idx}"
                )

                c_save, c_del = st.columns([3, 1])
                with c_save:
                    if st.button("💾 Simpan Perubahan", key=f"save_{idx}", type="primary", use_container_width=True):
                        gambar_final = item["gambar"]
                        
                        # Jika admin mengunggah file foto baru, konversi ke Base64 Data URI agar langsung tersimpan di JSON
                        if uploaded_file is not None:
                            bytes_data = uploaded_file.getvalue()
                            b64_str = base64.b64encode(bytes_data).decode()
                            mime_type = uploaded_file.type
                            gambar_final = f"data:{mime_type};base64,{b64_str}"
                        elif url_baru.strip() != "":
                            gambar_final = url_baru.strip()

                        st.session_state.daftar_menu[idx].update({
                            "nama": nama_baru,
                            "harga": harga_baru,
                            "deskripsi": desc_baru,
                            "badge": badge_baru,
                            "gambar": gambar_final
                        })
                        save_menu(st.session_state.daftar_menu)
                        st.success(f"Menu '{nama_baru}' berhasil diperbarui!")
                        st.rerun()

                with c_del:
                    if st.button("🗑️ Hapus Menu", key=f"hapus_menu_{idx}", use_container_width=True):
                        st.session_state.daftar_menu.pop(idx)
                        save_menu(st.session_state.daftar_menu)
                        st.warning("Menu dihapus!")
                        st.rerun()

    st.divider()
    
    # Tambah Menu Baru
    with st.expander("➕ Tambah Menu Baru"):
        new_nama = st.text_input("Nama Menu Baru")
        new_harga = st.number_input("Harga Menu Baru (Rp)", min_value=1000, value=15000, step=1000)
        new_desc = st.text_area("Deskripsi Menu Baru", height=70)
        new_pedas = st.checkbox("Menu ini memiliki pilihan Level Pedas?", value=True)
        new_badge = st.text_input("Label Badge (Opsional)", placeholder="Contoh: Menu Baru")
        new_upload = st.file_uploader("Upload Foto Menu Baru", type=["jpg", "jpeg", "png", "webp"], key="new_upload")
        new_url = st.text_input("Atau Link URL Foto Menu Baru", value="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600&q=80")

        if st.button("✅ Tambahkan ke Daftar Menu", type="primary"):
            if new_nama.strip():
                gambar_baru = new_url.strip()
                if new_upload is not None:
                    b64_str = base64.b64encode(new_upload.getvalue()).decode()
                    gambar_baru = f"data:{new_upload.type};base64,{b64_str}"

                kode_baru = str(len(st.session_state.daftar_menu) + 1)
                st.session_state.daftar_menu.append({
                    "kode": kode_baru,
                    "nama": new_nama.strip(),
                    "deskripsi": new_desc.strip(),
                    "harga": int(new_harga),
                    "pedas": new_pedas,
                    "badge": new_badge.strip(),
                    "gambar": gambar_baru
                })
                save_menu(st.session_state.daftar_menu)
                st.success(f"Menu '{new_nama}' berhasil ditambahkan!")
                st.rerun()
            else:
                st.error("Nama menu wajib diisi!")

    # Tombol Backup File JSON agar bisa disimpan permanen ke GitHub
    st.divider()
    st.caption("💡 **Tips Permanen:** Jika Anda meng-hosting di Streamlit Cloud, unduh file backup `data_menu.json` di bawah ini setelah mengubah foto lalu upload ke GitHub agar foto tidak ter-reset saat server tidur.")
    json_str = json.dumps(st.session_state.daftar_menu, indent=4, ensure_ascii=False)
    st.download_button(
        label="📥 Download File Backup (data_menu.json)",
        data=json_str,
        file_name="data_menu.json",
        mime="application/json"
    )
    st.divider()

# ==============================================================================
# TAMPILAN PELANGGAN (KATALOG & KERANJANG)
# ==============================================================================
col_katalog, col_keranjang = st.columns([2.2, 1.3], gap="large")

with col_katalog:
    st.subheader("🔥 Daftar Menu Pilihan")
    
    cols = st.columns(2)
    for idx, item in enumerate(st.session_state.daftar_menu):
        with cols[idx % 2]:
            with st.container(border=True):
                st.image(item["gambar"], use_container_width=True)
                
                badge_html = f'<span class="badge-best">{item["badge"]}</span>' if item["badge"] else ""
                st.markdown(f'<div class="menu-title">{item["nama"]}{badge_html}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="menu-desc">{item["deskripsi"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="menu-price">Rp {item["harga"]:,}</div>', unsafe_allow_html=True)
                
                c_qty, c_lvl = st.columns(2)
                with c_qty:
                    qty = st.number_input("Porsi", min_value=1, max_value=20, value=1, key=f"qty_{idx}")
                with c_lvl:
                    if item["pedas"]:
                        lvl = st.selectbox("Level Pedas", [0, 1, 2, 3, 4, 5], index=2, key=f"lvl_{idx}")
                        ket_lvl = f"Level {lvl}"
                    else:
                        st.text_input("Level", value="-", disabled=True, key=f"lvl_{idx}")
                        ket_lvl = "-"
                
                if st.button("🛒 Tambah Pesanan", key=f"btn_{idx}", use_container_width=True):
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

            if total_belanja < 30000:
                kurang_ongkir = 30000 - total_belanja
                st.warning(f"🚚 Tambah **Rp {kurang_ongkir:,}** lagi untuk **GRATIS ONGKIR**!")
            elif total_belanja < 50000:
                kurang_diskon = 50000 - total_belanja
                st.success(f"🎉 Selamat! Anda dapat **GRATIS ONGKIR**. Tambah **Rp {kurang_diskon:,}** lagi untuk **DISKON 10%**!")
            else:
                st.success("🎉 Mantap! Anda mendapat **GRATIS ONGKIR + DISKON 10%**!")

            diskon = int(total_belanja * 0.10) if total_belanja >= 50000 else 0
            ongkir = 0 if total_belanja >= 30000 else 8000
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
                    # Ganti nomor WhatsApp di bawah ini (format 628...)
                    nomor_wa = "6285817760307"
                    url_wa = f"https://wa.me/{nomor_wa}?text={urllib.parse.quote(pesan_wa)}"

                    st.success("Pesanan siap dikirim!")
                    st.link_button("📲 Buka WhatsApp & Kirim Pesanan", url_wa, use_container_width=True)
