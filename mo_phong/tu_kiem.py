"""Tự kiểm bộ mô phỏng 機器視覺圖解. Chạy: python tu_kiem.py → mọi dòng phải ĐẠT."""
import math, sys
import numpy as np
import quang_hoc as q, may_anh as ma, ve_canh as v, do_luong as dl
sys.stdout.reconfigure(encoding='utf-8')
ds = []
def kiem(ten, dk, ghi=''):
    ds.append(bool(dk)); print('ĐẠT ' if dk else 'HỎNG', ten, ghi)
rng = np.random.default_rng(1)
kiem('視野 ngang ≈ 144 mm', abs(q.vung_nhin() - 144) < 0.2, f'{q.vung_nhin():.2f}')
kiem('視野 dọc ≈ 108 mm', abs(q.vung_nhin(n=q.NY) - 108) < 0.2, f'{q.vung_nhin(n=q.NY):.2f}')
kiem('0,1 mm / px', abs(q.mm_moi_px() - 0.1) < 1e-3, f'{q.mm_moi_px():.5f}')
kiem('công thức sổ tay cho 144 mm ≈ 16,6 mm', abs(q.tieu_cu_gan_dung(144) - 16.56) < 0.01, f'{q.tieu_cu_gan_dung(144):.2f}')
kiem('nhòe 2 ms = 6 px', abs(q.nhoe_px(2) - 6) < 1e-9)
kiem('nhòe 1 px ⇔ 0,333 ms', abs(q.phoi_toi_da_ms() - 1 / 3) < 1e-9)
g, x, t = q.do_sau_truong(2.8)
kiem('景深: vòng mờ ở mép gần và mép xa đều = 1 px', abs(q.vong_mo_px(g) - 1) < 0.02 and abs(q.vong_mo_px(x) - 1) < 0.02, f'{g:.1f}–{x:.1f} mm')
R = np.full((200, 200), 1.0, np.float32)
A = ma.chup(R, rng)
kiem('R = 1 → mức xám 204', abs(A.mean() - 204) < 0.5, f'{A.mean():.1f}')
kiem('nhiễu photon đúng cỡ', abs(A.std() - math.sqrt(8000 + 64) / 10000 * 255) < 0.15, f'{A.std():.2f}')
Z = np.zeros((41, 201), np.float32); Z[:, 100] = 1
for n in (3, 6, 10):
    B = ma.lam_mo(Z, nhoe=n, psf=0)
    kiem(f'nhòe {n} px: tổng giữ nguyên, bề rộng đúng', abs(B[20].sum() - 1) < 1e-4 and abs(1 / B[20].max() - n) < 0.01, f'1/max = {1 / B[20].max():.2f}')
D = v.phu(np.hypot(*v.luoi(40, 40)) - 14, 0.1)
kiem('đĩa ø28: diện tích đúng', abs(D.sum() * 0.01 - math.pi * 196) < 0.1, f'{D.sum() * 0.01:.2f} / {math.pi * 196:.2f}')
A = ma.chup(v.ve_nap_tren(), rng)
kiem('đo ø28 bằng Otsu, sai < 0,05 mm', abs(dl.duong_kinh_mm(A, dl.otsu(A)) - 28) < 0.05, f'{dl.duong_kinh_mm(A, dl.otsu(A)):.3f}')
for kieu, goc, mong in (('ok', 0, 'ok'), ('thieu', 0, 'thieu'), ('nghieng', 6, 'nghieng'), ('nghieng', -6, 'nghieng')):
    k, S, a = dl.kiem_nap(ma.chup(v.ve_chai(kieu, goc), rng))
    kiem(f'kiem_nap {kieu} {goc}°', k == mong and (kieu != 'nghieng' or abs(abs(a) - 6) < 0.3), f'{k} S={S:.0f} góc={a:.2f}')
print(f'{sum(ds)}/{len(ds)} ĐẠT'); sys.exit(0 if all(ds) else 1)
