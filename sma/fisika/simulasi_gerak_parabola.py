#!/usr/bin/env python3
"""
Simulasi Gerak Parabola - Fisika SMA
Membantu siswa memahami konsep gerak parabola dan hubungan antara kecepatan awal, sudut, dan jarak tempuh
"""

import math

def tampilkan_judul():
    """Menampilkan judul simulasi"""
    print("\n" + "="*60)
    print("🚀 SIMULASI GERAK PARABOLA - FISIKA SMA 🚀")
    print("="*60)
    print("Pelajari bagaimana sudut dan kecepatan mempengaruhi")
    print("jarak tempuh proyektil!\n")

def hitung_gerak_parabola(v0, sudut_derajat):
    """
    Menghitung parameter gerak parabola
    
    Args:
        v0: kecepatan awal (m/s)
        sudut_derajat: sudut elevasi (derajat)
    
    Returns:
        dict: parameter gerak (jarak, waktu, tinggi maksimum)
    """
    # Konstanta gravitasi (m/s^2)
    g = 9.8
    
    # Konversi sudut ke radian
    sudut_rad = math.radians(sudut_derajat)
    
    # Komponen kecepatan
    vx = v0 * math.cos(sudut_rad)
    vy = v0 * math.sin(sudut_rad)
    
    # Waktu total di udara
    waktu_total = (2 * vy) / g
    
    # Jarak horizontal maksimum
    jarak_max = vx * waktu_total
    
    # Tinggi maksimum
    tinggi_max = (vy ** 2) / (2 * g)
    
    # Waktu mencapai tinggi maksimum
    waktu_puncak = vy / g
    
    return {
        'jarak': jarak_max,
        'waktu_total': waktu_total,
        'tinggi_max': tinggi_max,
        'waktu_puncak': waktu_puncak,
        'vx': vx,
        'vy': vy
    }

def tampilkan_hasil(v0, sudut, hasil):
    """Menampilkan hasil simulasi dengan detail"""
    print("\n" + "-"*60)
    print("HASIL SIMULASI")
    print("-"*60)
    print(f"Kecepatan Awal (v₀)     : {v0:.2f} m/s")
    print(f"Sudut Elevasi (θ)       : {sudut}°")
    print(f"Komponen Kecepatan:")
    print(f"  - Horizontal (vₓ)     : {hasil['vx']:.2f} m/s")
    print(f"  - Vertikal (vᵧ)       : {hasil['vy']:.2f} m/s")
    print()
    print(f"Jarak Horizontal        : {hasil['jarak']:.2f} meter")
    print(f"Tinggi Maksimum         : {hasil['tinggi_max']:.2f} meter")
    print(f"Waktu Total di Udara    : {hasil['waktu_total']:.2f} detik")
    print(f"Waktu Mencapai Puncak   : {hasil['waktu_puncak']:.2f} detik")
    print("-"*60)

def visualisasi_sederhana(jarak, tinggi):
    """Membuat visualisasi ASCII sederhana dari lintasan"""
    print("\nVISUALISASI LINTASAN (sederhana):")
    print("-"*60)
    
    # Skala untuk visualisasi
    lebar = 50
    tinggi_vis = 10
    
    # Normalisasi nilai
    jarak_norm = min(jarak / 100 * lebar, lebar - 1)
    tinggi_norm = min(tinggi / 50 * tinggi_vis, tinggi_vis - 1)
    
    # Buat grid
    for y in range(tinggi_vis, -1, -1):
        baris = ""
        for x in range(lebar):
            # Hitung posisi relatif
            if y == 0:
                baris += "-"
            elif x == 0 or x == int(jarak_norm):
                if abs(y - (tinggi_norm * (1 - (x / jarak_norm if jarak_norm > 0 else 0)))) < 1:
                    baris += "*"
                else:
                    baris += " "
            else:
                # Perkiraan lintasan parabola
                if jarak_norm > 0:
                    y_parabola = tinggi_norm * (1 - ((x - jarak_norm/2) / (jarak_norm/2)) ** 2)
                    if abs(y - y_parabola) < 0.5:
                        baris += "·"
                    else:
                        baris += " "
                else:
                    baris += " "
        print(baris)
    
    print("0" + " "*(int(jarak_norm)-1) + "X" + " "*(lebar - int(jarak_norm) - 1))
    print(f"\nJarak: {jarak:.1f}m, Tinggi maks: {tinggi:.1f}m")
    print("-"*60)

def mode_latihan():
    """Mode latihan untuk bereksperimen dengan parameter"""
    print("\n📚 MODE LATIHAN")
    print("Coba berbagai kombinasi kecepatan dan sudut!\n")
    
    while True:
        try:
            v0 = float(input("Masukkan kecepatan awal (m/s) [10-100]: "))
            if 10 <= v0 <= 100:
                break
            print("Kecepatan harus antara 10-100 m/s")
        except ValueError:
            print("Mohon masukkan angka yang valid!")
    
    while True:
        try:
            sudut = float(input("Masukkan sudut elevasi (derajat) [0-90]: "))
            if 0 <= sudut <= 90:
                break
            print("Sudut harus antara 0-90 derajat")
        except ValueError:
            print("Mohon masukkan angka yang valid!")
    
    hasil = hitung_gerak_parabola(v0, sudut)
    tampilkan_hasil(v0, sudut, hasil)
    visualisasi_sederhana(hasil['jarak'], hasil['tinggi_max'])
    
    # Fun facts
    print("\n💡 TAHUKAH KAMU?")
    if abs(sudut - 45) < 5:
        print("Sudut 45° memberikan jarak horizontal MAKSIMUM!")
    if sudut < 30:
        print("Sudut rendah → lintasan datar, jarak sedang")
    elif sudut > 60:
        print("Sudut tinggi → lintasan tinggi, jarak pendek")
    else:
        print("Sudut optimal untuk jarak jauh adalah sekitar 45°")

def mode_tantangan():
    """Mode tantangan dengan target jarak"""
    print("\n🎯 MODE TANTANGAN")
    print("Capai jarak target dengan mengatur sudut yang tepat!\n")
    
    import random
    target_jarak = random.randint(50, 200)
    v0 = 30  # Kecepatan tetap
    
    print(f"Kecepatan awal: {v0} m/s (tetap)")
    print(f"Target jarak: {target_jarak} meter")
    print("Cari sudut yang tepat untuk mencapai target!\n")
    
    percobaan = 0
    max_percobaan = 5
    
    while percobaan < max_percobaan:
        percobaan += 1
        print(f"\nPercobaan {percobaan}/{max_percobaan}")
        
        try:
            sudut = float(input("Masukkan sudut tembakan (0-90°): "))
            if not (0 <= sudut <= 90):
                print("Sudut harus antara 0-90 derajat")
                continue
        except ValueError:
            print("Mohon masukkan angka yang valid!")
            continue
        
        hasil = hitung_gerak_parabola(v0, sudut)
        jarak = hasil['jarak']
        
        print(f"Jarak yang dicapai: {jarak:.2f} meter")
        
        selisih = abs(jarak - target_jarak)
        
        if selisih < 5:
            print("🎉 SEMPURNA! Kamu berhasil mencapai target!")
            tampilkan_hasil(v0, sudut, hasil)
            return
        elif selisih < 15:
            print("👍 HAMPIR! Coba lagi!")
            if jarak < target_jarak:
                print("Hint: Tambah sudutnya sedikit")
            else:
                print("Hint: Kurangi sudutnya sedikit")
        else:
            if jarak < target_jarak:
                print("⬆️ Terlalu dekat! Perbesar sudut")
            else:
                print("⬇️ Terlalu jauh! Perkecil sudut")
    
    # Jika gagal
    print(f"\n😅 Percobaan habis! Sudut optimal adalah sekitar {math.degrees(math.asin(target_jarak * 9.8 / (v0 ** 2)) / 2):.1f}°")

def main():
    """Fungsi utama"""
    tampilkan_judul()
    
    while True:
        print("\nPilih Mode:")
        print("1. Mode Latihan (Eksperimen bebas)")
        print("2. Mode Tantangan (Capai target)")
        print("3. Keluar")
        
        pilihan = input("\nPilihan kamu (1/2/3): ")
        
        if pilihan == '1':
            mode_latihan()
        elif pilihan == '2':
            mode_tantangan()
        elif pilihan == '3':
            print("\nTerima kasih sudah belajar! 🚀")
            print("Ingat: Sudut 45° memberikan jarak maksimum!\n")
            break
        else:
            print("Pilihan tidak valid!")
        
        print("\n" + "="*60)

if __name__ == "__main__":
    main()
