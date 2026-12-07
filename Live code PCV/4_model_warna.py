import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Baca citra & konversi BGR -> RGB
bgr = cv2.imread("grha_its.jpg")
if bgr is None:
    raise FileNotFoundError("File 'grha_its.jpg' tidak ditemukan di direktori kerja.")

rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
R_u8, G_u8, B_u8 = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]

# Normalisasi ke rentang [0, 1]
f = rgb.astype(np.float64) / 255.0
R, G, B = f[:, :, 0], f[:, :, 1], f[:, :, 2]


def rgb_to_cmyk(R, G, B):
    K = 1.0 - np.maximum(np.maximum(R, G), B)
    denom = 1.0 - K
    # Jika K = 1 (hitam pekat), C = M = Y = 0
    C = np.divide(1.0 - R - K, denom, out=np.zeros_like(R), where=denom > 1e-12)
    M = np.divide(1.0 - G - K, denom, out=np.zeros_like(G), where=denom > 1e-12)
    Y = np.divide(1.0 - B - K, denom, out=np.zeros_like(B), where=denom > 1e-12)
    return C, M, Y, K


def rgb_to_hsi(R, G, B):
    pembilang = 0.5 * ((R - G) + (R - B))
    penyebut = np.sqrt((R - G) ** 2 + (R - B) * (G - B))

    # Hindari pembagian nol (warna akromatik/abu-abu) & jepit ke [-1, 1] untuk arccos
    rasio = np.divide(pembilang, penyebut, out=np.zeros_like(pembilang), where=penyebut > 1e-12)
    theta = np.degrees(np.arccos(np.clip(rasio, -1.0, 1.0)))

    H = np.where(B <= G, theta, 360.0 - theta)
    H = np.where(penyebut > 1e-12, H, 0.0)

    jumlah = R + G + B
    min_rgb = np.minimum(np.minimum(R, G), B)
    rasio_min = np.divide(min_rgb, jumlah, out=np.zeros_like(jumlah), where=jumlah > 1e-12)
    S = np.where(jumlah > 1e-12, 1.0 - 3.0 * rasio_min, 0.0)
    I = jumlah / 3.0
    return H, S, I


def rgb_to_hsv_manual(R, G, B):
    M_val = np.maximum(np.maximum(R, G), B)
    m_val = np.minimum(np.minimum(R, G), B)
    delta = M_val - m_val

    V = M_val
    S = np.divide(delta, M_val, out=np.zeros_like(M_val), where=M_val > 1e-12)

    H = np.zeros_like(M_val)
    mask_d = delta > 1e-12
    mask_r = mask_d & (M_val == R)
    mask_g = mask_d & (M_val == G) & (~mask_r)
    mask_b = mask_d & (~mask_r) & (~mask_g)

    H[mask_r] = 60.0 * (((G[mask_r] - B[mask_r]) / delta[mask_r]) % 6.0)
    H[mask_g] = 60.0 * (((B[mask_g] - R[mask_g]) / delta[mask_g]) + 2.0)
    H[mask_b] = 60.0 * (((R[mask_b] - G[mask_b]) / delta[mask_b]) + 4.0)
    return H, S, V


# 2. Jalankan konversi
C, M, Y, K = rgb_to_cmyk(R, G, B)
H_hsi, S_hsi, I_hsi = rgb_to_hsi(R, G, B)
H_hsv, S_hsv, V_hsv = rgb_to_hsv_manual(R, G, B)

# Verifikasi dengan OpenCV (H: 0-179, S: 0-255, V: 0-255)
hsv_cv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)

# 3. Cetak sampel piksel tengah untuk validasi numerik
cy, cx = rgb.shape[0] // 2, rgb.shape[1] // 2
print(f"Sampel piksel ({cy}, {cx}):")
print(f"  RGB  : ({R_u8[cy, cx]}, {G_u8[cy, cx]}, {B_u8[cy, cx]})")
print(f"  CMYK : C={C[cy, cx]*100:.1f}%, M={M[cy, cx]*100:.1f}%, Y={Y[cy, cx]*100:.1f}%, K={K[cy, cx]*100:.1f}%")
print(f"  HSI  : H={H_hsi[cy, cx]:.2f}°, S={S_hsi[cy, cx]:.4f}, I={I_hsi[cy, cx]:.4f}")
print(f"  HSV  : H={H_hsv[cy, cx]:.2f}°, S={S_hsv[cy, cx]:.4f}, V={V_hsv[cy, cx]:.4f}")
print(f"  HSV (OpenCV uint8): H={hsv_cv[cy, cx, 0]}, S={hsv_cv[cy, cx, 1]}, V={hsv_cv[cy, cx, 2]}")

# 4. Visualisasi per model warna
fig, axes = plt.subplots(4, 4, figsize=(15, 13))
fig.suptitle("Konversi Model Warna - grha_its.jpg", fontsize=14, fontweight="bold")

# Baris 1: RGB
panels_rgb = [("RGB Asli", rgb, None), ("Kanal R", R_u8, "Reds"), ("Kanal G", G_u8, "Greens"), ("Kanal B", B_u8, "Blues")]
for ax, (title, img, cmap) in zip(axes[0], panels_rgb):
    ax.imshow(img, cmap=cmap)
    ax.set_title(title)
    ax.axis("off")

# Baris 2: CMYK
panels_cmyk = [("Cyan (C)", C), ("Magenta (M)", M), ("Yellow (Y)", Y), ("Black / Key (K)", K)]
for ax, (title, img) in zip(axes[1], panels_cmyk):
    ax.imshow(img, cmap="gray", vmin=0, vmax=1)
    ax.set_title(title)
    ax.axis("off")

# Baris 3: HSI
panels_hsi = [("HSI - Hue (0-360°)", H_hsi, "hsv", 360), ("HSI - Saturation", S_hsi, "gray", 1), ("HSI - Intensity", I_hsi, "gray", 1)]
for ax, (title, img, cmap, vmax) in zip(axes[2, :3], panels_hsi):
    ax.imshow(img, cmap=cmap, vmin=0, vmax=vmax)
    ax.set_title(title)
    ax.axis("off")
axes[2, 3].axis("off")

# Baris 4: HSV
panels_hsv = [("HSV - Hue (0-360°)", H_hsv, "hsv", 360), ("HSV - Saturation", S_hsv, "gray", 1), ("HSV - Value", V_hsv, "gray", 1)]
for ax, (title, img, cmap, vmax) in zip(axes[3, :3], panels_hsv):
    ax.imshow(img, cmap=cmap, vmin=0, vmax=vmax)
    ax.set_title(title)
    ax.axis("off")
axes[3, 3].axis("off")

plt.tight_layout()
plt.show()