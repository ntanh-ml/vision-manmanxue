# EP07 觸發｜Triggering and encoders

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），非工廠實測數據。**

## 瓶子每次都拍偏，是相機的問題嗎？

在移動中的輸送帶上，相機必須在瓶子經過的瞬間收到「觸發」訊號才按下快門；判出不良品後，後方的氣缸也要在瓶子抵達時準時推出。`notebook.ipynb` 以每秒 300 mm 的輸送帶、每格像素 0.1 mm、1000 個模擬瓶子為例，比較兩段關鍵時序設計：

- **拍照觸發走哪條路**：比較「光電開關 → PLC（假設掃描週期 10 ms）→ 相機」與「光電開關直接接相機（假設延遲 0.05 ± 0.02 ms）」兩種接法，計算 1000 個瓶子在照片裡的位置前後差，並記錄前 60 瓶的偏移分布。
- **剔除氣缸算時間還是算距離**：相機到氣缸距離 600 mm、推桿容許誤差 ±20 mm、瓶子間隔 150 ± 10 mm，分別在定速 300 mm/s、變慢 5%／10%／20%，以及平均 300 mm/s、標準差 5% 的忽快忽慢五種速度下，比較「計時器等 2 秒」與「編碼器每 0.5 mm 送 1 個脈波、數滿 1200 個脈波」的推中率與最大偏移（忽略瓶子打滑與氣缸動作時間）。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m07.json`。

先猜猜看：瓶子每秒走 300 mm、PLC 每 10 毫秒掃描一圈，如果觸發訊號繞過 PLC 再叫相機拍照，照片裡的瓶子位置最多會差多少？

## 結果

![模擬資料：輸送帶忽快忽慢時，計時器常常推在容許範圍外，編碼器一直在範圍內。](hinh/m07.png)

*模擬資料。輸送帶忽快忽慢時，計時器常常推在容許範圍外，編碼器一直在範圍內。*

| 觸發方式 | 照片裡的位置前後差 |
|---|---|
| 經過 PLC（掃描 10 毫秒） | 2.995 mm（約 30 格） |
| 直接接相機 | 0.012 mm（約 0.1 格） |

| 輸送帶速度 | 計時器推中 | 編碼器推中 |
|---|---|---|
| 300 mm/s | 100% | 100% |
| 慢 5%／10%／20% | 0%（差 30／60／120 mm） | 100% |
| 忽快忽慢 | 46.6%（最多差 96.5 mm） | 100% |

答案：經過 PLC 大約差 3 mm，直接接相機幾乎不差。

數字取自 [`data/m07.json`](data/m07.json)，只適用於這組模擬。

## English

On a moving conveyor, a machine-vision camera needs a timely trigger signal to capture each bottle at the same position, and a downstream reject cylinder must fire right when a defective bottle arrives. Using a 300 mm/s conveyor, 0.1 mm/pixel spatial resolution, and 1,000 simulated bottles, `notebook.ipynb` evaluates both timing stages: comparing trigger jitter when a photoelectric switch is routed through a PLC (assumed 10 ms scan cycle) versus wired directly to the camera (assumed 0.05 ± 0.02 ms delay); and comparing a fixed 2-second timer against an encoder pulse counter (0.5 mm per pulse, 1,200 pulses over the 600 mm camera-to-cylinder distance, ±20 mm reject tolerance, 150 ± 10 mm bottle spacing) across constant 300 mm/s, 5% / 10% / 20% slower speeds, and a slowly fluctuating speed profile (mean 300 mm/s, 5% standard deviation, neglecting slip and actuator travel time). Open `notebook.ipynb` and run all cells; outputs are written to `data/m07.json`.

### Results

*Simulated data, figure above. When belt speed fluctuates, the timer often misses the tolerance band (grey); the encoder stays inside it.*

| Trigger path | Spread of bottle position in the image |
|---|---|
| Through the PLC (10 ms scan) | 2.995 mm (about 30 px) |
| Wired to the camera | 0.012 mm (about 0.1 px) |

| Belt speed | Timer hits | Encoder hits |
|---|---|---|
| 300 mm/s | 100% | 100% |
| 5 / 10 / 20% slower | 0% (off by 30 / 60 / 120 mm) | 100% |
| Fluctuating | 46.6% (off by up to 96.5 mm) | 100% |

Numbers come from [`data/m07.json`](data/m07.json) and apply to this simulation only.
