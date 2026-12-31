# EP09 相機校正｜Camera Calibration

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），非工廠實測數據。**

## 像素怎麼換成公釐？同一個瓶蓋，放到旁邊為什麼變小了？

相機拍出來的照片只有像素，沒有公釐。最直覺的做法是把 28 mm 的瓶蓋放在畫面正中間，量出它佔大約 280 格，就當成一格大約 0.1 mm；但鏡頭邊緣會有畸變（Distortion），把靠近四邊的畫面壓縮，同一個瓶蓋移到角落量出來就不一樣了。`notebook.ipynb` 以模擬相機（焦距 16 mm、像元 3.45 µm、1440 × 1080、工作距離 480 mm、假設徑向畸變係數 k1 = −0.30）與 15 張不同角度的模擬棋盤格（11 × 8 內角點、每格 10 mm）為例，用 `cv2.calibrateCamera` 算出鏡頭變形後，把 28 mm 瓶蓋隨機放在畫面 200 個位置（以誤差 ±0.10 mm 以內為量準標準），比較三種情況：

- **只用中間換算**：直接拿畫面正中間的一格大小（約 0.1001 mm）去乘格數，不做畸變校正。
- **加上畸變校正**：先用 15 張棋盤格算出的參數拉直畫面，再換算成公釐。
- **瓶子高 10 mm**：已完成畸變校正，但換成較高的瓶子（瓶蓋離鏡頭近 10 mm），沒有重新確認一格幾公釐。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m09.json`。

先猜猜看：已經拍棋盤格修好鏡頭畸變，原本鏡頭離瓶蓋 480 公釐，現在換一種高了 10 公釐的瓶子、瓶蓋一樣是 28 公釐，如果沒有重新換算，相機量出來會還是 28 公釐，還是會偏掉？大概會差多少？

## 結果

![模擬資料：離中心越遠，沒校正的尺寸越小；校正後都在容許範圍內；瓶子高了 10 mm，又全部超出範圍。](hinh/m09.png)

*模擬資料。離中心越遠，沒校正的尺寸越小；校正後都在容許範圍內；瓶子高了 10 mm，又全部超出範圍。*

| 做法（200 個位置） | 誤差在 ±0.10 mm 以內 | 誤差中位數 | 最大誤差 |
|---|---|---|---|
| 只用畫面中央的比例 | 31.5% | 0.169 mm | 0.529 mm |
| 加上畸變校正 | 100% | 0.009 mm | 0.052 mm |
| 校正後，瓶子高 10 mm | 0% | 0.596 mm | 0.648 mm |

答案：會偏掉，平均量成 28.6 mm，大約多 0.6 mm。校正估出的 k1 是 −0.301（設定值 −0.30）。

數字取自 [`data/m09.json`](data/m09.json)，只適用於這組模擬。

## English

A camera only counts pixels, not millimeters. Placing a known 28 mm bottle cap at the center of the frame gives a simple scale factor of roughly 0.1 mm/pixel, yet radial lens distortion compresses the edges of the image so the exact same cap measures smaller near the border. Using a simulated camera (16 mm lens focused at a 480 mm working distance, 3.45 µm pixel pitch, 1440 × 1080 sensor, assumed k1 = −0.30) and 15 tilted views of a simulated 11 × 8 checkerboard (10 mm squares), `notebook.ipynb` calibrates the camera with `cv2.calibrateCamera` and measures a 28 mm cap across 200 random positions in the field of view (±0.10 mm tolerance) under three conditions: using only the center mm/pixel scale, adding lens-distortion calibration, and keeping the old scale after switching to a bottle that is 10 mm taller. Open `notebook.ipynb` and run all cells; results are saved to `data/m09.json`.

### Results

*Simulated data, figure above. Without calibration, caps look smaller away from the centre. Calibration fixes that; a bottle 10 mm taller puts every reading out of tolerance again.*

| Method (200 positions) | Within ±0.10 mm | Median error | Largest error |
|---|---|---|---|
| Centre scale only | 31.5% | 0.169 mm | 0.529 mm |
| With distortion calibration | 100% | 0.009 mm | 0.052 mm |
| Calibrated, bottle 10 mm taller | 0% | 0.596 mm | 0.648 mm |

The taller bottle reads 28.6 mm on average, about 0.6 mm too large. The estimated k1 is −0.301 (set to −0.30).

Numbers come from [`data/m09.json`](data/m09.json) and apply to this simulation only.
