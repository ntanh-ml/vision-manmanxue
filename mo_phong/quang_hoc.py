"""機器視覺圖解 — công thức quang học và thời gian dùng chung. 示意。 Chỉ NumPy (BSD-3)."""
from __future__ import annotations
import math

PX_MM = 3.45e-3            # cạnh một pixel trên 感光元件 (mm)
NX, NY = 1440, 1080        # số pixel ngang, dọc
F, WD, KHAU = 16.0, 480.0, 2.8   # 焦距 (mm), 工作距離 (mm), số f của 光圈
BANG_TAI = 300.0           # mm/s
BUOC_CHAI = 150.0          # mm giữa hai chai
PLC_SCAN = 0.010           # s
CAM_XILANH = 600.0         # mm từ camera tới xi lanh


def phong_dai(f=F, u=WD):
    """Độ phóng đại thấu kính mỏng m = f / (u − f)."""
    return f / (u - f)


def vung_nhin(f=F, u=WD, n=NX, px=PX_MM):
    """視野 (mm) theo thấu kính mỏng."""
    return n * px / phong_dai(f, u)


def tieu_cu_gan_dung(fov, u=WD, n=NX, px=PX_MM):
    """Công thức sổ tay: 焦距 = 感光元件尺寸 × 工作距離 ÷ 視野."""
    return n * px * u / fov


def mm_moi_px(f=F, u=WD, px=PX_MM):
    return px / phong_dai(f, u)


def vong_mo_px(u, f=F, N=KHAU, u_net=WD, px=PX_MM):
    """Đường kính vòng mờ (pixel) của vật ở u khi đã lấy nét ở u_net."""
    return abs(u - u_net) / u * f * f / (N * (u_net - f)) / px


def do_sau_truong(N=KHAU, f=F, u=WD, c_px=1.0, px=PX_MM):
    """景深: (gần, xa, tổng) mm khi cho phép vòng mờ c_px pixel."""
    c = c_px * px
    H = f * f / (N * c) + f
    gan = u * (H - f) / (H + u - 2 * f)
    xa = u * (H - f) / (H - u) if H > u else math.inf
    return gan, xa, xa - gan


def nhoe_px(phoi_ms, v=BANG_TAI, mmpx=0.1):
    """動態模糊 (pixel) = tốc độ × thời gian phơi ÷ cỡ pixel ngoài vật."""
    return v * phoi_ms / 1000 / mmpx


def phoi_toi_da_ms(nhoe=1.0, v=BANG_TAI, mmpx=0.1):
    return nhoe * mmpx / v * 1000
