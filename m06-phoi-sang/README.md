# EP06 曝光時間｜Exposure time and motion blur

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**

## 瓶子在跑，快門要多快才不會糊？

輸送帶不會停下來等相機拍照。曝光太長，瓶子在快門打開的這段時間裡繼續前進，影像會產生動態模糊；曝光太短，進光量不夠，畫面變暗、雜訊變大。`notebook.ipynb` 固定輸送帶速度為每秒 300 mm、空間解析度為每格像素 0.1 mm，從 0.05 ms 到 3 ms 測試八組曝光時間，並比較原本的弱燈與加強 6 倍的強燈：

- **動態模糊格數**：計算八組曝光時間下瓶子移動的像素格數，以及把模糊壓在自訂上限 1 格以內所需的曝光時間上限。
- **偵測 0.3 mm 淡色小點**：在 ø28 mm 模擬瓶蓋上隨機放置淡色小點，以 200 張乾淨瓶蓋的 99% 分位定出每組條件的門檻，再於新的 200 張有瑕疵與 200 張乾淨瓶蓋上統計抓到率與誤報率，同時記錄瓶蓋灰階。
- **分辨瑕疵與灰塵（接續 EP04）**：用 0.30 mm 淡色瑕疵與 0.15 mm 深色灰塵各 200 張學習直徑門檻，再於新的各 200 張（共 400 張）測試集上計算分對比例，比較弱燈與 6 倍強燈在短曝光時的差別。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m06.json`，範例影像寫在 `hinh/`。

先猜猜看：輸送帶每秒走 300 mm、一格像素 0.1 mm，曝光 2 毫秒的時候，瓶子會在照片裡糊掉幾格？

## 結果

![模擬影像：同一個 0.3 mm 小點：0.05 毫秒太暗，2 毫秒被拖長，強燈加 0.2 毫秒最清楚。](hinh/m06.png)

*模擬影像。同一個 0.3 mm 小點：0.05 毫秒太暗，2 毫秒被拖長，強燈加 0.2 毫秒最清楚。*

- 每 1 毫秒糊掉 3 格，所以 2 毫秒糊 6 格。要壓在 1 格以內，曝光不能超過約 0.333 毫秒。
- 弱燈抓小點：0.05 毫秒只抓到 2.5%，0.1 毫秒 47%，0.2 毫秒以上 100%。
- 分辨瑕疵和灰塵：弱燈最好是 0.33 毫秒的 95%，拉到 1 毫秒掉到 82.7%；強燈在 0.2 毫秒就有 100%。

數字取自 [`data/m06.json`](data/m06.json)，只適用於這組模擬。

## English

On a moving conveyor, exposure time is a direct trade-off between motion blur and photon/read noise: too long blurs the moving bottle, while too short leaves the image too dark for reliable inspection. Fixing the conveyor speed at 300 mm/s and spatial resolution at 0.1 mm/pixel, `notebook.ipynb` sweeps eight exposure times from 0.05 ms to 3 ms under both a baseline dim light and a 6× brighter light: calculating motion blur in pixels and the exposure ceiling for a 1-pixel blur budget; testing detection of a faint 0.3 mm spot on a synthetic ø28 mm bottle cap (per-condition 99th-percentile threshold on 200 clean caps, evaluated on 200 defective + 200 clean caps); and repeating the EP04 size-classification task (0.30 mm faint defect vs. 0.15 mm dark dust, thresholded on 200 + 200 training images and evaluated on 200 + 200 new test images) to show how brighter lighting unlocks short, sharp exposures. Open `notebook.ipynb` and run all cells; outputs go to `data/m06.json` and `hinh/`.

### Results

*Simulated images, figure above. The same 0.3 mm spot: too dark at 0.05 ms, smeared at 2 ms, clearest with a strong light at 0.2 ms.*

- Motion blur grows by 3 pixels per millisecond, so 2 ms smears 6 pixels. Staying under 1 pixel needs an exposure of about 0.333 ms or less.
- Finding the spot under the weak light: 2.5% at 0.05 ms, 47% at 0.1 ms, 100% from 0.2 ms.
- Telling defect from dust: the weak light peaks at 95% (0.33 ms) and falls to 82.7% at 1 ms; the strong light reaches 100% at 0.2 ms.

Numbers come from [`data/m06.json`](data/m06.json) and apply to this simulation only.
