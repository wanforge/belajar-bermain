#!/usr/bin/env python3
"""
Game Penjumlahan untuk SD
Membantu siswa belajar operasi penjumlahan dasar dengan cara yang menyenangkan
"""

import random

def tampilkan_judul():
    """Menampilkan judul game"""
    print("\n" + "="*50)
    print("🎮 GAME PENJUMLAHAN - LEVEL SD 🎮")
    print("="*50)
    print("Ayo latih kemampuan penjumlahan kamu!\n")

def buat_soal(tingkat_kesulitan):
    """
    Membuat soal penjumlahan berdasarkan tingkat kesulitan
    
    Args:
        tingkat_kesulitan: 1 (mudah), 2 (sedang), 3 (sulit)
    
    Returns:
        tuple: (angka1, angka2, jawaban)
    """
    if tingkat_kesulitan == 1:
        # Mudah: 1-10
        angka1 = random.randint(1, 10)
        angka2 = random.randint(1, 10)
    elif tingkat_kesulitan == 2:
        # Sedang: 10-50
        angka1 = random.randint(10, 50)
        angka2 = random.randint(10, 50)
    else:
        # Sulit: 50-100
        angka1 = random.randint(50, 100)
        angka2 = random.randint(50, 100)
    
    jawaban = angka1 + angka2
    return angka1, angka2, jawaban

def main():
    """Fungsi utama untuk menjalankan game"""
    tampilkan_judul()
    
    # Pilih tingkat kesulitan
    print("Pilih tingkat kesulitan:")
    print("1. Mudah (1-10)")
    print("2. Sedang (10-50)")
    print("3. Sulit (50-100)")
    
    while True:
        try:
            tingkat = int(input("\nMasukkan pilihan (1/2/3): "))
            if tingkat in [1, 2, 3]:
                break
            else:
                print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")
        except ValueError:
            print("Mohon masukkan angka yang valid!")
    
    # Pilih jumlah soal
    while True:
        try:
            jumlah_soal = int(input("Berapa soal yang ingin kamu kerjakan? (1-20): "))
            if 1 <= jumlah_soal <= 20:
                break
            else:
                print("Pilih antara 1-20 soal.")
        except ValueError:
            print("Mohon masukkan angka yang valid!")
    
    # Mulai game
    print("\n" + "="*50)
    print("GAME DIMULAI!")
    print("="*50 + "\n")
    
    skor = 0
    
    for i in range(1, jumlah_soal + 1):
        angka1, angka2, jawaban_benar = buat_soal(tingkat)
        
        print(f"Soal {i}/{jumlah_soal}:")
        print(f"{angka1} + {angka2} = ?")
        
        try:
            jawaban_user = int(input("Jawaban kamu: "))
            
            if jawaban_user == jawaban_benar:
                print("✓ BENAR! Hebat! 🎉\n")
                skor += 1
            else:
                print(f"✗ Kurang tepat. Jawaban yang benar adalah {jawaban_benar}\n")
        except ValueError:
            print(f"✗ Input tidak valid! Jawaban yang benar adalah {jawaban_benar}\n")
    
    # Tampilkan hasil akhir
    print("="*50)
    print("GAME SELESAI!")
    print("="*50)
    print(f"Skor kamu: {skor}/{jumlah_soal}")
    
    persentase = (skor / jumlah_soal) * 100
    print(f"Persentase: {persentase:.1f}%\n")
    
    # Berikan apresiasi
    if persentase == 100:
        print("🌟 SEMPURNA! Kamu luar biasa! 🌟")
    elif persentase >= 80:
        print("👏 BAGUS SEKALI! Terus pertahankan! 👏")
    elif persentase >= 60:
        print("👍 CUKUP BAIK! Terus berlatih! 👍")
    else:
        print("💪 Jangan menyerah! Coba lagi ya! 💪")
    
    # Tanya apakah ingin bermain lagi
    print("\n" + "="*50)
    main_lagi = input("Mau main lagi? (y/n): ").lower()
    if main_lagi == 'y':
        main()
    else:
        print("\nTerima kasih sudah bermain! Sampai jumpa! 👋")

if __name__ == "__main__":
    main()
