## UNFINISHED / DEPRECATED ##


import pyautogui as auto
import time as t

t.sleep(1)
print("3 seconds")
t.sleep(3)


while True:
    try:
        if auto.screenshot(region=(auto.position()[0], auto.position()[1], 1, 1)).getpixel((0, 0)) != (136, 212, 21):
            auto.click()
            
            print("Clicked!", end=" ", flush=True)
            for i in range(3, 0, -1):
                print(f"{i}...", end=" ", flush=True)
                t.sleep(1)
            print()        
    except KeyboardInterrupt:
        break


for i in range(2):
    try:
        nums = list(input("\nEnter 6 numbers: "))
    except KeyboardInterrupt:
        break
    auto.moveTo(100, 100)
    auto.click()
    t.sleep(1)


    for i in nums:
        if i == "1":
            auto.moveTo(718, 766)
            auto.click()
            t.sleep(.4)
        if i == "2":
            auto.moveTo(816, 766)
            auto.click()
            t.sleep(.4)
        if i == "3":
            auto.moveTo(908, 766)
            auto.click()
            t.sleep(.4)
        if i == "4":
            auto.moveTo(1007, 766)
            auto.click()
            t.sleep(.4)
        if i == "5":
            auto.moveTo(1100, 766)
            auto.click()
            t.sleep(.4)
        if i == "6":
            auto.moveTo(1196, 766)
            auto.click()
            t.sleep(.4)

