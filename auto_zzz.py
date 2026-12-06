import os
import time
import random
import subprocess
import pyautogui

pyautogui.FAILSAFE = True

# 遊戲或啟動器路徑（請改成你電腦上的實際路徑）
GAME_PATH = r"C:\Program Files (x86)\Steam\steamapps\common\Zenless Zone Zero\games\ZenlessZoneZero Game\ZenlessZoneZero.exe"


def random_sleep(min_sec, max_sec):
    """隨機等待一段時間"""
    delay = random.uniform(min_sec, max_sec)
    time.sleep(delay)


def human_click(x, y):
    """模擬真人的滑鼠移動與按壓點擊"""
    # 以加減速曲線移動滑鼠，避免游標瞬間瞬移
    move_duration = random.uniform(0.25, 0.65)
    pyautogui.moveTo(x, y, duration=move_duration, tween=pyautogui.easeOutQuad)

    # 移到定位後稍微停頓再按下去
    random_sleep(0.08, 0.25)

    # 模擬真實滑鼠左鍵按下與放開的時間差（約 60~150 毫秒）
    pyautogui.mouseDown()
    random_sleep(0.06, 0.15)
    pyautogui.mouseUp()


def wait_and_click(image_path, timeout=120, confidence=0.8):
    """在指定時間內尋找圖片，找到後在按鈕內部隨機偏移點擊"""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            box = pyautogui.locateOnScreen(image_path, confidence=confidence)
            if box:
                # 看到畫面後的真人反應延遲
                random_sleep(0.5, 1.3)

                # 在圖片範圍的中央 50% 區域內取隨機點（用三角分布讓落點自然集中在中心附近，又不會點到邊緣外）
                target_x = int(box.left + box.width * random.triangular(0.25, 0.75, 0.5))
                target_y = int(box.top + box.height * random.triangular(0.25, 0.75, 0.5))

                human_click(target_x, target_y)
                print(f"已點擊: {image_path} -> ({target_x}, {target_y})")
                return True
        except pyautogui.ImageNotFoundException:
            pass

        # 每次重新偵測畫面的間隔也隨機化
        random_sleep(1.5, 3.2)

    print(f"逾時未找到: {image_path}")
    return False


def main():
    # 0. 開場隨機延遲（0～5 分鐘），避免每天排程都在「整點零秒」準時登入
    # 測試時可先把下面這兩行加上 # 註解掉，確認沒問題再開回來
    #startup_delay = random.randint(0, 60)
    #print(f"等待隨機開場延遲 {startup_delay} 秒...")
    #time.sleep(startup_delay)

    # 1. 啟動遊戲啟動器
    print("正在啟動 HoYoPlay...")
    os.startfile(GAME_PATH)
    random_sleep(14.5, 20.0)

    # 2. 點擊啟動器的「開始遊戲」
    if not wait_and_click("images/enter_game.png", timeout=60):
        return
    print("登入完成，等待遊戲載入中...")
    random_sleep(10.0, 12.0)
    # 3. 等待遊戲載入，點擊進入遊戲
    if not wait_and_click("images/enter_game.png", timeout=180):
        return
    print("已進入遊戲，等待小月卡領取畫面...")
    
    # 4. 等待進入主畫面並領取小月卡
    if wait_and_click("images/monthly_card.png", timeout=120):
        random_sleep(2.5, 4.5)

        # 點擊附近稍微偏移的空白處，關掉「獲得菲林」提示
        cur_x, cur_y = pyautogui.position()
        human_click(cur_x + random.randint(-40, 40), cur_y + random.randint(-30, 30))

        # 領完稍微停留幾秒再關遊戲，比較自然
        random_sleep(4.0, 9.0)
        print("小月卡領取完成！")

    # 5. 關閉遊戲程序
    subprocess.run(["taskkill", "/f", "/im", "ZenlessZoneZero.exe"], shell=True)
    print("已關閉遊戲。")


if __name__ == "__main__":
    main()