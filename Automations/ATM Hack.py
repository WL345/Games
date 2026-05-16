import pyautogui as auto
import time as t 

print("3 seconds")
t.sleep(3)

while True:
    if auto.screenshot(region=(auto.position()[0], auto.position()[1], 1, 1)).getpixel((0, 0)) != (0, 0, 0):
        auto.click()
        print("Clicked!", end=" ", flush=True)
        for i in range(3, 0, -1):
            print(f"{i}...", end=" ", flush=True)
            t.sleep(1)
        print()