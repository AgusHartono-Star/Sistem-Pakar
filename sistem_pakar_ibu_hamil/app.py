import pandas as pd
import streamlit as st
from knowledge_base import GEJALA, PENYAKIT, RULES, CF_PAKAR, CF_ASUMSI, KEYAKINAN
from engine import diagnose, tingkat

st.set_page_config(page_title="Sistem Pakar Penyakit Ibu Hamil", page_icon="🤰", layout="wide")
st.title("🤰 Sistem Pakar Diagnosa Penyakit pada Ibu Hamil")
st.caption("Metode Forward Chaining + Certainty Factor. Berdasarkan Yasmin dkk. (2025), Bulletin of Computer Science Research 5(5).")

tab1, tab2, tab3 = st.tabs(["Konsultasi", "Basis Pengetahuan", "Tentang"])

with tab1:
    st.info("Pilih tingkat keyakinan untuk setiap gejala yang kamu rasakan. Biarkan **Tidak ada gejala** kalau tidak dirasakan.")
    if st.button("Isi contoh kasus Anemia (Tabel 5 jurnal)"):
        contoh = {"G01": "Cukup yakin", "G02": "Yakin", "G04": "Cukup yakin", "G08": "Yakin",
                  "G11": "Kurang yakin", "G13": "Cukup yakin", "G19": "Cukup yakin", "G20": "Kurang yakin"}
        for g in GEJALA:
            st.session_state[f"in_{g}"] = contoh.get(g, "Tidak ada gejala")
    if st.button("Reset"):
        for g in GEJALA:
            st.session_state[f"in_{g}"] = "Tidak ada gejala"

    opsi = list(KEYAKINAN.keys())
    fakta = {}
    cols = st.columns(2)
    for i, (kode, nama) in enumerate(GEJALA.items()):
        with cols[i % 2]:
            pilih = st.selectbox(f"{kode} - {nama}", opsi, key=f"in_{kode}")
            fakta[kode] = KEYAKINAN[pilih]

    if st.button("🔍 Diagnosa", type="primary"):
        if not any(v > 0 for v in fakta.values()):
            st.warning("Pilih minimal satu gejala.")
        else:
            hasil = diagnose(fakta)
            if not hasil:
                st.warning("Gejala yang dipilih tidak cocok dengan rule manapun.")
            else:
                utama = hasil[0]
                info = PENYAKIT[utama["kode"]]
                st.subheader("Hasil Diagnosa")
                c1, c2, c3 = st.columns(3)
                c1.metric("Penyakit terdeteksi", utama["nama"])
                c2.metric("Persentase keyakinan", f"{utama['cf']*100:.2f}%")
                c3.metric("Tingkat keyakinan", tingkat(utama["cf"]))
                st.write(f"**CF Final:** `{utama['cf']:.4f}`")
                st.write(f"**Rule terpenuhi:** {utama['gejala_cocok']} dari {utama['gejala_total']} gejala "
                         f"({'penuh, sesuai rule Forward Chaining' if utama['rule_terpenuhi_penuh'] else 'sebagian saja, anggap sebagai dugaan'})")
                st.write(f"**Keterangan:** {info['keterangan']}")
                st.write(f"**Solusi:** {info['solusi']}")
                if utama["kode"] in CF_ASUMSI:
                    st.caption("⚠️ Nilai CF pakar penyakit ini belum tersedia di jurnal (memakai nilai asumsi).")

                st.subheader("Perbandingan semua penyakit")
                st.dataframe(pd.DataFrame([{
                    "Penyakit": h["nama"], "Gejala cocok": f"{h['gejala_cocok']}/{h['gejala_total']}",
                    "Rule penuh": "Ya" if h["rule_terpenuhi_penuh"] else "Tidak",
                    "CF": round(h["cf"], 4), "Persen": f"{h['cf']*100:.2f}%"} for h in hasil]),
                    hide_index=True, width='stretch')

                with st.expander("Lihat langkah perhitungan CF"):
                    for h in hasil:
                        st.markdown(f"**{h['nama']}**")
                        st.dataframe(pd.DataFrame([{
                            "Gejala": l["gejala"], "CF User": l["cf_user"], "CF Pakar": l["cf_pakar"],
                            "CF Gejala (User x Pakar)": round(l["cf_gejala"], 4),
                            "CF Kombinasi": round(l["cf_kombinasi"], 4)} for l in h["langkah"]]),
                            hide_index=True, width='stretch')
    st.caption("Sistem ini hanya alat bantu diagnosa awal, bukan pengganti pemeriksaan tenaga kesehatan.")

with tab2:
    st.subheader("Rule Forward Chaining (Tabel 4)")
    st.dataframe(pd.DataFrame([{
        "Rule": f"Rule {i}", "Penyakit": PENYAKIT[p]["nama"],
        "IF (semua gejala)": " AND ".join(g)} for i, (p, g) in enumerate(RULES.items(), 1)]),
        hide_index=True, width='stretch')
    st.subheader("Daftar Gejala (Tabel 2)")
    st.dataframe(pd.DataFrame({"Kode": list(GEJALA), "Gejala": list(GEJALA.values())}),
                 hide_index=True, width='stretch')
    st.subheader("Nilai CF Pakar")
    baris = []
    for p, d in CF_PAKAR.items():
        for g, v in d.items():
            baris.append({"Penyakit": PENYAKIT[p]["nama"], "Gejala": g, "CF Pakar": v,
                          "Sumber": "Jurnal (Tabel 6)" if p not in CF_ASUMSI else "Asumsi"})
    st.dataframe(pd.DataFrame(baris), hide_index=True, width='stretch')

with tab3:
    st.markdown("""
**Alur sistem:** gejala dari user (fakta) → Forward Chaining mencocokkan dengan rule IF-THEN →
Certainty Factor: `CF gejala = CF pakar × CF user`, lalu digabung dengan `CF combine = CF1 + CF2 × (1 − CF1)`.

**Catatan:** jurnal hanya memberi nilai CF pakar lengkap untuk Anemia. Untuk 4 penyakit lain
nilainya asumsi dan bisa diganti di `knowledge_base.py`.
""")
