from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / 'data' / 'processed'

data = pd.read_csv(PROCESSED/'hasil.csv')

selatan = ["Samarinda Seberang", "Loa Janan Ilir", "Palaran"]
wilayah = data[["kecamatan"]].copy()
wilayah["sisi"] = wilayah["kecamatan"].apply(lambda k: "Selatan Mahakam" if k in selatan else "Utara Mahakam")

conn = sqlite3.connect(PROCESSED/'samarinda.db')
data.to_sql("sekolah_penduduk", conn, if_exists="replace", index=False)
wilayah.to_sql("wilayah", conn, if_exists="replace", index=False)

query = """
SELECT w.sisi,
       SUM(s.jumlah_penduduk) AS penduduk,
       SUM(s.jumlah_sekolah) AS sekolah,
       ROUND(1.0 * SUM(s.jumlah_penduduk) / SUM(s.jumlah_sekolah)) AS rasio
FROM sekolah_penduduk AS s
JOIN wilayah AS w ON s.kecamatan = w.kecamatan
GROUP BY w.sisi
ORDER BY rasio DESC;
"""
print(pd.read_sql_query(query, conn))
conn.close()