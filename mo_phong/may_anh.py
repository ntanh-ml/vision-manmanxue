"""機器視覺圖解 — camera giả lập: ánh sáng → electron → nhiễu → số 0–255. 示意。 NumPy + OpenCV (Apache-2.0).

Quy ước: phản xạ R = 1, đèn = 1, phơi 0,3 ms → 80 % dung lượng giếng = 204 mức xám."""
from __future__ import annotations
import cv2
import numpy as np

GIENG = 10000.0      # electron tối đa một pixel (示意)
NHIEU_DOC = 8.0      # nhiễu đọc (electron)
PHOI_CHUAN = 0.3     # ms


def lam_mo(R, mo_px=0.0, nhoe=0.0, psf=0.6):
    """Mờ ống kính (đĩa tròn đường kính mo_px + Gauss psf) rồi nhòe ngang nhoe pixel."""
    A = R.astype(np.float32)
    if mo_px > 1:
        r = mo_px / 2; k = int(np.ceil(r)) * 2 + 1
        y, x = np.mgrid[:k, :k] - k // 2
        d = np.clip(r + 0.5 - np.hypot(x, y), 0, 1).astype(np.float32); d /= d.sum()
        A = cv2.filter2D(A, -1, d, borderType=cv2.BORDER_REPLICATE)
    if psf > 0:
        A = cv2.GaussianBlur(A, (0, 0), psf, borderType=cv2.BORDER_REPLICATE)
    if nhoe > 0:                      # hộp rộng nhoe pixel (kể cả phần lẻ), căn giữa
        n = int(np.ceil(nhoe)) | 1
        n = max(n, 3) if nhoe > 1 else 3
        x = np.arange(n) - n // 2
        d = np.clip(np.minimum(x + 0.5, nhoe / 2) - np.maximum(x - 0.5, -nhoe / 2), 0, None).astype(np.float32)
        d /= d.sum()
        A = cv2.filter2D(A, -1, d[None, :], borderType=cv2.BORDER_REPLICATE)
    return A


def chup(R, rng, den=1.0, phoi_ms=PHOI_CHUAN, mo_px=0.0, nhoe=0.0, psf=0.6, nhieu=True):
    """Trả về ảnh uint8. R: phản xạ × chiếu sáng cục bộ, 0–1 (được vượt 1 khi có chói)."""
    e = np.float32(0.8 * GIENG) * np.clip(lam_mo(R, mo_px, nhoe, psf), 0, None) * np.float32(den * phoi_ms / PHOI_CHUAN)
    if nhieu:
        # nhiễu photon (≈ √e) và nhiễu đọc độc lập → cộng phương sai
        e = e + np.sqrt(e + NHIEU_DOC ** 2) * rng.standard_normal(e.shape, dtype=np.float32)
    return np.clip(np.round(e / GIENG * 255), 0, 255).astype(np.uint8)
