import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Baca citra & konversi ke grayscale (bobot BT.601) lalu biner
bgr = cv2.imread("grha_its.jpg")
if bgr is None:
    raise FileNotFoundError("File 'grha_its.jpg' tidak ditemukan di direktori kerja.")

gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

# Pengambangan biner (objek = 255, latar = 0) menggunakan metode Otsu
thresh_val, biner = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 2. Definisikan Structuring Element (SE)
# Pilihan bentuk: cv2.MORPH_ELLIPSE, cv2.MORPH_RECT, cv2.MORPH_CROSS
se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))

# 3. Empat operasi morfologi utama
# borderType=BORDER_CONSTANT & borderValue=0 mengikuti konvensi buku Gonzalez & Woods
erosi = cv2.erode(biner, se, borderType=cv2.BORDER_CONSTANT, borderValue=0)
dilasi = cv2.dilate(biner, se, borderType=cv2.BORDER_CONSTANT, borderValue=0)
opening = cv2.morphologyEx(biner, cv2.MORPH_OPEN, se)   # Erosi lalu Dilasi
closing = cv2.morphologyEx(biner, cv2.MORPH_CLOSE, se)  # Dilasi lalu Erosi

# 4. Validasi sifat himpunan bagian & komposisi berurutan
opening_manual = cv2.dilate(erosi, se, borderType=cv2.BORDER_CONSTANT, borderValue=0)
closing_manual = cv2.erode(dilasi, se, borderType=cv2.BORDER_CONSTANT, borderValue=0)

n_erosi = np.count_nonzero(erosi)
n_open = np.count_nonzero(opening)
n_asli = np.count_nonzero(biner)
n_close = np.count_nonzero(closing)
n_dilasi = np.count_nonzero(dilasi)

print(f"Ambang Otsu terpilih : {thresh_val:.0f}")
print("Verifikasi hubungan himpunan bagian (Erosi <= Opening <= Asli <= Closing <= Dilasi):")
print(f"  {n_erosi} <= {n_open} <= {n_asli} <= {n_close} <= {n_dilasi} -> "
      f"{n_erosi <= n_open <= n_asli <= n_close <= n_dilasi}")
print(f"Opening == Dilate(Erode) : {np.array_equal(opening, opening_manual)}")
print(f"Closing == Erode(Dilate) : {np.array_equal(closing, closing_manual)}")

# 5. Visualisasi hasil
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle("Operasi Morfologi Citra (SE Elips 7x7) - grha_its.jpg", fontsize=14, fontweight="bold")

hasil = [
    ("1. Citra Grayscale", gray),
    (f"2. Citra Biner (Otsu = {thresh_val:.0f})", biner),
    (f"3. Erosi (Piksel objek: {n_erosi})", erosi),
    (f"4. Dilasi (Piksel objek: {n_dilasi})", dilasi),
    (f"5. Opening (Piksel objek: {n_open})", opening),
    (f"6. Closing (Piksel objek: {n_close})", closing),
]

for ax, (title, img) in zip(axes.flat, hasil):
    ax.imshow(img, cmap="gray", vmin=0, vmax=255)
    ax.set_title(title)
    ax.axis("off")

plt.tight_layout()
plt.show()