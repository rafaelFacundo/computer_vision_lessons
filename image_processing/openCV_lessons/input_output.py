import numpy
import cv2
import os

image = numpy.zeros((5,3), dtype=numpy.uint8);
#print(image.shape)

img2 = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR);
#print(img2.shape)

"""
    we can read and save the image with another format

    in the method imread we can specify the read mode
    there are a lot of modes like color, gray scale, etc
"""

puck = cv2.imread("puck.jpg");
#cv2.imwrite("puck.png", puck)
print(puck[150][120][0])

"""
    so we can read a colored image in grayscale and save
    it
"""
#puck = cv2.imread("puck.jpg", cv2.IMREAD_GRAYSCALE);
#cv2.imwrite("puck_grayscale.png", puck);

"""
    since a image is basically a 3D array or a 2D array
    in case of gray scale images, we can generate a
    1D array containing random bytes into a image
    just by changing its shape 
"""

ramdomBytesArray = bytearray(os.urandom(120000));
numpyArray = numpy.array(ramdomBytesArray);
bgrImage = numpyArray.reshape(100, 400, 3);
#cv2.imwrite("random_bgr_image.png", bgrImage);

"""
    we can use the imset method to modify the value of 
    a particular channel in a particular pixel
"""
puck.itemset((150, 120, 2), 255)
cv2.imwrite("puck_blue_channel_changed.png", puck);

"""
    we can also work with numpy and modify a range of 
    values in our image, we can for example modify 
    all the values of the G(gree) channel to zero
    with this code
"""
puck[:,:,1] = 0;
cv2.imwrite("puck_zero_green_channel_changed.png", puck);
