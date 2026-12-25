from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
data = pd.read_csv(ROOT / "data" / "processed" / "hasil.csv")
sekolah = pd.read_csv(ROOT / "data" / "raw" / "sekolah.csv")

st.title("Rasio Penduduk per Sekolah di Samarinda")

# Semua kolom di sekolah.csv selain nama kecamatan adalah jenis sekolah
kolom = [k for k in sekolah.columns if k != "kecamatan"]
pilihan = st.multiselect("Jenis sekolah", kolom, default=kolom)

if not pilihan:
    st.warning("Pilih minimal satu jenis sekolah.")
    st.stop()

data["sekolah_dipilih"] = data[pilihan].sum(axis=1)
pembagi = data["sekolah_dipilih"].where(data["sekolah_dipilih"] > 0)
data["rasio"] = (data["jumlah_penduduk"] / pembagi).round(0)

st.bar_chart(data, x="kecamatan", y="rasio", horizontal=True, sort='-rasio')
st.dataframe(data[["kecamatan", "jumlah_penduduk", "sekolah_dipilih", "rasio"]])
st.caption("Penduduk mencakup semua umur. Kecamatan tanpa sekolah terpilih tidak punya rasio.")