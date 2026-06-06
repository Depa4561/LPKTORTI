import streamlit as st

# ==========================================
# 1. CONFIGURATION & PAGE LAYOUT
# ==========================================
st.set_page_config(
    page_title="Kalkulator Titrasi - Poltek AKA Bogor",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a Professional Header
st.markdown("""
    <style>
    .main-header {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
    }
    .sub-header {
        font-size: 14px;
        color: #555555;
    }
    .stButton>button {
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. HEADER & SIDEBAR LOGIC
# ==========================================
# Sidebar Navigation
st.sidebar.title("📂 Navigasi Modul")
branch_option = st.sidebar.selectbox(
    "Pilih Metode Titrasi:",
    [
        "Argentometri (Kadar Klor)",
        "Kompleksometri (Kesadahan & Standarisasi)",
        "Redoks (Permanganometri & Iodometri)",
        "Alkalimetri (Standarisasi NaOH)",
        "Asidimetri (Standarisasi HCl & Warder)"
    ]
)

# Main Title Banner
st.markdown(f"""
    <div class="main-header">
        <h1 style="margin:0; color: #333;">⚗️ Aplikasi Kalkulator Titrasi</h1>
        <p class="sub-header">Praktikum Kimia Analitik Prodi PLI F11<br>Poltek AKA Bogor</p>
    </div>
    <br>
""", unsafe_allow_html=True)

# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================
def show_formula_latex(formula_text):
    """Displays a formatted explanation of the formula used."""
    st.markdown(f"**📝 Rumus yang digunakan:** {formula_text}")

def validate_input(value, name="Nilai"):
    """Error prevention for zero division or invalid inputs."""
    if value is None or value == 0:
        st.error(f"⚠️ Kesalahan: {name} tidak boleh nol. Harap isi nilai yang valid.")
        return False
    return True

# ==========================================
# 4. MAIN APPLICATION LOGIC
# ==========================================

# --- BRANCH 1: ARGENTOMETRI ---
if branch_option == "Argentometri (Kadar Klor)":
    st.header("1️⃣ Argentometri: Penetapan Kadar Klor")
    st.markdown("Metode titrasi pengendapan untuk menentukan kadar ion klorida dalam sampel.")

    with st.form("form_argentometri"):
        col1, col2 = st.columns(2)
        with col1:
            method = st.selectbox("Metode Pilihan", ["Cara Fayan's", "Cara Mohr"])
            vol_ta = st.number_input("Volume Titik Akhir / TA (mL)", min_value=0.0, value=10.0, step=0.1, help="Volume AgNO3 yang digunakan saat titrasi selesai (Titik Akhir).")
            n_agno3 = st.number_input("Konsentrasi AgNO3 (N)", min_value=0.0, value=0.1, step=0.001, format="%.4f")
        with col2:
            berat_sampel = st.number_input("Berat Sampel Klorida (mg)", min_value=0.1, value=100.0, step=1.0)

        submit = st.form_submit_button("Hitung Kadar Klor")

    if submit:
        if validate_input(vol_ta) and validate_input(n_agno3) and validate_input(berat_sampel):
            # Formula: (TA * N * 35.45 / Berat) * 100
            # Berat dalam mg, karena konstanta 35.45 (BE Cl)
            kadar_klor = (vol_ta * n_agno3 * 35.45 / berat_sampel) * 100
            
            st.divider()
            show_formula_latex(r"$\text{Kadar Cl } (\%)= \frac{V_{TA} \times N_{AgNO3} \times BE_{Cl}}{Berat\_Sampel} \times 100$")
            
            col_res1, col_res2 = st.columns(2)
            with col_res1:
                st.metric(label="Volume Titik Akhir (TA)", value=f"{vol_ta} mL")
            with col_res2:
                st.success(f"📊 **Kadar Klor (Cl): {kadar_klor:.4f} %**")


# --- BRANCH 2: KOMPLEKSOMETRI ---
elif branch_option == "Kompleksometri (Kesadahan & Standarisasi)":
    st.header("2️⃣ Kompleksometri")
    
    task_choice = st.radio("Pilih Pekerjaan:", ["Penetapan Kesadahan Total", "Standarisasi EDTA dengan CaCO3"])

    with st.form(f"form_{task_choice.replace(' ', '_').lower()}"):
        
        if "Kesadahan" in task_choice:
            st.markdown("Penentuan kesadahan (Total