import streamlit as st
import pandas as pd

# ======================================
# CONFIG
# ======================================

st.set_page_config(
    page_title="AI Poverty Assistant",
    page_icon="📊",
    layout="wide"
)

# ======================================
# LOAD DATASET
# ======================================

@st.cache_data
def load_data():

    try:
        df = pd.read_csv(
            "Klasifikasi Tingkat Kemiskinan di Indonesia.csv",
            sep=";")
        
        # Hapus baris kosong
        df = df.dropna(how='all', subset=df.columns[1:]).copy()
        
        # Konversi kolom numerik dengan desimal koma
        for col in df.columns:
            if col not in ["Provinsi", "Kab/Kota"]:
                df[col] = pd.to_numeric(
                    df[col].astype(str).str.strip().str.replace(',', '.'),
                    errors='coerce'
                )
        
        return df

    except Exception as e:

        st.error(f"Dataset gagal dibaca: {e}")
        return pd.DataFrame()

df = load_data()

# ======================================
# CSS
# ======================================

st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e293b,
        #334155
    );
}

.main-title{
    text-align:center;
    color:white;
    font-size:52px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    margin-bottom:20px;
}

.chat-card{
    background:rgba(255,255,255,0.08);
    padding:20px;
    border-radius:20px;
    margin-bottom:20px;
}

[data-testid="stSidebar"]{
    background:#111827;
}

</style>
""", unsafe_allow_html=True)

# ======================================
# HEADER
# ======================================

st.markdown("""
<div class="main-title">
📊 AI Poverty Assistant
</div>

<div class="subtitle">
Analisis dan Prediksi Tingkat Kemiskinan Kabupaten/Kota di Indonesia
<br>
<small>Dibuat oleh: Junia Sahfitri</small>
</div>
""", unsafe_allow_html=True)

# ======================================
# SIDEBAR
# ======================================

with st.sidebar:

    st.title("📌 Menu")

    menu = st.radio(
        "Pilih Halaman",
        [
            "💬 Chatbot AI",
            "📈 Statistik Dataset",
            "📋 Data Kemiskinan"
        ]
    )

    st.markdown("---")

    if not df.empty:

        st.success(f"Jumlah Data : {len(df)}")

        if "Provinsi" in df.columns:
            st.info(
                f"Jumlah Provinsi : {df['Provinsi'].nunique()}"
            )

    if st.button("🗑 Reset Percakapan"):

        st.session_state.messages = []

        st.rerun()
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; font-size: 12px; color: #94a3b8;'>
        <p><b>Developer:</b></p>
        <p>Junia Sahfitri</p>
    </div>
    """, unsafe_allow_html=True)

# ======================================
# CHATBOT FUNCTION
# ======================================

def cari_daerah(pertanyaan):

    if df.empty:
        return None

    pertanyaan = pertanyaan.lower()

    if "Kab/Kota" not in df.columns:
        return "Kolom Kab/Kota tidak ditemukan."

    for _, row in df.iterrows():

        daerah = str(row["Kab/Kota"]).lower()

        if daerah in pertanyaan:

            hasil = "**📍 " + row['Kab/Kota'] + "**\n\n"
            hasil += "🏛 **Provinsi:** " + str(row['Provinsi']) + "\n\n"
            hasil += "📊 **Persentase Kemiskinan:** " + str(row['Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota (Persen)']) + " %\n\n"
            hasil += "📚 **IPM:** " + str(row['Indeks Pembangunan Manusia']) + "\n\n"
            hasil += "👨‍💼 **Pengangguran:** " + str(row['Tingkat Pengangguran Terbuka']) + " %\n\n"
            hasil += "💰 **Pengeluaran Per Kapita:** Rp " + str(row['Pengeluaran per Kapita Disesuaikan (Ribu Rupiah/Orang/Tahun)']) + "\n\n"
            hasil += "🩺 **Umur Harapan Hidup:** " + str(row['Umur Harapan Hidup (Tahun)']) + " Tahun\n\n"
            hasil += "📈 **Kategori Kemiskinan:** " + str(row['Klasifikasi Kemiskinan'])
            return hasil

    return None

# ======================================
# CHATBOT PAGE
# ======================================

if menu == "💬 Chatbot AI":

    st.markdown(
        """
        <div class='chat-card'>
        <h3>🤖 AI Poverty Assistant</h3>

        Contoh pertanyaan:

        • Berapa kemiskinan di Aceh Barat?<br>
        • Data Pasaman Barat<br>
        • Data Kota Padang<br>
        • Apa itu IPM?<br>
        • Apa penyebab kemiskinan?
        </div>
        """,
        unsafe_allow_html=True
    )

    if "messages" not in st.session_state:

        st.session_state.messages = [
            {
                "role":"assistant",
                "content":"Halo 👋 Saya siap membantu analisis data kemiskinan Indonesia."
            }
        ]

    # Display messages container
    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
    
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            # User message di kanan
            col1, col2 = st.columns([0.8, 2.2])
            with col2:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, #3b82f6, #2563eb); padding: 14px 18px; border-radius: 16px; color: white; margin-bottom: 12px; word-wrap: break-word;'>
                {msg["content"]}
                </div>
                """, unsafe_allow_html=True)
        else:
            # Assistant message di kiri
            col1, col2 = st.columns([2.2, 0.8])
            with col1:
                st.markdown(f"""
                <div style='background: rgba(255, 255, 255, 0.08); padding: 14px 18px; border-radius: 16px; color: #e2e8f0; border: 1px solid rgba(255, 255, 255, 0.15); margin-bottom: 12px; word-wrap: break-word;'>
                {msg["content"]}
                </div>
                """, unsafe_allow_html=True)

    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

    # QUICK BUTTONS
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Aceh Barat"):
            st.session_state["quick"] = "Berapa kemiskinan di Aceh Barat?"

    with col2:
        if st.button("Pasaman Barat"):
            st.session_state["quick"] = "Data Pasaman Barat"

    with col3:
        if st.button("Kemiskinan Tertinggi"):
            st.session_state["quick"] = "Daerah dengan kemiskinan tertinggi"

    prompt = st.chat_input(
        "💬 Ketik pertanyaan..."
    )

    if "quick" in st.session_state:
        prompt = st.session_state.pop("quick")

    if prompt:

        st.session_state.messages.append(
            {
                "role":"user",
                "content":prompt
            }
        )

        jawab = cari_daerah(prompt)

        p = prompt.lower()

        if jawab is None:

            if "apa itu kemiskinan" in p:

                jawab = "Kemiskinan adalah kondisi ketika masyarakat tidak mampu memenuhi kebutuhan dasar seperti makanan, pendidikan, kesehatan, dan tempat tinggal yang layak."

            elif "ipm" in p:

                jawab = "IPM (Indeks Pembangunan Manusia) adalah indikator yang mengukur kualitas hidup masyarakat berdasarkan pendidikan, kesehatan, dan ekonomi."

            elif "penyebab kemiskinan" in p:

                jawab = "Penyebab kemiskinan antara lain:\n"
                jawab += "• Pengangguran\n"
                jawab += "• Pendidikan rendah\n"
                jawab += "• Infrastruktur kurang memadai\n"
                jawab += "• Akses kesehatan terbatas\n"
                jawab += "• Ketimpangan ekonomi"

            elif "tertinggi" in p and "kemiskinan" in p:

                kolom = "Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota (Persen)"

                max_row = df.loc[
                    df[kolom].idxmax()
                ]

                jawab = "**📍 Daerah dengan Kemiskinan Tertinggi**\n\n"
                jawab += f"**{max_row['Kab/Kota']}**\n\n"
                jawab += f"🏛 **Provinsi:** {max_row['Provinsi']}\n\n"
                jawab += f"📊 **Kemiskinan:** {max_row[kolom]} %"

            else:

                jawab = "Maaf, saya belum memahami pertanyaan tersebut.\n\n"
                jawab += "Coba:\n"
                jawab += "• Berapa kemiskinan di Aceh Barat?\n"
                jawab += "• Data Pasaman Barat\n"
                jawab += "• Data Kota Padang\n"
                jawab += "• Apa itu IPM?\n"
                jawab += "• Apa penyebab kemiskinan?"

        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":jawab
            }
        )

        st.rerun()

# ======================================
# STATISTIK
# ======================================

elif menu == "📈 Statistik Dataset":

    st.subheader("📈 Statistik Dataset")

    col1,col2,col3 = st.columns(3)

    col1.metric(
        "Jumlah Data",
        len(df)
    )

    col2.metric(
        "Jumlah Kolom",
        len(df.columns)
    )

    if "Provinsi" in df.columns:

        col3.metric(
            "Jumlah Provinsi",
            df["Provinsi"].nunique()
        )

    st.dataframe(df.head())

# ======================================
# DATASET
# ======================================

elif menu == "📋 Data Kemiskinan":

    st.subheader("📋 Dataset Kemiskinan")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.write("Kolom Dataset:")
    st.write(df.columns.tolist())
