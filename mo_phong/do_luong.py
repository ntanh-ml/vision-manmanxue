"""機器視覺圖解 — xử lý ảnh cổ điển dùng chung (OpenCV, Apache-2.0). Mã MIT."""
from __future__ import annotations
import cv2
import numpy as np


def vien_lon_nhat(nhi_phan):
    c, _ = cv2.findContours(nhi_phan.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return max(c, key=cv2.contourArea) if c else None


def goc_nghieng(vien):
    """Góc của cạnh dài hình chữ nhật nhỏ nhất bao quanh, đưa về (−45, 45] độ."""
    (_, _), (w, h), a = cv2.minAreaRect(vien)
    if w < h:
        a += 90
    while a > 45:
        a -= 90
    while a <= -45:
        a += 90
    return a


def kiem_nap(anh, mmpx=0.1, nguong=110, goc_cho_phep=3.0, dien_tich_min=0.6, danh_nghia=28.0 * 16.0, vung=18.0):
    """Chương trình kiểm nắp chai: chỉ nhìn khung giữa ±vung mm → 二值化 → 輪廓 → diện tích và góc.
    Trả về (kết luận, diện tích mm², góc)."""
    g, r = anh.shape[1] // 2, int(round(vung / mmpx))
    v = vien_lon_nhat(anh[:, g - r:g + r] > nguong)
    if v is None:
        return 'thieu', 0.0, 0.0
    S = cv2.contourArea(v) * mmpx ** 2
    if S < dien_tich_min * danh_nghia:
        return 'thieu', S, 0.0
    g = goc_nghieng(v)
    return ('nghieng' if abs(g) > goc_cho_phep else 'ok'), S, g


def duong_kinh_mm(anh, nguong, mmpx=0.1):
    """Đường kính tương đương từ diện tích vùng sáng (đếm pixel)."""
    v = vien_lon_nhat(anh > nguong)
    if v is None:
        return float('nan')
    m = np.zeros(anh.shape, np.uint8)
    cv2.drawContours(m, [v], -1, 1, -1)
    return 2 * np.sqrt(m.sum() / np.pi) * mmpx


def otsu(anh):
    t, _ = cv2.threshold(anh, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return float(t)
