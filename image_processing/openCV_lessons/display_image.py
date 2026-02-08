import cv2
import numpy as np

image = cv2.imread("puck.jpg");
cv2.imshow("image", image);
cv2.waitKey();
cv2.destroyAllWindows();