# EP05 打光｜Machine vision lighting

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**

## 同一道刮傷，換一盞燈為什麼差這麼多？

機器視覺裡常說「光打對了，程式就好寫一半」。`notebook.ipynb` 用一塊 20 × 15 mm、帶有細拉絲紋的模擬金屬板（板上有刮傷、印字 `A12` 和 ø3 mm 穿孔），固定板子與相機，只換燈的方向，分成三段測試：

- **四種打光對比**：分別用正面光（高角度環形光）、低角度光（15° 暗視野）、同軸光、背光拍攝同一塊板子，每盞燈各自在樣品板上把曝光調好一次，量測三種特徵相對周圍背景的對比。
- **只把正面光調亮**：不換燈，只將正面光亮度提高 25%（×1.25），觀察刮傷與背景一起變亮時，相對對比與灰階的變化。
- **邊坡陡與緩的細刮傷**：產生寬度不到一格像素（0.05–0.10 mm）的兩批 V 形細刮傷——陡坡（30–50°）與緩坡（10–20°）各 200 道，四盞燈拍同一批樣本；門檻由另外 200 張乾淨影像的 99% 分位決定，再用 200 張乾淨影像統計誤報率。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m05.json`，四盞燈的範例影像寫在 `hinh/`。

先猜猜看：板子和相機都不動，把正面光換成低角度光、同軸光或背光，哪一盞燈會讓刮傷完全看不見？

## 結果

![模擬影像：同一塊板子的四種打光：低角度光讓刮傷變亮，背光只看得到穿孔。](hinh/m05.png)

*模擬影像。同一塊板子的四種打光：低角度光讓刮傷變亮，背光只看得到穿孔。*

| 燈 | 刮傷對比 | 抓到陡坡細刮傷 | 抓到緩坡細刮傷 | 誤報 |
|---|---|---|---|---|
| 正面光 | 27.0 | 100% | 97% | 1.5% |
| 低角度光 | 89.4 | 100% | 6.5% | 1% |
| 同軸光 | 12.3 | 97% | 88.5% | 2.5% |
| 背光 | 0.1 | 0.5% | 1.5% | 0.5% |

- 答案：背光。它看不到刮傷，但看穿孔最清楚（對比 502.1）。
- 只把正面光調亮 25%，刮傷對比從 26.6 變 28.4，幾乎沒差：背景也一起變亮了。
- 沒有一盞燈全贏：低角度光對陡的刮傷最強，對緩的幾乎抓不到。

數字取自 [`data/m05.json`](data/m05.json)，只適用於這組模擬。

## English

In machine vision, illumination direction decides which surface features stand out and which disappear. Using a synthetic 20 × 15 mm brushed-metal plate carrying a V-groove scratch, printed text (`A12`), and a ø3 mm through-hole (with the plate and camera fixed), `notebook.ipynb` runs three tests: comparing feature-to-background contrast across front ring light, 15° low-angle (dark-field) light, coaxial light, and backlight (each calibrated once for exposure); raising front-light brightness by 25% (×1.25) to show why boosting intensity barely changes relative contrast; and testing all four lights on the same 200 steep (30–50°) and 200 shallow (10–20°) sub-pixel scratches (0.05–0.10 mm wide), with per-light thresholds set at the 99th percentile on 200 clean images and false positives measured on 200 additional clean images. Open `notebook.ipynb` and run all cells; outputs go to `data/m05.json` and `hinh/`.

### Results

*Simulated images, figure above. One plate under four lights: low-angle light brightens the scratch; backlight shows only the hole.*

| Light | Scratch contrast | Steep fine scratches found | Shallow fine scratches found | False alarms |
|---|---|---|---|---|
| Front | 27.0 | 100% | 97% | 1.5% |
| Low angle | 89.4 | 100% | 6.5% | 1% |
| Coaxial | 12.3 | 97% | 88.5% | 2.5% |
| Backlight | 0.1 | 0.5% | 1.5% | 0.5% |

- Backlight hides the scratch but shows the hole best (contrast 502.1).
- Making the front light 25% brighter moves scratch contrast only from 26.6 to 28.4, because the background brightens too.
- No light wins everywhere: low-angle light is strongest on steep scratches and nearly blind to shallow ones.

Numbers come from [`data/m05.json`](data/m05.json) and apply to this simulation only.
