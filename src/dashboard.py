from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
data = pd.read_csv(ROOT / "data" / "processed" / "akhir.csv")

st.title("Akses dan Kepadatan SMA/SMK/MA di Samarinda")

ukuran = {
    "Penduduk per sekolah": "penduduk_per_sekolah",
    "Murid per sekolah": "murid_per_sekolah",
    "Murid per guru": "murid_per_guru",
}
pilihan = st.selectbox("Pilih ukuran", list(ukuran))
kolom = ukuran[pilihan]

st.bar_chart(data, x="kecamatan", y=kolom, horizontal=True, sort=f"-{kolom}")
st.dataframe(data.sort_values(kolom, ascending=False)[["kecamatan", "jumlah_penduduk", "sekolah", "guru", "murid", kolom]],hide_index=True)
st.caption("Data 2025. Penduduk mencakup semua umur.")