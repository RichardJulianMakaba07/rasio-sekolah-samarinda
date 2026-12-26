from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

kolom = ["kecamatan", "sekolah_n", "sekolah_s", "sekolah",
         "guru_n", "guru_s", "guru", "murid_n", "murid_s", "murid"]

daftar = []
for jenis in ["sma", "smk", "ma"]:
    df = pd.read_csv(RAW / f"{jenis}.csv", skiprows=4, header=None,
                     names=kolom, encoding="utf-8-sig")
    df = df.replace("-", 0)
    df = df[df["kecamatan"] != "Samarinda"]   # buang baris total kota
    daftar.append(df)

gabung = pd.concat(daftar)
angka = ["sekolah", "guru", "murid"]
gabung[angka] = gabung[angka].astype(int)

beban = gabung.groupby("kecamatan")[angka].sum()
beban["murid_per_sekolah"] = (beban["murid"] / beban["sekolah"]).round(0)
beban["murid_per_guru"] = (beban["murid"] / beban["guru"]).round(1)

print(beban.sort_values("murid_per_sekolah", ascending=False))
beban.to_csv(ROOT / "data" / "processed" / "beban.csv")

penduduk = pd.read_csv(RAW / "penduduk.csv")
penduduk["kecamatan"] = penduduk["kecamatan"].str.strip().str.title()

akhir = penduduk.merge(beban.reset_index(), on="kecamatan", validate="one_to_one")
akhir["penduduk_per_sekolah"] = (akhir["jumlah_penduduk"] / akhir["sekolah"]).round(0)

print(akhir[["kecamatan", "penduduk_per_sekolah", "murid_per_sekolah"]]
      .sort_values("penduduk_per_sekolah", ascending=False))
akhir.to_csv(ROOT / "data" / "processed" / "akhir.csv", index=False)