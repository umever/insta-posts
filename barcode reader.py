import numpy as np
from pyzbar import pyzbar
import cv2

# load the input image
image = cv2.imread("barcode.jpg",0)
#Resize
image=cv2.resize(image,(400,400))
kernel = np.array([[0, -1, 0],
                   [-1, 5,-1],
                   [0, -1, 0]])
image_sharp = cv2.filter2D(src=image, ddepth=-1, kernel=kernel)
#Binary Threshold
ret, binthresh_image = cv2.threshold(image_sharp, 100, 255, cv2.THRESH_BINARY)
cv2.imshow('Sharpened', image_sharp)
cv2.imshow('Binary Threshold', binthresh_image)
cv2.imshow("Raw", image)

# find the barcodes in the image and decode each of the barcodes
barcodes = pyzbar.decode(image)
# loop over the detected barcodes
for barcode in barcodes:
	(x, y, w, h) = barcode.rect
	cv2.rectangle(image_sharp, (x, y), (x + w, y + h), (0, 0, 255), 2)
	barcodeData = barcode.data.decode("utf-8")
	barcodeType = barcode.type
	# draw the barcode data and barcode type on the image
	text = "{} ({})".format(barcodeData, barcodeType)
	cv2.putText(image_sharp, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
		0.5, (0, 0, 255), 2)

	# print the barcode type and data to the terminal
	print("[INFO] Found {} barcode: {}".format(barcodeType, barcodeData))


# show the output image
cv2.imshow("Detected", image_sharp)

cv2.waitKey(0)
