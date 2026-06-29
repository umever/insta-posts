import cv2
# Reading the image
img = cv2.imread("C:/Users/Umesh/Downloads/922416-kedarnath-temple.webp")
# Show Original Image
cv2.imshow("Original",img)
# Creating  Oilpainting effect
res = cv2.xphoto.oilPainting(img, 7, 1)
resized=cv2.resize(res,(970,545))
cv2.imshow("Oilpainted",resized)
cv2.imwrite("Oilpainted.jpg",resized) #Saving Image Locally
# Creating Water Colouring Effect
res = cv2.stylization(img, sigma_s=60, sigma_r=0.6)
resized=cv2.resize(res,(970,545))
cv2.imshow("Water Coloured",resized)
cv2.imwrite("Water Coloured.jpg",resized) #Saving Image Locally
cv2.waitKey(0) # waitKey(0) will display the window infinitely until any keypress
cv2.destroyAllWindows() # Destroy all active windows