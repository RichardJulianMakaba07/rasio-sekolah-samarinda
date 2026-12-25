from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Lokasi folder
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
OUTPUT = ROOT / "output"

# Baca dan periksa data
penduduk = pd.read_csv(RAW / "penduduk.csv")
sekolah = pd.read_csv(RAW / "sekolah.csv")

for nama, df in [("PENDUDUK", penduduk), ("SEKOLAH", sekolah)]:
    print("===", nama, "===")
    print(df)
    print(df.dtypes)
    print("Data Kosong:\n", df.isna().sum())
    print("Kecamatan Duplikat:", df["kecamatan"].duplicated().sum(), "\n")

# Bersihkan dan gabungkan
for df in (penduduk, sekolah):
    df["kecamatan"] = df["kecamatan"].str.strip().str.title()

kolom = [k for k in sekolah.columns if k != "kecamatan"]
sekolah["jumlah_sekolah"] = sekolah[kolom].sum(axis=1)

data = penduduk.merge(sekolah, on="kecamatan", how="outer", validate="one_to_one", indicator=True)
print(data["_merge"].value_counts())

# Hitung rasio
data["penduduk_per_sekolah"] = (data["jumlah_penduduk"] / data["jumlah_sekolah"]).round(0)
hasil = data.sort_values("penduduk_per_sekolah", ascending=False)
print(hasil[["kecamatan", "jumlah_penduduk", "jumlah_sekolah", "penduduk_per_sekolah"]])

hasil.to_csv(PROCESSED / "hasil.csv", index=False)

# Grafik
grafik = hasil.sort_values("penduduk_per_sekolah")

plt.figure(figsize=(10, 6))
batang = plt.barh(grafik["kecamatan"], grafik["penduduk_per_sekolah"])
plt.bar_label(batang, fmt="%.0f", padding=3)
plt.margins(x=0.1)
plt.title("Penduduk per SMA/SMK/MA di Kota Samarinda")
plt.xlabel("Jumlah Penduduk per Sekolah")
plt.tight_layout()
plt.savefig(OUTPUT / "grafik.png", dpi=150)
plt.show()