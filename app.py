import streamlit as st
import requests
from streamlit_lottie import st_lottie
import pydeck as pdk
import pandas as pd
import os

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Sistem Koneksi | Sleeper & Pancidior",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. CUSTOM CSS & ANIMASI VISUAL
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Background Gradient Lembut */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #31102f 100%);
        color: #f8fafc;
    }

    /* Glassmorphism Card */
    .glass-card {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease;
    }
    .glass-card:hover {
        transform: translateY(-3px);
        border: 1px solid rgba(244, 114, 182, 0.4);
    }

    /* Judul Utama dengan Animasi Shimmer */
    .hero-title {
        font-size: 2.3rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(90deg, #f472b6, #c084fc, #60a5fa, #f472b6);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientFlow 6s ease infinite;
        margin-bottom: 0.2rem;
    }

    @keyframes gradientFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .sub-hero {
        text-align: center;
        color: #cbd5e1;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    /* Badge Status */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        background: rgba(244, 114, 182, 0.2);
        color: #f9a8d4;
        border: 1px solid rgba(244, 114, 182, 0.4);
    }

    /* Styling Tab */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        justify-content: center;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 8px 16px;
        color: #e2e8f0;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ec4899 !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. FUNGSI HELPER LOTTIE
# ==========================================
@st.cache_data
def load_lottie_url(url: str):
    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None

lottie_signal = load_lottie_url("https://lottie.host/7e08f412-0c3f-448e-b37f-9b88c074a57d/R3K7n6pM2Y.json")
lottie_chill = load_lottie_url("https://lottie.host/5a2b2b1d-9093-4e92-8877-28a2b17c5199/6L0eM01Y4Q.json")

# ==========================================
# 4. HEADER & DASHBOARD STATUS KONEKSI
# ==========================================
st.markdown('<div class="hero-title">Berawal dari Kabel</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-hero">Sistem Pengajuan Proposal Kemitraan Hati: <b>Yogyakarta ↔ Bandung</b></div>', unsafe_allow_html=True)

col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.metric(label="Jarak Transmisi", value="~400 km", delta="Jogja - Bandung")
with col_m2:
    st.metric(label="Latensi Obrolan", value="0 ms", delta="Langsung Nyambung")
with col_m3:
    st.metric(label="Status Server", value="ONLINE", delta="Angkatan 2024")

st.write("")

# ==========================================
# 5. NAVIGASI TAB UTAMA
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([
    "👤 Profil Pelamar",
    "📡 Log & Peta Koneksi",
    "📋 Alasan & Benefit",
    "💌 Keputusan Akhir"
])

# ------------------------------------------
# TAB 1: PROFIL PELAMAR & VERIFIKASI PDDikti
# ------------------------------------------
with tab1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("1. Identitas & Visual Pelamar")
    
    col_foto, col_bio = st.columns([1.1, 1.9], gap="medium")
    
    with col_foto:
        # Mengecek apakah file profil.jpg atau profil.png tersedia
        if os.path.exists("profil.jpg"):
            st.image("profil.jpg", caption="nemu nya foto ini, sekarang mah udah mirip gondrong copet awokawok", use_container_width=True)
        elif os.path.exists("profil.png"):
            st.image("profil.png", caption="nemu nya foto ini, sekarang mah udah mirip gondrong copet awokawok", use_container_width=True)
        else:
            st.info("📸 Letakkan file foto bernama `profil.jpg` di folder yang sama dengan `app.py` agar fotomu muncul di sini.")

    with col_bio:
        st.markdown('<span class="badge">Kandidat Terverifikasi</span>', unsafe_allow_html=True)
        st.markdown("### Afiq Fathurrahman")
        st.markdown("""
        * **NIM:** 123240010
        * **Program Studi:** S1 Informatika
        * **Kampus:** UPN "Veteran" Yogyakarta
        * **Domisili Saat Ini:** Sleman, Yogyakarta
        * **Status Akademik:** Aktif — Angkatan 2024
        """)
    st.markdown('</div>', unsafe_allow_html=True)

    # Kejujuran Karakter & Kepribadian
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("2. Spesifikasi Karakter")
    st.write("Agar tidak salah ekspektasi sejak awal, berikut spesifikasi asli:")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        **🌿 Santai**
        Selalu bersantai apa pun yang terjadi, selalu bersyukur setiap hari karena hari esok belum tentu lebih baik. Chill tidak emosional, tidak gampang marah, dan tidak gampang baper. Cocok jadi penyeimbang kalau harimu lagi berat.
        
        
        **🛋️ Sederhana & Monoton**
        Hidup lempeng-lempeng aja, gak bisa gaya, gak tau outfit dan cukup membosankan. jadi tidak perlu khawatir soal drama aneh-aneh.


        **🔋 Malas**
        Malas melakukan sesuatu kalau tidak tertarik. Tapi meluangkan waktu untuk membuat ini adalah bukti bahwa **aku tertarik dan kamu berhasil menembus filter kemalasan ku** karena dari setiap perkataan mu, aku tahu bahwa kamu layak untuk diperjuangkan.
        """)
    with c2:    
        st.markdown("""
        **Chill Day**
        **🛵 si irit nan gesit : Supra X 125 (Vintage Edition)**
        Untuk urusan mobilitas dipercayakan sepenuhnya pada harta warisan motor bebek legendaris: Supra X 125 (biar dramatis dikit wkwk). Sehingga menjamin sirkulasi udara alami 100% dan sensasi kehujanan kalau lupa bawa jas hujan mwehehe. (malas pakai helm wkwk)
        
        **🍜 Fine Dining: menu 3T dengan cita rasanya**
        Selera kuliner sudah terkalibrasi secara otomatis dengan menu 3T dan mie, kagak suka daging huhuhuu.
        """)
    st.markdown('</div>', unsafe_allow_html=True)

# Verifikasi Silang Data PDDikti
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("3. Validasi Data Tujuan")
    st.success("✅ Data telah berhasil diverifikasi ke dalam sistem:")
    
    col_foto_dia, col_bio_dia = st.columns([1.1, 1.9], gap="medium")
    
    with col_foto_dia:
        # Mengecek apakah file profil_dia.jpg atau profil_dia.png tersedia
        if os.path.exists("pancidior.jpg"):
            st.image("pancidior.jpg", caption="udah diganti yaaa", use_container_width=True)
        elif os.path.exists("pancidior.png"):
            st.image("pancidior.png", caption="udah diganti yaaa", use_container_width=True)
        else:
            st.info("📸 Letakkan file foto bernama `profil_dia.jpg` di folder yang sama dengan `app.py` agar fotonya muncul di sini.")

    with col_bio_dia:
        st.markdown('<span class="badge">Tujuan Terverifikasi</span>', unsafe_allow_html=True)
        st.markdown("### Diajeng Tika Sekarwangi")
        st.markdown("""
        * **NIM:** 607052400014
        * **Program Studi:** D3 Teknologi Telekomunikasi
        * **Perguruan Tinggi:** Universitas Telkom (Bandung)
        * **Status Mahasiswa:** Aktif — 2026/2027 Ganjil (Masuk 15 September 2024)
        """)

    st.caption("Catatan Sistem: Sama-sama angkatan 2024, satu di bidang I N F O R M A T I K A dan satu di Teknologi Telekomunikasi. Secara arsitektur sistem, keduanya saling melengkapi. (sekali lagi, I N F O R M A T I K A )")
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------------------------------
# TAB 2: LOG PERJALANAN & PETA JOGJA-BANDUNG
# ------------------------------------------
with tab2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Riwayat Routing")
    
    st.markdown("""
    1. **Titik Awal (Algoritma Live TikTok):** Pertemuan yang sama sekali tidak disengaja di beranda *Live* TikTok yang tujuan awalnya mencari kabel hdmi untuk menghubungkan perangkat.
    2. **Migrasi Jalur (Direct Message Instagram):** Berpindah frekuensi ke Instagram, mulai mengobrol lebih jauh, dan ternyata nyaman.
    3. **Tahap Uji Kelayakan (Aplikasi Ini):** Memenuhi tantangan darimu untuk memperkenalkan diri dan mengajukan lamaran secara resmi.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Visualisasi Jalur Transmisi: UPNVYK ↔ Telkom University")
    st.write("Jarak fisik boleh memisahkan Sleman dan Bandung, tapi jalur komunikasi tetap terhubung langsung:")

    # Koordinat UPNVYK (-7.7621, 110.4093) ke Telkom University (-6.9730, 110.4093 -> koreksi 107.6303)
    arc_data = pd.DataFrame([{
        "from_name": "UPNVYK (Afiq)",
        "to_name": "Telkom Univ (Diajeng)",
        "from_lon": 110.4093,
        "from_lat": -7.7621,
        "to_lon": 107.6303,
        "to_lat": -6.9730
    }])

    points_data = pd.DataFrame([
        {"name": "UPN 'Veteran' Yogyakarta", "lon": 110.4093, "lat": -7.7621, "color": [96, 165, 250]},
        {"name": "Universitas Telkom Bandung", "lon": 107.6303, "lat": -6.9730, "color": [244, 114, 182]}
    ])

    view_state = pdk.ViewState(
        latitude=-7.35,
        longitude=109.02,
        zoom=6.2,
        pitch=40,
    )

    arc_layer = pdk.Layer(
        "ArcLayer",
        data=arc_data,
        get_source_position=["from_lon", "from_lat"],
        get_target_position=["to_lon", "to_lat"],
        get_source_color=[96, 165, 250, 220],
        get_target_color=[244, 114, 182, 220],
        get_width=4,
        pickable=True,
    )

    scatter_layer = pdk.Layer(
        "ScatterplotLayer",
        data=points_data,
        get_position=["lon", "lat"],
        get_fill_color="color",
        get_radius=12000,
        pickable=True,
    )

    st.pydeck_chart(pdk.Deck(
        layers=[arc_layer, scatter_layer],
        initial_view_state=view_state,
        tooltip={"text": "{name}"}
    ))
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------------------------------
# TAB 3: ALASAN & BENEFIT KEMITRAAN
# ------------------------------------------
with tab3:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Kenapa Mengajukan Proposal Ini?")
    st.write("""
    Sebagai orang yang cenderung malas melakukan sesuatu kalau tidak benar-benar tertarik, 
    keputusan untuk mengenalmu lebih jauh adalah pengecualian yang diambil secara sadar. 
    Obrolan kita mengalir begitu saja tanpa perlu dibuat-buat, dan ingin melangkah lebih serius dari sekadar teman *chat* di Instagram menjadi teman hidup.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Benefit yang Kamu Dapatkan")
    
    with st.expander("1. Support System yang Tenang & Anti-Drama", expanded=True):
        st.write("Kapan pun tugas kuliah Teknologi Telekomunikasi lagi menumpuk atau harimu lagi melelahkan, kamu punya tempat cerita yang santai dan tidak menghakimi. kalau soal bantuin tugas, bantu doa saja hehe")
    
    with st.expander("2. Koneksi Komunikasi Tanpa Batas Bandwidth"):
        st.write("Siap menemani ngobrol, bertukar kabar, atau sekadar menemani lewat panggilan suara sambil sama-sama santai di kos. (menerima request penggunaan aplikasi findmyphone, discord, whatsapp dan lain-lain)")
        
    with st.expander("3. Partner Jajan & Jalan Santai (Kalau lagi di Jogja atau Bandung)"):
        st.write("Begitu ada waktu libur untuk main ke Bandung atau kamu main ke Jogja, sudah ready menemani jalan jalan malam, soalnya kalau siang panas wkwk")
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------------------------------
# TAB 4: HALAMAN KEPUTUSAN RESMI
# ------------------------------------------
with tab4:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Lembar Persetujuan Proposal")
    st.write("""
    Dengan mempertimbangkan data, spesifikasi karakter pelamar, serta keselarasan frekuensi antara Jogja dan Bandung, 
    apakah **Diajeng Tika Sekarwangi** bersedia menerima lamaran ini untuk menjadi pacar **Afiq Fathurrahman**? (malas revisian, jadi langsung klik tombol di bawah aja wkwk)
    """)

    if "keputusan" not in st.session_state:
        st.session_state.keputusan = None
    if "tolak_count" not in st.session_state:
        st.session_state.tolak_count = 0

    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        if st.button("💖 Terima Proposal", use_container_width=True, type="primary"):
            st.session_state.keputusan = "terima"
            
    with col_btn2:
        if st.button("🤔 Pertimbangkan / Tolak", use_container_width=True):
            st.session_state.tolak_count += 1
            st.session_state.keputusan = "tolak"

    st.write("")

    if st.session_state.keputusan == "terima":
        st.balloons()
        st.success("🎉 KONEKSI BERHASIL TERHUBUNG! STATUS: RESMI PACARAN")
        st.markdown("""
        ### Sertifikat Kemitraan Hati
        * **Pihak Pertama:** Afiq Fathurrahman (UPNVYK)
        * **Pihak Kedua:** Diajeng Tika Sekarwangi (Universitas Telkom)
        * **Status:** Resmi Terhubung *(Jogja ↔ Bandung)*
        
        *Silakan tangkap layar (screenshot) halaman ini dan kirimkan ke DM Instagram sebagai bukti pengesahan!*
        """)
        
    elif st.session_state.keputusan == "tolak":
        pesan_tolak = [
            "⚠️ Error 404: Opsi penolakan tidak ditemukan di server UPNVYK. Silakan klik tombol sebelah kiri. mwehehe",
            "📡 Sinyal ke Bandung mengalami interferensi saat menekan tombol ini. Coba tekan tombol 'Terima Proposal'.",
            "🛋️ Sistem mendeteksi pelamar terlalu santai untuk menerima penolakan. Silakan coba tombol satunya lagi!"
        ]
        idx = (st.session_state.tolak_count - 1) % len(pesan_tolak)
        st.warning(pesan_tolak[idx])

    st.markdown('</div>', unsafe_allow_html=True)