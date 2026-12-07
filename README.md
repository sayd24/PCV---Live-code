# Live Code PCV

Repositori ini berisi tugas live code untuk mata kuliah Pengolahan Citra dan Video (PCV).

## Daftar File

- **1-Intro.py**: Operasi dasar OpenCV, membaca gambar, dan filter warna pada gambar serta video.
- **2-ti-eq.py**: Penerapan transformasi intensitas dan ekualisasi histogram secara manual tanpa fungsi bawaan.
- **3-filter-spasial.py**: Penerapan berbagai macam filter spasial (lowpass, highpass, deteksi tepi) pada gambar.
- **4-model-warna.py**: Konversi ruang warna dari RGB ke CMYK, HSI, dan HSV pada gambar.
- **5-morphology.py**: Penerapan operasi morfologi citra (erosi, dilasi, opening, dan closing) pada gambar.

---

## Dokumentasi Hasil

### Live Code 1: Intro dan Filter Warna
<img src="Dokumentasi/1/1.asli.png" width="45%"> <img src="Dokumentasi/1/1.merah.png" width="45%">
<img src="Dokumentasi/1/1.hijau.png" width="45%"> <img src="Dokumentasi/1/1.biru.png" width="45%">

**Video Demo:**
<br>
<video src="https://github.com/user-attachments/assets/98ff12e5-6c00-4c7f-b733-fabf4beaf2c4" autoplay loop muted playsinline></video>

### Live Code 2: Transformasi Intensitas dan Ekualisasi
<img src="Dokumentasi/2/2.asli.png" width="45%"> <img src="Dokumentasi/2/2.ekual.png" width="45%">
<img src="Dokumentasi/2/2.gamma0.4.png" width="45%"> <img src="Dokumentasi/2/2.log.png" width="45%">
<img src="Dokumentasi/2/2.negatif.png" width="45%">

### Live Code 3: Filter Spasial
<img src="Dokumentasi/3/3.asli.png" width="45%"> <img src="Dokumentasi/3/3.box.png" width="45%">
<img src="Dokumentasi/3/3.gauss.png" width="45%"> <img src="Dokumentasi/3/3.median.png" width="45%">
<img src="Dokumentasi/3/3.sobel.png" width="45%"> <img src="Dokumentasi/3/3.unsharp.png" width="45%">

### Live Code 4: Konversi Model Warna
<img src="Dokumentasi/4/4.asli.png" width="45%"> <img src="Dokumentasi/4/4.cmyk.png" width="45%">

### Live Code 5: Operasi Morfologi Citra
<img src="Dokumentasi/5/5.asli.png" width="45%"> <img src="Dokumentasi/5/5.biner.png" width="45%">

---

## Cara Menjalankan Program

1. Lakukan instalasi library yang dibutuhkan dengan menjalankan perintah:
   ```bash
   pip install opencv-python numpy matplotlib
