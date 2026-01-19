import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# ===============================
# 1. DEFINISI VARIABEL FUZZY
# ===============================

# Input
kadar_air = ctrl.Antecedent(np.arange(0, 31, 1), 'kadar_air')
suhu = ctrl.Antecedent(np.arange(20, 71, 1), 'suhu')

# Output
kecepatan = ctrl.Consequent(np.arange(100, 1001, 1), 'kecepatan')

# ===============================
# 2. FUNGSI KEANGGOTAAN SEGITIGA
# ===============================

# Kadar Air Gabah (%)
kadar_air['kering']  = fuzz.trimf(kadar_air.universe, [0, 0, 14])
kadar_air['lembap']  = fuzz.trimf(kadar_air.universe, [12, 18, 20])
kadar_air['basah']   = fuzz.trimf(kadar_air.universe, [18, 30, 30])

# Suhu Mesin (°C)
suhu['rendah']   = fuzz.trimf(suhu.universe, [20, 20, 40])
suhu['optimal']  = fuzz.trimf(suhu.universe, [35, 45, 55])
suhu['tinggi']   = fuzz.trimf(suhu.universe, [50, 70, 70])

# Kecepatan Kipas (RPM)
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [100, 200, 300])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [250, 425, 600])
kecepatan['cepat']  = fuzz.trimf(kecepatan.universe, [500, 750, 1000])

# ===============================
# 3. VISUALISASI FUNGSI KEANGGOTAAN
# ===============================

kadar_air.view()
suhu.view()
kecepatan.view()

# ===============================
# 4. RULE BASE 3×3 (LENGKAP)
# ===============================

rules = [
    ctrl.Rule(kadar_air['kering'] & suhu['rendah'], kecepatan['lambat']),
    ctrl.Rule(kadar_air['kering'] & suhu['optimal'], kecepatan['lambat']),
    ctrl.Rule(kadar_air['kering'] & suhu['tinggi'], kecepatan['lambat']),

    ctrl.Rule(kadar_air['lembap'] & suhu['rendah'], kecepatan['sedang']),
    ctrl.Rule(kadar_air['lembap'] & suhu['optimal'], kecepatan['sedang']),
    ctrl.Rule(kadar_air['lembap'] & suhu['tinggi'], kecepatan['cepat']),

    ctrl.Rule(kadar_air['basah'] & suhu['rendah'], kecepatan['cepat']),
    ctrl.Rule(kadar_air['basah'] & suhu['optimal'], kecepatan['cepat']),
    ctrl.Rule(kadar_air['basah'] & suhu['tinggi'], kecepatan['sedang']),
]

# ===============================
# 5. SISTEM KONTROL
# ===============================

system_ctrl = ctrl.ControlSystem(rules)
simulation = ctrl.ControlSystemSimulation(system_ctrl)

# ===============================
# 6. INPUT USER (DINAMIS + DIBATASI)
# ===============================

ka = float(input("Masukkan kadar air gabah (%): "))
su = float(input("Masukkan suhu mesin (°C): "))

if not (0 <= ka <= 30 and 20 <= su <= 70):
    raise ValueError("Input di luar rentang yang diperbolehkan.")

simulation.input['kadar_air'] = ka
simulation.input['suhu'] = su

# ===============================
# 7. PROSES INFERENSI
# ===============================

simulation.compute()

# ===============================
# 8. OUTPUT & VISUALISASI CENTROID
# ===============================

print(f"\nKecepatan kipas optimal: {simulation.output['kecepatan']:.2f} RPM")

kecepatan.view(simulation=simulation)
plt.show()
