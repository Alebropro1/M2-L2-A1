import cv2
import matplotlib.pyplot as plt

#Convert BGR to RGB
image = cv2.imread("Sukuna Wallpaper.png")
imagergb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(imagergb)
plt.show()

#Convert BGR to Grayscale
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(image, cmap='gray')
plt.title("Grayscale Image")
plt.show()

#Cropping the image
croppedimage = image[100:300, 200:400]
croppedrgb = cv2.cvtColor(croppedimage, cv2.COLOR_BGR2RGB)
plt.imshow(croppedrgb)
plt.title("Cropped Image")
plt.show()
