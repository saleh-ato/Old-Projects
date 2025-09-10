import cv2
import numpy as np

''' برنامه زیر کانالهای 
RGB اصلی
Purple, Cyan, Yellow فرعی را تولید میکند
 '''

rgb_image = cv2.imread('a.jpg')
dimensions = rgb_image.shape
print(dimensions)
print("width:\t",dimensions[1],"\nheight:\t", dimensions[0],"\nchannels: ", dimensions[2])
green_image = rgb_image.copy() #گرفتن کپی از عکس
green_image[:,:,0] = 0 #حذف کانال آبی
green_image[:,:,2] = 0 #حذف کانال قرمز
red_image = rgb_image.copy()
red_image[:,:,0] = 0 #حذف کانال آبی
red_image[:,:,1] = 0 #حذف کانال سبز
blue_image = rgb_image.copy()
blue_image[:,:,2] = 0 #حذف کانال قرمز
blue_image[:,:,1] = 0 #حذف کانال سبز
cyan_image = rgb_image.copy()
cyan_image[:,:,2] = 0 # حذف کانال قرمز
yellow_image = rgb_image.copy()
yellow_image[:,:,0] = 0 # حذف کانال آبی
purple_image = rgb_image.copy()
purple_image[:,:,1] = 0 # حذف کانال سبز
# نمایش تصاویر
cv2.imshow('R-RGB', red_image)
cv2.imshow('G-RGB', green_image)
cv2.imshow('B-RGB', blue_image)
cv2.imshow('C-RGB', cyan_image)
cv2.imshow('Y-RGB', yellow_image)
cv2.imshow('P-RGB', purple_image)
cv2.imwrite(r'wr/red.jpg', red_image)
cv2.imwrite(r'wr/blue.jpg', blue_image)
cv2.imwrite(r'wr/green.jpg', green_image)
cv2.imwrite(r'wr/cyan.jpg', cyan_image)
cv2.imwrite(r'wr/yellow.jpg', yellow_image)
cv2.imwrite(r'wr/purple.jpg', purple_image)
cv2.waitKey(10000) # تایم اوت 10 ثانیه ای برای مشاهده
cv2.destroyAllWindows()
