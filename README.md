# ZZZ_script

Python 腳本，直接啟動《絕區零》遊戲執行檔，並嘗試領取每日小月卡獎勵；不需透過 HoYoPlay 或其他啟動器。

## 使用前準備

- 僅支援 Windows：程式使用 `os.startfile` 和 `taskkill`。
- 安裝 Python 3，並在終端機執行：

  ```bash
  python -m pip install pyautogui opencv-python
  ```

- 在專案根目錄建立 `images` 資料夾，放入下列按鈕截圖；圖片需與遊戲畫面相符：

  ```text
  images/enter_game.png
  images/monthly_card.png
  ```

- 開啟 `auto_zzz.py`，將 `GAME_PATH` 設為電腦上《絕區零》遊戲執行檔（例如 `ZenlessZoneZero.exe`）的完整路徑，不是啟動器路徑。
- 執行時請保持遊戲畫面可見，並盡量使用製作截圖時相同的解析度、縮放比例及畫面語言，讓圖片辨識較可靠。

## 執行方式

在專案根目錄開啟終端機並執行：

```bash
python auto_zzz.py
```

## 程式執行步驟

1. 直接啟動 `GAME_PATH` 指定的遊戲執行檔，等待約 15–20 秒。
2. 尋找 `images/enter_game.png`，找到後點擊遊戲畫面上的對應按鈕；最多等待 60 秒。
3. 等待遊戲載入約 10–12 秒，再尋找同一張 `enter_game.png` 並點擊；最多等待 180 秒。
4. 尋找 `images/monthly_card.png` 並點擊領取；最多等待 120 秒。若找到，稍候後會點擊提示附近以關閉獎勵提示。
5. 使用 `taskkill` 強制關閉 `ZenlessZoneZero.exe`。

圖片辨識會持續輪詢，點擊位置會在辨識到的按鈕範圍內隨機選取。若找不到圖片，終端機會顯示逾時訊息；前兩個進入遊戲步驟逾時時程式會直接結束。請先手動確認截圖及路徑正確，並留意執行期間的滑鼠操作。移動滑鼠到螢幕左上角可觸發 PyAutoGUI 的 failsafe 中止機制。
