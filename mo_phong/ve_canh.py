"""機器視覺圖解 — vẽ vật bằng toạ độ mm (khử răng cưa bằng khoảng cách có dấu). Mọi hình là 示意。"""
from __future__ import annotations
import numpy as np

NAP_D, NAP_CAO = 28.0, 16.0      # nắp chai: đường kính, chiều cao (mm)


def luoi(rong, cao, mmpx=0.1, cx=0.0, cy=0.0):
    """Lưới tâm pixel (mm). Gốc (cx, cy) ở giữa ảnh; y hướng xuống."""
    n, m = int(round(rong / mmpx)), int(round(cao / mmpx))
    x = (np.arange(n) - (n - 1) / 2) * mmpx + cx
    y = (np.arange(m) - (m - 1) / 2) * mmpx + cy
    return np.meshgrid(x.astype(np.float32), y.astype(np.float32))


def phu(sdf, mmpx):
    """Tỉ lệ pixel bị vật che (0–1) từ khoảng cách có dấu (âm = trong vật)."""
    return np.clip(0.5 - sdf / mmpx, 0, 1)


def sdf_hop(X, Y, w, h, r=0.0):
    qx, qy = np.abs(X) - w / 2 + r, np.abs(Y) - h / 2 + r
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r


def dan(A, mau, p):
    return A * (1 - p) + mau * p


def to_hop(A, X, Y, cx, cy, w, h, r, mau, mmpx, them=0.0):
    """Tô hộp bo góc tâm (cx, cy) lên A, chỉ tính trong khung bao cho nhanh. mau: số hoặc hàm (x, y) → mảng."""
    x0, y0 = float(X[0, 0]), float(Y[0, 0])
    le = 2 * mmpx + them
    j0, j1 = int((cx - w / 2 - le - x0) / mmpx), int((cx + w / 2 + le - x0) / mmpx) + 2
    i0, i1 = int((cy - h / 2 - le - y0) / mmpx), int((cy + h / 2 + le - y0) / mmpx) + 2
    c = np.s_[max(i0, 0):max(i1, 0), max(j0, 0):max(j1, 0)]
    x, y = X[c] - np.float32(cx), Y[c] - np.float32(cy)
    if x.size:
        p = phu(sdf_hop(x, y, w, h, r), mmpx)
        A[c] = dan(A[c], mau(x, y) if callable(mau) else np.float32(mau), p)
    return A


def ve_chai(kieu='ok', goc=0.0, dx=0.0, rong=80.0, cao=60.0, mmpx=0.1, nen=0.12, co=0.30, nap=0.75):
    """Cổ chai nhìn ngang. kieu: 'ok' | 'thieu' (không có nắp) | 'nghieng' (nắp lệch goc độ). dx: chai lệch ngang (mm)."""
    X, Y = luoi(rong, cao, mmpx, cx=-float(dx))
    A = np.full(X.shape, nen, np.float32)
    to = lambda cx, cy, w, h, r, m: to_hop(A, X, Y, cx, cy, w, h, r, m, mmpx)
    to(0, 23, 24, 34, 1.5, co)                       # cổ chai
    to(0, 12, 30, 3, 1.2, co * 1.25)                 # gờ cổ
    to(-8, 24, 2.0, 24, 1.0, co * 1.5)               # vệt sáng
    if kieu == 'thieu':
        to(0, 2, 22, 12, 0.8, co * 0.8)              # miệng chai để trần
        for k in range(3):
            to(0, 3.2 * k, 24, 1.0, 0.4, co * 1.2)
        return A
    khia = lambda x: np.float32(nap) * (0.94 + 0.06 * np.cos(np.pi * x))   # khía dọc trên nắp, bước 2 mm
    if goc == 0:
        to(0, 0, NAP_D, NAP_CAO, 1.6, lambda x, y: khia(x))
        return A
    t = np.float32(np.deg2rad(goc)); ys = np.float32(abs(goc) * 0.12)       # nắp nghiêng bị kênh lên một chút
    c = np.s_[:int((14 - float(Y[0, 0])) / mmpx), :]
    x, y = X[c], Y[c] + ys
    xr, yr = np.cos(t) * x + np.sin(t) * y, -np.sin(t) * x + np.cos(t) * y
    A[c] = dan(A[c], khia(xr), phu(sdf_hop(xr, yr, NAP_D, NAP_CAO, 1.6), mmpx))
    return A


def ve_nap_tren(d=NAP_D, x0=0.0, y0=0.0, dom=(), rong=40.0, cao=40.0, mmpx=0.1, nen=0.12, nap=0.70, mau_dom=0.35):
    """Nắp nhìn từ trên: đĩa tròn đường kính d; dom = [(x, y, đường kính)] là đốm bẩn, toạ độ so với tâm nắp."""
    X, Y = luoi(rong, cao, mmpx, cx=-float(x0), cy=-float(y0))
    r = np.hypot(X, Y)
    A = np.full(X.shape, nen, np.float32)
    A = dan(A, nap, phu(r - d / 2, mmpx))
    A = dan(A, nap * 0.92, phu(np.abs(r - d / 2 + 1.6) - 0.25, mmpx))    # gờ tròn sát mép
    for x, y, dd in dom:
        to_hop(A, X, Y, x, y, dd, dd, dd / 2, mau_dom, mmpx)
    return A
