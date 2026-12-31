# EP08 二值化｜Thresholding

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），非工廠實測數據。**

## 照片變成黑白兩色，門檻該設多少？

條碼本來就是黑與白，但瓶蓋的灰階照片有 0 到 255 共 256 種亮度；想靠「數白色像素」算出瓶蓋直徑，程式得先決定哪裡算白、哪裡算黑，這一步就是二值化（Binarization）。`notebook.ipynb` 以俯拍 200 個模擬瓶蓋（真實直徑 28.00 ± 0.05 mm、位置隨機偏移 ±3 mm、每格像素 0.1 mm、鏡頭微糊 2 像素）為例，把「直徑誤差在 ±0.10 mm 以內」當成量準標準，在三種燈光下比較三種做法：

- **三種燈光**：亮度正常且均勻；整張一起忽明忽暗（亮度倍率 0.45–1.10 隨機）；一邊暗一邊亮（左 25% 漸增到右 115%）。
- **三種做法**：固定門檻 84（正常亮度下瓶蓋 143 與背景 24 的中間值）；每張各自用大津法（Otsu）自動找門檻；在同一盞燈下先拍一張空白白板（只拍一次、所有照片共用），把照片除以白板拉平亮度（平場校正 Flat-field）後再做大津法。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m08.json`，示意圖輸出在 `hinh/`。

先猜猜看：燈光正常時瓶蓋灰階大約 143、固定門檻設在 84，如果燈用久了亮度只剩一半、門檻還沒改，量出來的瓶蓋會一樣準、量起來小一點，還是發生別的事？

## 結果

![模擬影像：三種燈光、三種做法的二值化結果。](hinh/m08.png)

*模擬影像。三種燈光、三種做法的二值化結果。*

誤差在 ±0.10 mm 以內的比例（每種燈光 200 個瓶蓋）：

| 燈光 | 固定門檻 84 | Otsu | 平場校正＋Otsu |
|---|---|---|---|
| 正常 | 100% | 100% | 100% |
| 忽明忽暗 | 54% | 100% | 100% |
| 一邊暗 | 0% | 31% | 100% |

亮度只剩一半時，瓶蓋整個掉到門檻以下，畫面全黑（圖的第二排），不是量小一點而已。

數字取自 [`data/m08.json`](data/m08.json)，只適用於這組模擬。

## English

Unlike a barcode designed to be black and white, a grayscale camera image has 256 intensity levels (0–255). Measuring a bottle cap's diameter by counting foreground pixels first requires binarization (thresholding) to separate bright pixels from the dark background. Using 200 simulated top-down bottle caps (true diameter 28.00 ± 0.05 mm, random ±3 mm position offset, 0.1 mm/pixel, 2-pixel lens blur) and a ±0.10 mm diameter tolerance, `notebook.ipynb` evaluates three thresholding pipelines across three lighting conditions: uniform nominal lighting, uniform flickering brightness (0.45–1.10×), and uneven side-to-side lighting (25% on the left to 115% on the right). The three methods are a fixed threshold of 84 (midpoint between cap ~143 and background ~24), per-image Otsu automatic thresholding, and flat-field correction (dividing each frame by a single blank-reference capture taken under the same lamp) followed by Otsu thresholding. Open `notebook.ipynb` and run all cells; outputs are written to `data/m08.json` and `hinh/`.

### Results

*Simulated images, figure above. Thresholding results for three lighting conditions and three methods.*

Share of caps measured within ±0.10 mm (200 caps per condition):

| Lighting | Fixed threshold 84 | Otsu | Flat-field + Otsu |
|---|---|---|---|
| Normal | 100% | 100% | 100% |
| Varying brightness | 54% | 100% | 100% |
| One side dark | 0% | 31% | 100% |

At half brightness the whole cap falls below the fixed threshold and the image turns black (second row).

Numbers come from [`data/m08.json`](data/m08.json) and apply to this simulation only.
