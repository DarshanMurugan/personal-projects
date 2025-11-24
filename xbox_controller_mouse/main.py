from inputs import get_gamepad
import pyautogui

joy_x = 0
joy_y = 0
while True:
    events = get_gamepad()


    for event in events:
        print(event.code)
        if event.code.startswith('ABS_X'):
            joy_x = event.state

            pyautogui.moveRel(joy_x/100, 0, duration=0)
        if event.code.startswith('ABS_Y'):
            joy_y = event.state
            pyautogui.moveRel(0, -1*(joy_y / 100), duration=0)

        if event.code == 'BTN_WEST' and event.state == 1:
            pyautogui.click()
        if event.code == 'BTN_EAST' and event.state == 1:
            pyautogui.press('right')

        if event.code == 'BTN_SOUTH' and event.state == 1:
            pyautogui.press('left')

        if event.code == 'BTN_TR' and event.state == 1:
            pyautogui.scroll(-550)
        if event.code == 'BTN_TL' and event.state == 1:
            pyautogui.scroll(550)

        if event.code == 'ABS_HATOY' and event.state == 1:
            pyautogui.press('f3')
        if event.code == 'ABS_HATOX' and event.state == 1:
            pyautogui.press('f2')