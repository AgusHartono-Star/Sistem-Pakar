from engine import diagnose
# Tabel 5 jurnal
fakta = {"G01":0.6,"G02":0.8,"G04":0.6,"G08":0.8,"G11":0.4,"G13":0.6,"G19":0.6,"G20":0.4}
h = diagnose(fakta)[0]
print(h["nama"], h["rule_terpenuhi_penuh"], round(h["cf"],4))
for l in h["langkah"]: print(l["gejala"], round(l["cf_gejala"],4), round(l["cf_kombinasi"],4))
assert h["nama"]=="Anemia" and abs(h["cf"]-0.9967)<0.001
print("OK")
