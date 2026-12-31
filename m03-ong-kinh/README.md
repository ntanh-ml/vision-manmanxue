# EP03 鏡頭與視野｜Lens and field of view

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**薄透鏡模型，沒有畸變。

## 離產品 48 公分，該裝幾公釐的鏡頭？

工廠相機選鏡頭，得同時顧到「看多寬」、「焦距幾公釐」與「光圈與景深」。`notebook.ipynb` 用簡化的薄透鏡模型與程式產生的示意瓶蓋影像，拆成三段來驗證：

- **決定視野，算出焦距**：以感光元件寬 4.97 mm、工作距離 480 mm、目標視野 150 mm（瓶距 150 mm）為例，套用常見手冊近似公式 `焦距 = 感光元件寬 × 工作距離 ÷ 視野`，並與薄透鏡計算對照 `f = 8, 12, 16, 25 mm` 四種常見焦距的視野寬度與單一像素對應尺寸。
- **縮光圈換景深**：固定 16 mm 鏡頭，把瓶子往相機方向偏移 0 到 40 mm，在「已補燈到一樣亮」的條件下，比較 `f/2.8` 與 `f/8` 的理論模糊圈與瓶蓋上緣 10–90% 邊緣寬度（各 20 張平均），並以「模糊不超過 1 像素」為自訂標準計算景深。
- **縮光圈的代價**：計算從 `f/2.8` 縮到 `f/8` 的進光量變化 `(8 / 2.8)²`，並在不補燈的情況下拍攝 100 瓶良品，直接交給 EP01 的瓶蓋檢查規則測試結果。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m03.json`，範例影像寫在 `hinh/`。

先猜猜看：相機不動，只把 16 公釐的鏡頭換成 8 公釐，畫面看到的寬度會變成幾公分？是 7 公分、14 公分，還是 29 公分？

## 結果

![模擬影像：相機不動，四種焦距看到的寬度。](hinh/m03.png)

*模擬影像。相機不動，四種焦距看到的寬度。*

- 焦距 8、12、16、25 mm，視野寬 293.1、193.8、144.1、90.4 mm。所以 16 mm 換成 8 mm，會從約 14 公分變成約 29 公分。
- 模糊不超過 1 像素的範圍（景深）：`f/2.8` 是 16.8 mm，`f/8` 是 48.1 mm。
- 縮到 `f/8` 之後，光只剩約 1/8.2，瓶蓋灰階從 144 掉到 18。不補燈，100 瓶良品全部被誤判；補到一樣亮，0 瓶誤判。

數字取自 [`data/m03.json`](data/m03.json)，只適用於這組模擬。

## English

Selecting an industrial lens balances field of view, focal length, aperture and depth of field. Using a simplified thin-lens model (no distortion) and synthetic bottle-cap images, `notebook.ipynb` runs three experiments: computing focal length for a 4.97 mm sensor at 480 mm working distance with a 150 mm target FOV and comparing the handbook approximation against thin-lens FOV and mm/pixel across `f = 8, 12, 16, 25 mm`; measuring theoretical circle of confusion and 10–90% cap-edge blur over 0–40 mm defocus (20-image mean, equalized illumination) for `f/2.8` vs. `f/8` with a 1-pixel depth-of-field criterion; and evaluating the `(8 / 2.8)²` light drop when closing from `f/2.8` to `f/8` without adding light, testing 100 good bottles with the EP01 cap detector. Open `notebook.ipynb` and run all cells; outputs go to `data/m03.json` and `hinh/`.

### Results

*Simulated images, figure above. Field of view for four focal lengths, camera position unchanged.*

- Focal lengths of 8, 12, 16 and 25 mm see 293.1, 193.8, 144.1 and 90.4 mm, so swapping 16 mm for 8 mm goes from about 14 cm to about 29 cm.
- Depth of field for at most 1 pixel of blur: 16.8 mm at `f/2.8`, 48.1 mm at `f/8`.
- `f/8` passes about 1/8.2 of the light, and the cap's grey level falls from 144 to 18. Without extra light all 100 good bottles were rejected; with the light made up, none were.

Numbers come from [`data/m03.json`](data/m03.json) and apply to this simulation only.
