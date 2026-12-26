# Akses dan Kepadatan SMA/SMK/MA di Kota Samarinda

## Pertanyaan
Kecamatan mana yang penduduk per sekolahnya paling tinggi, dan apakah sekolah di sana juga paling padat?

## Sumber Data
- Penduduk: Kota Samarinda Dalam Angka 2026 (BPS), data 2025.
- Sekolah, guru, murid SMA/SMK/MA: BPS Kota Samarinda (dari Dapodik, semester ganjil), 2025.

## Alat
Python, pandas, SQLite, Streamlit

## Cara Menjalankan
- pip install -r requirements.txt
- python src/analisis_beban.py
- python src/analisis_sql.py
- streamlit run src/dashboard.py

## Dashboard

### Penduduk per Sekolah
<img src="output/dashboard_penduduk_per_sekolah.jpeg" alt="Penduduk per sekolah" width="600">

### Murid per Sekolah
<img src="output/dashboard_murid_per_sekolah.jpeg" alt="Murid per sekolah" width="600">

### Murid per Guru
<img src="output/dashboard_murid_per_guru.jpeg" alt="Murid per guru" width="600">

## Temuan
- Samarinda Ilir memiliki penduduk per sekolah tertinggi (34.710), tetapi murid per sekolah terendah (36).
- Loa Janan Ilir memiliki murid per sekolah tertinggi (530).
- Murid per guru di sembilan kecamatan berkisar 14–17. Samarinda Ilir jauh lebih rendah (6).
- Selatan Mahakam memiliki 9.781 penduduk dan 452 murid per sekolah, sedangkan Utara Mahakam 7.332 dan 386.

Penduduk per sekolah yang tinggi belum tentu berarti sekolahnya padat.

## Keterbatasan
- Data penduduk mencakup semua umur, bukan hanya usia sekolah.
- Daya tampung sekolah belum diperhitungkan.
- Data tidak menunjukkan tempat tinggal murid.
- Tanda "-" pada data dianggap nol.
- Data guru MA Sungai Pinang kosong meskipun ada 9 murid.
- Jumlah guru termasuk kepala sekolah.