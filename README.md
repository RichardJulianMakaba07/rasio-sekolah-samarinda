# Rasio Penduduk per SMA/SMK/MA di Kota Samarinda

## Pertanyaan
Kecamatan dan sisi Sungai Mahakam mana yang rasio penduduk per sekolahnya paling tinggi?

## Sumber Data
- Penduduk: Kota Samarinda Dalam Angka 2026 (BPS), data 2025.
- Sekolah: [Samarinda Dalam Peta](https://maps.samarindakota.go.id/), diakses 23 Desember 2026. Angka SMA termasuk MA.

## Alat
Python, pandas, matplotlib, SQLite, Streamlit

## Cara Menjalankan
```
pip install -r requirements.txt
python src/analisis.py
python src/analisis_sql.py
streamlit run src/dashboard.py
```

## Hasil
![Grafik rasio](output/grafik.png)
![Dashboard](output/dashboard.png)
![Dashboard](output/dashboard1.png)

## Temuan
- Samarinda Ilir memiliki rasio tertinggi (34.710), Samarinda Kota terendah (3.221).
- Selatan Mahakam memiliki rasio 11.412, sekitar 1,5 kali Utara Mahakam (7.673).

## Keterbatasan
- Penduduk mencakup semua umur.
- Daya tampung sekolah dan siswa lintas kecamatan belum diperhitungkan.
- Tahun data sekolah tidak diketahui.