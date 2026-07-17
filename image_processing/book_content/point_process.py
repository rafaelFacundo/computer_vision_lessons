""" import cv2

image = cv2.imread("../openCV_lessons/handling_files/puck.jpg");
imageWidth = image.shape[1];
imageHeight = image.shape[0];
print(imageWidth, imageHeight)

def function(value):
    return 1.2 * value + 10

for y in range(imageHeight):
    for x in range(imageWidth):
        #blue = image[y][x][0]
        image[y][x][0] = function(image[y][x][0])
        #green = image[y][x][1]
        image[y][x][1] = function(image[y][x][1])
        #red = image[y][x][2]
        image[y][x][2] = function(image[y][x][2])
        #print("a cor é ", blue + green + red)

cv2.imwrite("teste.jpg", image); """

import cv2

def readImage(path):
    return cv2.imread(path)

def writeImage(path, image):
    return cv2.imwrite(path, image)

def applyPointProcess(process, image):
    imageWidth = image.shape[1]
    imageHeight = image.shape[0]
    for y in range(imageHeight):
        for x in range(imageWidth):
            #blue = image[y][x][0]
            image[y][x][0] = process(image[y][x][0])
            #green = image[y][x][1]
            image[y][x][1] = process(image[y][x][1])
            #red = image[y][x][2]
            image[y][x][2] = process(image[y][x][2])
            #print("a cor é ", blue + green + red)


# POINT OPERATORS

"""
    This is the simplest kind of imagem processing transform
    where each pixel value depends only on the corresponding
    pixel value (with potential parameters)

    examples
        brightness
        contrast adjusment
        color correction and transformations

    also known was point processes
"""

#PIXEL TRANSFORM

"""
    a general image processing operator is a function that takes
    one or more images as input and produce an output image
    in the continuous domain this can be denoted as

    g(x) = h(f(x))
    or
    g(x) = h(f0(x)....fn(x))

    for a discrete sampled image, the domain consists of a finit
    number of pixel denoted as x = (i,j), so in this way the function
    g becomes
    g(i,j) = h(f(i,j))

    two commonly used operation are multiplication by a constant and
    addition

    g(x) = af(x) + b

    a and b are usually called the gain and the bias parameters

    sometimes are said these parameters control contrast and brightness
    respectively
    they can also be spatially varying
 
    g(x) = a(x)f(x) + b(x)

    multiplicative gain is a linear operation

    dyadic(two-input) operator is a blend linear operator
    
    g(x) = (1 - p)f0(x) + pf1(x)

    by varing p from 0 to 1 this operator can be used to perform a
    dissolve between two images, like the animation and effects used in
    slide presentations or movies

    One highly used non-linear transform that is often applied to images before further pro-
    cessing is gamma correction
    used to remove the non-linear mapping between input
    radiance and quantized pixel values
    To invert the gamma mapping applied
    by the sensor, we can use

    g(x) = [f(x)]^(1/gama)

"""

def brightnessAdjustment(value):
    def func(pixel):
        result = pixel + value
        return result if result <= 255 else 255
    return func

def contrastAdjustment(value):
    def func(pixel):
        result = pixel * value
        return result if result <= 255 else 255
    return func

def contrastAndBrightnessAdjustment(valueContrast, valueBrightness):
    def func(pixel):
        result = pixel * valueContrast + valueBrightness
        if result > 0:
            if result > 255:
                return 255
            else:
                return result
        else:
            return 0
    return func
    

imageTest = readImage("./nbatest.png")
applyPointProcess(contrastAndBrightnessAdjustment(2, -90), imageTest)
writeImage("./nbaTestResultContrastAndBright.png",imageTest)


#COLOR TRANSFORM

"""
    sometimes we can think of making some color transformation like 
    increase the brightness as just add some constant value to the three 
    color channels, but sometimes we can not achive our desire result just by 
    making this process, for the brightness a better approach is to change the
    color domain to YHS, change the Y component(brightness) and then go back 
    to rgb, or in color balancing we can map to XYZ color space 
    change the white point and then go back to rgb
"""

#COMPOSITING AND MATTING

"""  
    the process of extract an object of an image is called
    matting and the process of put an image inside another
    without visible artifacts is called compositing

    the intermediate representation used for the foreground in these two images
    are called alpha-matted color image

    basically instead of just have 3 channels, rgb, it also has a fourth channel
    called the alpha channel α that describes the opacity or fractional coverage
    at each pixel (opacity is the opposite of transparency)

    c = (1 - α)B + αF

    this operator attenuates the influence of the background of the image B
    with the value (1 - α) and adds the color values corresponding to the foreground
    of the image F

    it is convenient to represent the foreground colors in pre-multiplied
    form, i.e., to store (and manipulate) the αF values directly. the
    pre-multiplied RGBA representation is preferred for several reasons, including the ability
    to blur or resample (e.g., rotate) alpha-matted images without any additional complications


"""

#HISTOGRAM EQUALIZATION

"""
    While the brightness and gain controls described in Section 3.1.1 can improve the appearance
    of an image, how can we automatically determine their best values? One approach might
    be to look at the darkest and brightest pixel values in an image and map them to pure black
    and pure white. Another approach might be to find the average value in the image, push it
    towards middle gray, and expand the range so that it more closely fills the displayable values

    How can we visualize the set of lightness values in an image to test some of these heuris-
    tics? The answer is to plot the histogram of the individual color channels and luminance
    values

    we can make a histogram equalization to for example darken some values that are too light and
    brighten some values that are too dark, in this way, we kinda stabilize the color
    to do this we can make a histogram equalization
    that is -> to find an intensity mapping function f(i) such that resulting histogram is flat
    the way we can use to do it is the same the people use to generate random samples from a probability
    density function which is first compute the cumulative distribution function

    we integrate the distribution h(I) to obtain the cumulative distribution c(I)

    c(I) = 1/N * sum(from i=0 to I) h(i) = c(I - 1) + 1/N*h(I)

    N is the number of pixels

    adaptive histogram equalization (AHE)  

"""