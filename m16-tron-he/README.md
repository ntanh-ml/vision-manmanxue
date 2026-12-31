# EP16 整條線跑起來｜The Whole System

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非實際工廠照片或現場量測。**

## 一張需求單，怎麼變成一整條視覺檢測線？

作為「機器視覺圖解」系列的最終集，`notebook.ipynb` 把前十五集的硬體選型、影像演算法、PLC 交接與驗收統計全部串成一條可重跑的模擬產線：

- **需求單換算成系統參數**：以「每秒 `2` 瓶（間距 `150 mm`、帶速 `300 mm/s`）、抓沒有蓋／鎖歪／最小 `0.5 mm` 黑點、漏檢率 `1%` 以下」為出發點，算出鏡頭焦距 `16 mm`（工作距離 `480 mm`、感光元件寬 `4.97 mm`）、解析度 `0.1 mm / 像素`（最小黑點佔 `5` 格）與曝光時間 `0.3 ms`（動態模糊 `0.9` 格），再接上光電開關觸發、編碼器追蹤、二值化量角、以 `300` 張良品上限多一成定出的黑點門檻，以及帶編號送 PLC 且逾時先推掉的機制（光電開關和編碼器只列在設計裡，程式沒有模擬）。
- **跑 `1,000` 瓶與對照實驗**：在包含 `30` 個壞瓶（三種瑕疵各 `10` 瓶）與偶發電腦延遲的 `1,000` 瓶模擬上，完整系統與三種「一次拿掉一個決定」的對照組（改用 `0.3 mm / 像素` 便宜相機、曝光拉長到 `3 ms`、拿掉編號和逾時先推掉）都以同樣條件重新校準黑點門檻並計分，同時列出只拿掉其中一條 PLC 規則的對照結果。
- **硬體餘裕與驗收測試**：將黑點直徑由 `0.6 mm` 逐步縮小到 `0.1 mm`（每種大小各跑 `150` 瓶），觀察不同配置還能撐到多小；最後另以 `300` 個壞瓶（三種瑕疵各 `100` 瓶，僅測影像判斷）依「三的法則」（`3 ÷ 300 = 1%`，`95%` 信心上限）完成模擬驗收。

（所有影像、不良分布、處理延遲與驗收數據皆為電腦模擬示意；真實產線因打光、反光與機構誤差不同，上線前仍須重新量測與驗證。）

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m16.json` 與 `hinh/`。

先猜猜看：把「① 好的相機」、「② 很短的曝光」、「③ 編號和先推掉」這三個決定一次拿掉一個，同樣的一千瓶再跑一次，拿掉哪一個會把壞瓶放走？

## 結果

![模擬影像：同樣四種瓶子，三種拍法。](hinh/m16.png)

*模擬影像。同樣四種瓶子，三種拍法。*

| 1,000 瓶，30 瓶壞的 | 漏掉 | 誤剔 |
|---|---|---|
| 完整系統 | 0 | 9 |
| ① 換成便宜相機 | 0 | 9 |
| ② 曝光拉長到 3 毫秒 | 0 | 9 |
| ③ 拿掉編號和逾時先推掉 | **2** | 0 |

- 答案：③。漏掉的兩瓶都是鎖歪的。
- ①、② 在這一千瓶沒有差，差別在小黑點：0.3 mm 的黑點，完整系統抓到 100%，便宜相機只有 29.3%；0.2 mm 時，曝光 3 毫秒的剩 71.3%。
- 另外 300 個壞瓶的影像判斷驗收：漏掉 0 個。

數字取自 [`data/m16.json`](data/m16.json)，只適用於這組模擬。

## English

In the finale of the *Machine Vision Step by Step* series, `notebook.ipynb` connects the design decisions from the previous 15 episodes into one reproducible end-to-end simulated inspection line:

- **Spec sheet to numbers**: starts from a requirement sheet (`2` bottles/s at `150 mm` spacing and `300 mm/s` belt speed; detect missing cap, tilted cap, and dark spots `≥ 0.5 mm`; missed-defect rate `< 1%`) to compute the `16 mm` lens (`480 mm` working distance, `4.97 mm` sensor width), `0.1 mm/pixel` resolution (`5 px` for the smallest spot), and `0.3 ms` exposure (`0.9 px` motion blur), paired with photoelectric triggering, encoder tracking, binarization angle measurement, a spot threshold set at `1.1×` the maximum over `300` good bottles, and numbered PLC handoff with fail-safe timeout rejection (the photoelectric sensor and encoder are part of the design only; they are not simulated).
- **1,000-bottle run and ablations**: runs `1,000` simulated bottles (`30` defects, `10` per type) with occasional compute delays for the full system and compares removing one decision at a time—switching to a `0.3 mm/pixel` camera, extending exposure to `3 ms`, or removing the numbered-and-fail-safe PLC rules (re-tuning thresholds fairly and also reporting single-rule PLC ablations).
- **Design margin and acceptance test**: sweeps spot diameter from `0.6 mm` down to `0.1 mm` (`150` bottles per size) to measure hardware margin across configurations, then tests `300` unseen defective bottles (`100` per type, vision-only) using the rule of three (`3 / 300 = 1%` at `95%` confidence).

All images, defect distributions, processing delays, and acceptance results are synthetic simulations for illustration; real production lines must be re-measured and validated on site. Open `notebook.ipynb` and run all cells; outputs are written to `data/m16.json` and `hinh/`.

### Results

*Simulated images, figure above. The same four bottles taken three ways. From top: good camera with short exposure, cheap camera, 3 ms exposure.*

| 1,000 bottles, 30 defective | Missed | Good rejected |
|---|---|---|
| Full system | 0 | 9 |
| ① Cheaper camera | 0 | 9 |
| ② Exposure extended to 3 ms | 0 | 9 |
| ③ No IDs, no reject on timeout | **2** | 0 |

- Both missed bottles had tilted caps.
- ① and ② made no difference on these 1,000 bottles; they matter for smaller spots. At 0.3 mm the full system finds 100% and the cheap camera 29.3%; at 0.2 mm the 3 ms exposure finds 71.3%.
- Image-only acceptance test on another 300 defective bottles: 0 missed.

Numbers come from [`data/m16.json`](data/m16.json) and apply to this simulation only.
