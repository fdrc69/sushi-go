import streamlit as st

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="SushiGo Order Here",
    page_icon="🍣",
    layout="wide"
)

# -------------------------
# CUSTOM CSS
# -------------------------
st.markdown("""
<style>
.main {
    background-color: #f5efe6;
}

.title {
    text-align: center;
    font-size: 60px;
    font-weight: bold;
    color: #556b2f;
    margin-top: 10px;
}

.subtitle {
    text-align: center;
    font-size: 22px;
    color: #444;
    margin-bottom: 30px;
}

.card {
    background-color: white;
    padding: 15px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

.price {
    color: #c0392b;
    font-size: 22px;
    font-weight: bold;
}

.buy-btn {
    background-color: orange;
    color: white;
    padding: 10px 20px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# HEADER
# -------------------------
st.markdown('<div class="title">SUSHIGO ORDER HERE</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Fresh Sushi Bento Box 🍱</div>', unsafe_allow_html=True)

# -------------------------
# MENU DATA
# -------------------------
menu = {
    "Paket A": 60000,
    "Paket B": 50000,
    "Paket C": 50000,
    "Paket D": 65000,
    "Paket E": 75000,
    "Paket F": 50000
}

# -------------------------
# DISPLAY MENU
# -------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>Paket A</h3>
        <p class="price">Rp 60.000</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Paket D</h3>
        <p class="price">Rp 65.000</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>Paket B</h3>
        <p class="price">Rp 50.000</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Paket E</h3>
        <p class="price">Rp 75.000</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h3>Paket C</h3>
        <p class="price">Rp 50.000</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Paket F</h3>
        <p class="price">Rp 50.000</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------
# ORDER SECTION
# -------------------------
st.header("🛒 Order Menu")

selected_menu = st.selectbox(
    "Pilih Paket",
    list(menu.keys())
)

qty = st.number_input(
    "Jumlah Order",
    min_value=1,
    step=1
)

# -------------------------
# TOTAL PRICE
# -------------------------
total = menu[selected_menu] * qty

st.subheader(f"💰 Total Harga : Rp {total:,}")

# -------------------------
# PAYMENT METHOD
# -------------------------
payment = st.radio(
    "Metode Pembayaran",
    ["Cash", "QRIS", "Transfer Bank"]
)

# -------------------------
# BUY BUTTON
# -------------------------
if st.button("BUY"):
    st.success("Pesanan berhasil dibuat! 🎉")

    st.write("### Detail Pesanan")
    st.write(f"Menu : {selected_menu}")
    st.write(f"Jumlah : {qty}")
    st.write(f"Pembayaran : {payment}")
    st.write(f"Total Bayar : Rp {total:,}")

# -------------------------
# FLOWCHART
# -------------------------
st.markdown("---")
st.header("📌 Flowchart Sistem")

st.markdown("""
1. User membuka aplikasi  
2. User memilih menu sushi  
3. Sistem mengecek menu  
4. User memasukkan jumlah order  
5. Sistem menghitung total harga  
6. User memilih metode pembayaran  
7. Sistem memproses pembayaran  
8. Pesanan berhasil dibuat  
""")
