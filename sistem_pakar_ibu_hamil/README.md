# Sistem Pakar Diagnosa Penyakit Ibu Hamil (Forward Chaining + Certainty Factor)

## Jalankan lokal
    pip install -r requirements.txt
    streamlit run app.py

## Deploy ke Streamlit Community Cloud
1. Upload semua file ke repo GitHub (app.py, engine.py, knowledge_base.py, requirements.txt).
2. Buka share.streamlit.io, login GitHub, klik New app.
3. Pilih repo, branch main, Main file path: app.py, lalu Deploy.

## Struktur
- knowledge_base.py : gejala, penyakit, rule FC, CF pakar, tabel keyakinan
- engine.py         : inferensi FC + hitung CF
- app.py            : antarmuka Streamlit
- test_engine.py    : uji contoh kasus Anemia dari jurnal (hasil 0.9967)
