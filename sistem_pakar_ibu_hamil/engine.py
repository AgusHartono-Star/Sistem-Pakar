"""Mesin inferensi: Forward Chaining + Certainty Factor."""
from knowledge_base import RULES, CF_PAKAR, PENYAKIT


def cf_combine(cf_old, cf_new):
    """Persamaan 3 jurnal: CF1 + CF2 * (1 - CF1)."""
    return cf_old + cf_new * (1 - cf_old)


def diagnose(fakta):
    """fakta: dict {kode_gejala: CF_user}. Gejala dengan CF 0 diabaikan.
    Mengembalikan list hasil per penyakit, urut dari CF tertinggi."""
    fakta = {g: v for g, v in fakta.items() if v and v > 0}
    hasil = []
    for p, syarat in RULES.items():
        cocok = [g for g in syarat if g in fakta]  # forward chaining: cocokkan fakta dengan rule
        if not cocok:
            continue
        cf = 0.0
        langkah = []
        for g in cocok:
            cf_gejala = CF_PAKAR[p][g] * fakta[g]  # Persamaan 2
            cf_baru = cf_gejala if not langkah else cf_combine(cf, cf_gejala)
            langkah.append({"gejala": g, "cf_user": fakta[g], "cf_pakar": CF_PAKAR[p][g],
                            "cf_gejala": cf_gejala, "cf_kombinasi": cf_baru})
            cf = cf_baru
        hasil.append({
            "kode": p,
            "nama": PENYAKIT[p]["nama"],
            "rule_terpenuhi_penuh": len(cocok) == len(syarat),
            "gejala_cocok": len(cocok),
            "gejala_total": len(syarat),
            "cf": cf,
            "langkah": langkah,
        })
    hasil.sort(key=lambda h: (h["rule_terpenuhi_penuh"], h["cf"]), reverse=True)
    return hasil


def tingkat(cf):
    if cf >= 0.9: return "Sangat yakin"
    if cf >= 0.7: return "Yakin"
    if cf >= 0.5: return "Cukup yakin"
    if cf >= 0.3: return "Kurang yakin"
    return "Tidak yakin"
