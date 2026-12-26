## Sumber Data
- Penduduk: Kota Samarinda Dalam Angka 2026 (BPS), data 2025.
- Sekolah, guru, murid SMA/SMK/MA: BPS Kota Samarinda (dari Dapodik, semester ganjil), 2025.

## Cara Menjalankan
pip install -r requirements.txt
python src/analisis_beban.py
python src/analisis_sql.py
streamlit run src/dashboard.py

## Temuan
- Samarinda Ilir punya penduduk per sekolah tertinggi (34.710), tetapi murid per sekolah terendah (36).
- Loa Janan Ilir paling padat (530 murid per sekolah).
- Selatan Mahakam: 9.781 penduduk dan 452 murid per sekolah; Utara: 7.332 dan 386.

## Keterbatasan
- Penduduk mencakup semua umur.
- Daya tampung sekolah belum diperhitungkan.
- Data belum menunjukkan tempat tinggal murid.
- Data guru MA Sungai Pinang kosong meskipun ada 9 murid.