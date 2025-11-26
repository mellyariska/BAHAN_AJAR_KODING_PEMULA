import time

jumlah_minum = 0

def pengingat_minum():
    global jumlah_minum
    print("⏰ Waktunya minum air!")
    jumlah_minum += 1
    print(f"Kamu sudah minum {jumlah_minum} kali hari ini.")

# Simulasi setiap 5 detik (untuk demonstrasi, bukan 30 menit)
while jumlah_minum < 3:
    time.sleep(5)
    pengingat_minum()

print("🎉 Bagus! Kamu cukup minum hari ini.")
cuaca = input("Masukkan cuaca hari ini (cerah/hujan/dingin): ")

if cuaca == "cerah":
    print("☀️ Hari ini cerah! Pakai topi dan baju ringan.")
elif cuaca == "hujan":
    print("🌧 Jangan lupa bawa payung dan pakai jaket tahan air.")
elif cuaca == "dingin":
    print("🧣 Pakai jaket tebal dan syal ya.")
else:
    print("Cuaca tidak dikenali, tapi tetap semangat ya!")

print("Semoga harimu menyenangkan!")
