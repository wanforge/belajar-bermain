# Algoritma dan Struktur Data - Kuliah

## 📝 Deskripsi

Folder ini berisi visualisasi dan game interaktif untuk membantu mahasiswa memahami konsep algoritma dan struktur data yang diajarkan di perguruan tinggi. Setiap visualisasi dirancang untuk memberikan pemahaman intuitif tentang bagaimana algoritma bekerja.

## 🎮 Daftar Visualisasi

### 1. Visualisasi Algoritma Sorting (`visualisasi_sorting.html`)

**Tujuan Pembelajaran:**
- Memahami cara kerja berbagai algoritma sorting
- Membandingkan efisiensi algoritma berdasarkan jumlah perbandingan dan pertukaran
- Memvisualisasikan kompleksitas waktu algoritma
- Memahami trade-off antara waktu dan ruang (space-time tradeoff)

**Algoritma yang Divisualisasikan:**

1. **Bubble Sort**
   - Konsep: Membandingkan elemen berdekatan dan menukar jika tidak terurut
   - Kompleksitas: O(n²) rata-rata dan worst case
   - Best case: O(n) jika sudah terurut
   - Cocok untuk: Array kecil, pembelajaran dasar

2. **Selection Sort**
   - Konsep: Mencari elemen minimum dan menempatkan di posisi yang benar
   - Kompleksitas: O(n²) untuk semua kasus
   - Keuntungan: Jumlah swap minimal
   - Cocok untuk: Ketika swap mahal

3. **Insertion Sort**
   - Konsep: Membangun sorted array satu elemen pada satu waktu
   - Kompleksitas: O(n²) rata-rata, O(n) best case
   - Keuntungan: Efisien untuk data hampir terurut
   - Cocok untuk: Array kecil, data streaming

4. **Quick Sort**
   - Konsep: Divide and conquer dengan pivot
   - Kompleksitas: O(n log n) rata-rata, O(n²) worst case
   - Keuntungan: In-place, cepat untuk data acak
   - Cocok untuk: Array besar, penggunaan umum

**Cara Menggunakan:**

1. **Persiapan:**
   ```bash
   # Buka file di web browser
   # Tidak perlu instalasi, langsung di browser
   ```

2. **Langkah-langkah:**
   - Pilih algoritma sorting dari dropdown
   - Tentukan jumlah elemen (5-50)
   - Atur kecepatan animasi
   - Klik "Generate Array Baru" untuk membuat data acak
   - Klik "Mulai Sorting" untuk memulai visualisasi
   - Amati perbandingan, pertukaran, dan waktu eksekusi

3. **Eksperimen yang Disarankan:**
   - Bandingkan semua algoritma dengan array yang sama (gunakan size konsisten)
   - Perhatikan perbedaan jumlah perbandingan dan pertukaran
   - Coba dengan array berukuran berbeda (kecil vs besar)
   - Amati bagaimana kecepatan berpengaruh pada pemahaman

**Fitur:**
- Visualisasi real-time dengan warna berbeda untuk setiap operasi
- Counter untuk perbandingan dan pertukaran
- Timer untuk mengukur waktu eksekusi
- Informasi kompleksitas algoritma
- Kontrol kecepatan animasi
- Generate random array
- Stop/start control

**Insight yang Bisa Didapat:**

1. **Bubble Sort:**
   - Elemen "menggelembung" ke posisi yang benar
   - Banyak pertukaran untuk array acak
   - Inefficient untuk data besar

2. **Selection Sort:**
   - Pertukaran minimal
   - Perbandingan tetap banyak
   - Performa konsisten (tidak terpengaruh kondisi awal)

3. **Insertion Sort:**
   - Efisien untuk data hampir terurut
   - Build sorted portion secara bertahap
   - Good for small arrays

4. **Quick Sort:**
   - Paling cepat untuk data acak
   - Partition strategy penting
   - Recursive nature terlihat

## 🎯 Tips untuk Mahasiswa

**Saat Belajar:**
- Jalankan setiap algoritma beberapa kali dengan data berbeda
- Catat pola yang muncul
- Bandingkan jumlah operasi antar algoritma
- Hubungkan dengan analisis kompleksitas teoritis

**Saat Ujian/Tugas:**
- Pahami trade-off setiap algoritma
- Ketahui kapan menggunakan algoritma tertentu
- Ingat bahwa Big-O adalah worst case
- Pertimbangkan juga best case dan average case

**Untuk Coding:**
- Implementasi sendiri setelah memahami visualisasi
- Test dengan berbagai input (sorted, reverse, random)
- Measure actual performance
- Gunakan profiler untuk validasi

## 📊 Perbandingan Algoritma

| Algoritma | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble    | O(n) | O(n²)   | O(n²) | O(1)  | Ya     |
| Selection | O(n²)| O(n²)   | O(n²) | O(1)  | Tidak  |
| Insertion | O(n) | O(n²)   | O(n²) | O(1)  | Ya     |
| Quick     |O(n log n)|O(n log n)|O(n²)|O(log n)| Tidak |

## 🚀 Pengembangan Selanjutnya

Visualisasi lain yang bisa ditambahkan:
- Merge Sort, Heap Sort
- Search Algorithms (Binary Search, Linear Search)
- Graph Algorithms (DFS, BFS, Dijkstra)
- Tree Traversal (Inorder, Preorder, Postorder)
- Dynamic Programming (Fibonacci, Knapsack)
- Data Structures (Stack, Queue, Linked List)

## 📚 Referensi Tambahan

- Introduction to Algorithms (CLRS)
- Algorithm Design Manual (Skiena)
- Visualgo.net untuk visualisasi lebih lanjut
- LeetCode untuk practice problems

---

**Selamat Belajar! Happy Coding! 💻**
