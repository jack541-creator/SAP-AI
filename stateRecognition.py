import pyautogui as gui
import os
import cv2
import numpy as np

petOffset = 102

cropBoxesBase = {
	"team": {
		"pet": [230, 245, 320, 320],
		"att": [235, 335, 265, 375],
		"hp": [280, 335, 315, 370],
		"xp": [210, 180, 280, 240]
	},
	"store": {
		"pet": (),
		"att": (),
		"hp": (),
	},
	"food": {
		"food": (),
		"price": ()
	}
}

screenshot = gui.screenshot()
im_cv2 = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

for i in range(5):
	print(i)
	for key in cropBoxesBase["team"].keys():
		box = cropBoxesBase["team"][key]
		box[0] = box[0] + (i * petOffset)
		box[2] = box[2] + (i * petOffset)

		cv2.rectangle(im_cv2, (box[0], box[1]), (box[2], box[3]), (0,255,0), 1)
		


cv2.imshow("screenshot", im_cv2)
cv2.waitKey(0)