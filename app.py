import streamlit as st

st.title("🌡️ Heat Lab")
st.caption("Belajar Kalor & Suhu")

menu = st.selectbox("Menu", ["🔥 Hitung Kalor", "🌡️ Perubahan Suhu", "🎯 Amunisi", "🎮 Quiz"])

# ================= KALOR =================
if menu == "🔥 Hitung Kalor":
    st.header("Hitung Kalor")

    st.info("Rumus: Q = m × c × ΔT")

    m = st.number_input("Massa (kg)")
    c = st.number_input("Kalor jenis (J/kg°C)")
    dT = st.number_input("Perubahan suhu (°C)")

    if st.button("Hitung"):
        Q = m * c * dT
        st.success(f"Kalor = {Q} Joule")

# ================= SUHU =================
elif menu == "🌡️ Perubahan Suhu":
    st.header("Perubahan Suhu")

    T1 = st.number_input("Suhu awal (°C)")
    T2 = st.number_input("Suhu akhir (°C)")

    if st.button("Hitung ΔT"):
        dT = T2 - T1
        st.success(f"Perubahan suhu = {dT} °C")

# ================= AMUNISI =================
elif menu == "🎯 Amunisi":
    st.header("Latihan Harian")

    st.write("Air 2 kg dipanaskan dari 30°C ke 50°C")

    if st.button("Jawaban"):
        st.success("ΔT = 20°C")

# ================= QUIZ =================
elif menu == "🎮 Quiz":
    st.header("Quiz Kalor")

    jawaban = st.radio(
        "Jika ΔT = 10°C, m = 2 kg, c = 4200, berapa kalor?",
        ["84000 J", "42000 J", "10000 J"]
    )

    if st.button("Cek"):
        if jawaban == "84000 J":
            st.success("Benar!")
        else:
            st.error("Salah!")
