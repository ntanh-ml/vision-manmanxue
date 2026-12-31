# EP02 像素與灰階｜Pixels and grayscale

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**

## 電腦看一張照片，看到的是什麼？

在電腦眼裡，一張影像是一整片數字。`notebook.ipynb` 用程式產生示意瓶蓋影像，分三段拆解像素、灰階與彩色：

- **數一數一張影像有幾個數字**：比較 1957 年 Russell Kirsch 掃描的第一張數位影像（176 × 176）與本系列示意相機（1440 × 1080 灰階與三通道彩色）。
- **像素與灰階層次**：切出瓶蓋邊緣 16 × 12 格的實際數字，並把同一張瓶蓋影像從 256 階一路降成 16 階、4 階、2 階。
- **灰階丟掉了什麼**：刻意挑選一組紅色 `(200, 40, 40)` 與綠色 `(40, 118, 60)` 瓶蓋，轉灰階（`0.299 R + 0.587 G + 0.114 B`）取整數後變成同一個灰階值；再把燈光亮度在 0.5 到 1.0 之間隨機變動，用 200 個瓶蓋定灰階門檻、在另外 200 個新瓶蓋上一次測試，比較「看灰階」與「比 `R > G`」的分色結果。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m02.json`，範例影像寫在 `hinh/`。

先猜猜看：本系列示意相機拍出來的一張灰階照片，總共有幾個數字？是 15 萬、155 萬多，還是 1550 萬？

## 結果

![模擬影像：同一張瓶蓋影像，從 256 階降到 2 階。](hinh/m02.png)

*模擬影像。同一張瓶蓋影像，從 256 階降到 2 階。*

- 1440 × 1080 的灰階影像有 1,555,200 個數字，也就是猜猜看的 155 萬多；1957 年那張 176 × 176 只有 30,976 個。彩色再乘以 3，是 4,665,600 個。
- 挑出來的紅色和綠色瓶蓋，轉成灰階都是 88，看灰階分不出來。
- 燈光忽明忽暗時，200 個新瓶蓋只看灰階分對 47.5%，改比 `R > G` 分對 100%。

數字取自 [`data/m02.json`](data/m02.json)，只適用於這組模擬。

## English

To a computer, an image is a grid of numbers. `notebook.ipynb` generates synthetic bottle-cap images and walks through three checks: counting the numbers in a 176 × 176 scan (Kirsch 1957) vs. our 1440 × 1080 grayscale and RGB frames; inspecting a 16 × 12 pixel patch across the cap edge and quantizing the same image from 256 levels down to 16, 4 and 2; and pairing a deliberately chosen red `(200, 40, 40)` and green `(40, 118, 60)` cap that map to the same 8-bit grayscale value (`0.299 R + 0.587 G + 0.114 B`), then comparing grayscale thresholding against `R > G` on 200 unseen caps under varying lighting (0.5–1.0). Open `notebook.ipynb` and run all cells; outputs go to `data/m02.json` and `hinh/`.

### Results

*Simulated images, figure above. The same cap image, reduced from 256 grey levels to 2.*

- A 1440 × 1080 greyscale image holds 1,555,200 numbers; the 1957 scan (176 × 176) held 30,976. Three colour channels make it 4,665,600.
- The chosen red and green caps both turn into grey level 88, so greyscale cannot tell them apart.
- With varying light, greyscale sorted 47.5% of 200 new caps correctly; comparing `R > G` sorted 100%.

Numbers come from [`data/m02.json`](data/m02.json) and apply to this simulation only.
