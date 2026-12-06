"""Basis pengetahuan sistem pakar diagnosa penyakit ibu hamil.
Sumber: Yasmin dkk. (2025), Bulletin of Computer Science Research 5(5), Tabel 2-4 dan Tabel 6.
"""

GEJALA = {
    "G01": "Lemas/letih/lesu",
    "G02": "Pucat pada wajah/tangan",
    "G03": "Gangguan penglihatan (kabur, kilatan cahaya)",
    "G04": "Sakit kepala ringan secara terus-menerus",
    "G05": "Nyeri atau rasa terbakar saat BAK",
    "G06": "Lingkar lengan atas (LiLA) < 23,5 cm",
    "G07": "Sering haus berlebihan (polidipsia)",
    "G08": "Hb < 11 gr/dL",
    "G09": "Janin besar (makrosomia)",
    "G10": "Mual dan muntah (di luar trimester I)",
    "G11": "Sulit konsentrasi",
    "G12": "Sering ingin BAK",
    "G13": "Mudah mengantuk",
    "G14": "Denyut jantung lemah",
    "G15": "Mudah lapar (polifagia)",
    "G16": "Demam ringan hingga tinggi",
    "G17": "Nyeri perut bawah",
    "G18": "Tekanan darah >= 140/90 mmHg",
    "G19": "Bibir/kuku pucat kebiruan",
    "G20": "Nafas pendek saat aktivitas ringan",
    "G21": "Riwayat keluarga dengan diabetes",
    "G22": "Berat badan naik drastis",
    "G23": "Gula darah puasa > 92 mg/dL",
    "G24": "Gula darah sewaktu (GDS) > 200 mg/dL",
    "G25": "Kurang nafsu makan",
    "G26": "Mata cekung",
    "G27": "Nyeri ulu hati (epigastrium)",
    "G28": "Nyeri pinggang atau punggung bawah",
    "G29": "Urin bercampur darah (hematuria)",
    "G30": "Berat badan rendah (< 45 kg)",
}

PENYAKIT = {
    "P1": {"nama": "Anemia",
           "keterangan": "Kondisi kekurangan sel darah merah atau hemoglobin selama kehamilan.",
           "solusi": "Pemberian suplemen zat besi, pola makan bergizi, dan pemantauan kadar Hb rutin."},
    "P2": {"nama": "Kekurangan Energi Kronis (KEK)",
           "keterangan": "Kekurangan asupan energi dan protein dalam waktu lama pada ibu hamil.",
           "solusi": "Perbaikan asupan gizi, pemberian makanan tambahan, dan pemantauan LiLA serta berat badan."},
    "P3": {"nama": "Preeklampsia",
           "keterangan": "Gangguan kehamilan ditandai tekanan darah tinggi dan tanda kerusakan organ.",
           "solusi": "Segera periksa ke dokter/bidan atau fasilitas kesehatan. Perlu pemantauan tekanan darah ketat."},
    "P4": {"nama": "Diabetes Gestasional",
           "keterangan": "Peningkatan kadar gula darah yang muncul selama kehamilan.",
           "solusi": "Pengaturan pola makan, aktivitas fisik, dan pemantauan gula darah oleh tenaga kesehatan."},
    "P5": {"nama": "Infeksi Saluran Kemih (ISK)",
           "keterangan": "Infeksi pada saluran kemih yang sering terjadi pada kehamilan.",
           "solusi": "Perbanyak minum air putih dan periksa ke tenaga kesehatan untuk pemeriksaan urin/antibiotik aman."},
}

# Tabel 4 (rule Forward Chaining): IF semua gejala AND THEN penyakit
RULES = {
    "P1": ["G01", "G02", "G04", "G08", "G11", "G13", "G19", "G20"],
    "P2": ["G01", "G06", "G14", "G25", "G26", "G30"],
    "P3": ["G03", "G04", "G10", "G18", "G22", "G27"],
    "P4": ["G07", "G09", "G15", "G12", "G21", "G22", "G23", "G24"],
    "P5": ["G01", "G05", "G12", "G16", "G17", "G28", "G29"],
}

# CF pakar per (penyakit, gejala).
# P1 diambil PERSIS dari Tabel 6 jurnal. P2-P5 TIDAK diberikan di jurnal -> nilai di bawah
# adalah ASUMSI (tanda 'ASUMSI') dan harus diganti kalau kamu punya nilai dari pakar.
CF_PAKAR = {
    "P1": {"G01": 0.8, "G02": 0.8, "G04": 0.8, "G08": 1.0, "G11": 0.6, "G13": 0.6, "G19": 0.8, "G20": 0.8},
    # ---- ASUMSI ----
    "P2": {"G01": 0.6, "G06": 1.0, "G14": 0.6, "G25": 0.8, "G26": 0.6, "G30": 1.0},
    "P3": {"G03": 0.8, "G04": 0.6, "G10": 0.6, "G18": 1.0, "G22": 0.8, "G27": 0.8},
    "P4": {"G07": 0.8, "G09": 0.8, "G15": 0.6, "G12": 0.6, "G21": 0.6, "G22": 0.6, "G23": 1.0, "G24": 1.0},
    "P5": {"G01": 0.4, "G05": 1.0, "G12": 0.8, "G16": 0.8, "G17": 0.6, "G28": 0.6, "G29": 1.0},
}
CF_ASUMSI = {"P2", "P3", "P4", "P5"}

# Tabel 1 (tingkat keyakinan user)
KEYAKINAN = {
    "Tidak ada gejala": 0.0,
    "Tidak yakin": 0.2,
    "Kurang yakin": 0.4,
    "Cukup yakin": 0.6,
    "Yakin": 0.8,
    "Sangat yakin": 1.0,
}
