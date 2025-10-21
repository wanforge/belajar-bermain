# Game Fisika SMA

## 📝 Deskripsi

Folder ini berisi simulasi dan game fisika untuk tingkat Sekolah Menengah Atas yang dirancang untuk membantu siswa memahami konsep-konsep fisika melalui eksperimen virtual dan visualisasi interaktif.

## 🎮 Daftar Game

### 1. Simulasi Gerak Parabola (`simulasi_gerak_parabola.py`)

**Tujuan Pembelajaran:**
- Memahami konsep gerak parabola (proyektil)
- Mengetahui pengaruh sudut elevasi terhadap jarak tempuh
- Memahami komponen kecepatan horizontal dan vertikal
- Mengaplikasikan rumus fisika dalam konteks nyata

**Konsep yang Dipelajari:**
- Gerak parabola/proyektil
- Komponen vektor kecepatan (vx dan vy)
- Waktu tempuh dan jarak maksimum
- Tinggi maksimum proyektil
- Sudut optimal (45°) untuk jarak maksimum
- Pengaruh gravitasi pada gerak benda

**Rumus yang Digunakan:**
```
vx = v₀ × cos(θ)
vy = v₀ × sin(θ)
Jarak = (v₀² × sin(2θ)) / g
Tinggi maksimum = (vy²) / (2g)
Waktu total = (2 × vy) / g
```

**Cara Bermain:**

**Mode Latihan:**
1. Jalankan program:
   ```bash
   python3 simulasi_gerak_parabola.py
   ```
2. Pilih Mode 1 (Latihan)
3. Masukkan kecepatan awal (10-100 m/s)
4. Masukkan sudut elevasi (0-90°)
5. Lihat hasil simulasi dan visualisasi lintasan
6. Eksperimen dengan berbagai kombinasi nilai

**Mode Tantangan:**
1. Pilih Mode 2 (Tantangan)
2. Sistem akan memberikan target jarak
3. Kamu harus menentukan sudut yang tepat
4. Maksimal 5 percobaan untuk mencapai target
5. Dapatkan hint jika belum tepat

**Fitur:**
- Perhitungan akurat berdasarkan rumus fisika
- Visualisasi ASCII lintasan parabola
- Mode latihan untuk eksperimen bebas
- Mode tantangan untuk menguji pemahaman
- Hint dan tips pembelajaran
- Fun facts tentang gerak parabola

## 🎯 Tips untuk Guru dan Siswa

**Untuk Guru:**
- Gunakan mode latihan sebagai demonstrasi di kelas
- Minta siswa mencatat hubungan antara sudut dan jarak
- Diskusikan mengapa 45° optimal untuk jarak maksimum
- Hubungkan dengan aplikasi nyata (olahraga, militer, dll)

**Untuk Siswa:**
- Coba sudut 45° dan bandingkan dengan sudut lain
- Perhatikan bagaimana tinggi maksimum berubah dengan sudut
- Catat bahwa sudut 30° dan 60° menghasilkan jarak yang sama
- Pahami bahwa kecepatan horizontal konstan (tanpa hambatan udara)

## 💡 Aplikasi dalam Kehidupan Nyata

- **Olahraga**: Lemparan bola basket, tendangan bola
- **Militer**: Tembakan meriam, peluru kendali
- **Teknik Sipil**: Air mancur, sistem irigasi
- **Penerbangan**: Paket bantuan dari pesawat

## 🚀 Pengembangan Selanjutnya

Simulasi fisika lain yang bisa ditambahkan:
- Hukum Newton (gaya dan percepatan)
- Gerak harmonik sederhana (bandul, pegas)
- Hukum kekekalan energi
- Rangkaian listrik (Hukum Ohm)
- Gelombang dan bunyi
