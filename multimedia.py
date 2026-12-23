
## Denoise

# import cv2
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\denoised_images.jpg'
#
# image = cv2.imread(input_path)
#
# denoised_image = cv2.medianBlur(image, ksize=7)
#
# cv2.imshow('Original Image', image)
# cv2.imshow('Denoised Image', denoised_image)
# cv2.imwrite(output_path, denoised_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()





## Translation

# import cv2
# import numpy as np
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\translation.jpg'
#
# image = cv2.imread(input_path)
#
# rows , cols = image.shape[:2]
#
# t_x = 50
# t_y = 50
#
# translational_matrix = np.float32([[1, 0, t_x], [0, 1, t_y]])
#
# translated_image = cv2.warpAffine(image, translational_matrix, (cols, rows))
#
# cv2.imshow("Original Image", image)
# cv2.imshow("Translated Image", translated_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()





## Rotation

# import cv2
# import imutils
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\rotation.jpg'
#
# image = cv2.imread(input_path)
#
# cv2.imshow('original', image)
# rotated = imutils.rotate(image, 180)
# cv2.imshow('rotated 180', rotated)
# cv2.waitKey(0)
#
# cv2.destroyAllWindows()






## Resize

# import cv2
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\rotation.jpg'
#
# image = cv2.imread(input_path)
#
# (h , w) = image.shape[:2]
#
# new_h = int(h * 0.5)
# new_w = int(w * 0.5)
#
# scaled_image = cv2.resize(image, (new_w, new_h))
#
# cv2.imshow("Original Image", image)
# cv2.imshow("Scaled Image", scaled_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()



## Recoloring
#
# import cv2
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\rotation.jpg'
#
# image = cv2.imread(input_path , cv2.IMREAD_GRAYSCALE)
# h, w = image.shape[:2]
#
# new_image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
# cv2.imwrite(output_path, new_image)
# new_image[: , : , 0] = 0
# new_image[: , : , 1] = 0
#
# bgr_image = cv2.cvtColor(new_image, cv2.COLOR_RGB2BGR)
#
# cv2.imshow("Original Image", image)
# cv2.imshow("Colored Image", bgr_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()





## HSV

# import cv2
#
# import numpy as np
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\HSV.jpg'
#
# image = cv2.imread(input_path)
#
# hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
#
# saturation_channel = hsv_image[:, :, 1]
#
# multiplier = float(input("Enter the multiplier value: "))
#
# saturation_channel = np.clip(multiplier * saturation_channel, 0, 255)
#
# hsv_image[:, :, 1] = saturation_channel
#
# modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)
#
# cv2.imshow("Original Image", image)
# cv2.imshow("Modified Image", hsv_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()




#
# import cv2
#
# import numpy as np
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\HSV.jpg'
#
# image = cv2.imread(input_path)
#
# hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
#
# hue_channel = hsv_image[:, :, 0]
#
# hue = int(input("Enter Hue: "))
#
# hue_channel = np.clip(hue_channel + hue, 0, 255)
#
# modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)
#
# cv2.imshow("Original Image", image)
# cv2.imshow("Modified Image", hsv_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()




#
#
# import numpy as np
# import cv2
#
# image = np.ones((400, 400, 3), dtype = np.uint8)
#
# pt1 = (100, 100)
# pt2 = (200, 200)
# color = (260, 0, 200)
# thickness = 4
#
# pt1_2 = (130, 130)
# pt2_2 = (230,230)
#
#
# pt1_3 = (100, 100)
# pt2_3 = (130, 130)
#
#
# pt1_4 = (200, 200)
# pt2_4 = (230, 230)
#
# pt1_5 = (200, 100)
# pt2_5 = (230, 130)
#
# pt1_6 = (100, 200)
# pt2_6 = (130, 230)
#
#
# cv2.line(image, pt1_3, pt2_3, color , thickness)
# cv2.line(image, pt1_4, pt2_4, color , thickness)
# cv2.line(image, pt1_5, pt2_5, color , thickness)
# cv2.line(image, pt1_6, pt2_6, color , thickness)
#
# cv2.rectangle(image, pt1, pt2, color, thickness)
# cv2.rectangle(image, pt1_2, pt2_2, color, thickness)
#
#
# cv2.imshow('image', image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#





# import numpy as np
# import cv2
#
# image = np.ones((400, 400, 3), dtype = np.uint8)
#
# center_point = (200 , 200)
# radius = 50
#
# cv2.circle(image, center_point, radius, (270, 0, 200), 3)
#
# cv2.imshow('image', image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()




# import cv2
# import numpy as np
#
# img = np.ones((400, 400, 3), dtype=np.uint8)
#
# color = (255, 0, 200)
# thikness = 4
#
# cv2.rectangle(img, (80, 80), (280, 280), color, thikness)
#
# cv2.rectangle(img, (110, 110), (250, 250), color, thikness)
#
#
# cv2.line(img, (80, 80), (110, 110), color, thikness)
# cv2.line(img, (280, 280), (250, 250), color, thikness)
# cv2.line(img, (280, 80), (250, 110), color, thikness)
# cv2.line(img, (80, 280), (110, 250), color, thikness)
#
# cv2.imshow("img", img)
# cv2.waitKey(0)




# import numpy as np
# import cv2
#
# image = np.ones((400, 400, 3), dtype = np.uint8)
#
# center_point = (200 , 200)
# radius = 50
# color = (255, 0, 190)
#
# cv2.ellipse(image, (200,200), (100,50), 0, 0, 360, color, 2)
#
# cv2.imshow('image', image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



# import cv2
# import numpy as np
#
# image = np.ones((400, 400, 3), dtype=np.uint8) * 255
# color = (0, 0, 0)
# thikness = 4
#
# cv2.circle(image, (200, 200), 150, color, thikness)
#
# cv2.circle(image, (140, 150), 20, color, -1)
# cv2.circle(image, (260, 150), 20, color, -1)
#
# cv2.ellipse(image, (200, 230), (80, 50), 0, 0, 180, color, thikness)
#
# cv2.imshow("image", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()





# import cv2
# import numpy as np
#
# image = np.ones((600, 600, 3), dtype=np.uint8) * 255
#
# cv2.circle(image, (300, 200), 100, (255, 200, 180), -1)
#
# cv2.circle(image, (260, 180), 15, (0, 0, 0), -1)
# cv2.circle(image, (340, 180), 15, (0, 0, 0), -1)
#
# cv2.ellipse(image, (300, 230), (50, 30), 0, 0, 180, (0, 0, 0), 4)
#
# cv2.line(image, (240, 110), (260, 60), (0, 0, 0), 8)
# cv2.line(image, (300, 110), (300, 50), (0, 0, 0), 8)
# cv2.line(image, (360, 110), (340, 60), (0, 0, 0), 8)
#
# cv2.rectangle(image, (250, 300), (350, 450), (100, 100, 255), -1)
#
# cv2.line(image, (250, 320), (180, 380), (255, 200, 180), 20)
# cv2.line(image, (350, 320), (420, 380), (255, 200, 180), 20)
#
# cv2.line(image, (280, 450), (260, 550), (60, 60, 60), 20)
# cv2.line(image, (320, 450), (340, 550), (60, 60, 60), 20)
#
# cv2.ellipse(image, (260, 560), (30, 15), 0, 0, 360, (0, 0, 0), -1)
# cv2.ellipse(image, (340, 560), (30, 15), 0, 0, 360, (0, 0, 0), -1)
#
# cv2.imshow("image", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



#
#
# import cv2
# import numpy as np
# from scipy.signal import wiener
#
# input_path = r'D:\Python\images.jfif'
# output_path = r'D:\Python\denoised_images.jpg'
#
# image = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
#
# denoised_image = wiener(image.astype(np.float32), (5 ,5))
#
# denoised_image = np.clip(denoised_image, 0, 255).astype(np.uint8)
#
# cv2.imshow('Original Image', image)
# cv2.imshow('Denoised Image', denoised_image)
#
# cv2.imwrite(output_path, denoised_image)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()








# import cv2

# def RLE_encode(data) :
#     encoded = ""
#     prev_pixel = ""
#     count = 1

#     if len(data) == 0 :
#         return ''

#     for pixel in data :
#         if prev_pixel != pixel :
#             if prev_pixel != "" :
#                 encoded += str(count) + '(' + str(prev_pixel) + ')'
#                 count = 1
#             prev_pixel = pixel
#         else:
#             count += 1

#     encoded += str(count) + '(' + str(prev_pixel) + ')'
#     return encoded


# input_path = r'D:\Python\images.jfif'
# image = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)

# data = image.flatten()

# print(RLE_encode(data))











# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern

# image_path = 'image.jfif'
# image = cv2.imread(image_path , cv2.IMREAD_GRAYSCALE)

# radius = 1
# n_points = 8 * radius

# lbp = local_binary_pattern(image, n_points, radius , method='uniform')

# lbp_hist , _ = np.histogram(lbp.ravel() , bins=np.arange(0 , n_points+3))

# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)

# axes = plt.subplot(1 , 3 , figsize = (12 , 6))

# axes[0].imshow(image , cmap='gray')
# axes[0].set_title('Original Image')
# axes[0].axis('off')

# axes[1].imshow(lbp , cmap='gray')
# axes[1].set_title('LBP Image')
# axes[1].axis('off')

# axes[2].bar(np.arange(n_points) , lbp_hist , color = 'blue')
# axes[2].set_title('LBP Histogram')
# axes[2].set_xlabel('LBP Prototype')
# axes[2].set_ylabel('% of Pixels')
# plt.show()





###########################################
### Packages installation ###
###########################################
# .\.venv\Scripts\Activate.ps1
# python -m pip install opencv-python numpy matplotlib scikit-image scipy imutils
###########################################
