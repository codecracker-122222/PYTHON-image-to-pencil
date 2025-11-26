import cv2
import numpy as np

img = cv2.imread("krishna.jpg")

# convert to gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# invert image
inverted = 255 - gray

# blur
blur = cv2.GaussianBlur(inverted, (21, 21), sigmaX=0, sigmaY=0)

# blend
sketch = cv2.divide(gray, 255 - blur, scale=256)

cv2.imwrite("krishna-sketch.png", sketch)

