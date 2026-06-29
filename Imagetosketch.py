import cv2
# Reading the image
img = cv2.imread("C:/Users/Umesh/Downloads/alexandra.jpg")
# Show Original Image
img=cv2.resize(img,(540,720))
cv2.imshow("Original",img)
# Creating Pencil Sketch Effect
sk_gray, sk_color = cv2.pencilSketch(img, sigma_s=50, sigma_r=0.06, shade_factor=0.05)
cv2.imshow("bw_sketch",sk_gray)
cv2.imwrite("bw_sketch.jpg",sk_gray) #Saving Image Locally
cv2.imshow("colored_sketch",sk_color)
cv2.imwrite("colored_sketch.jpg",sk_color) #Saving Image Locally
cv2.waitKey(0)
cv2.destroyAllWindows()

