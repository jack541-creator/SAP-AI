import pyautogui as gui
import keyboard
import time

while True:
	if keyboard.is_pressed('space'):
		print(gui.position())
		time.sleep(0.1)
	if keyboard.is_pressed('esc'):
		break