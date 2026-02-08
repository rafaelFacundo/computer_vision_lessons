import cv2

videoCapture = cv2.VideoCapture("vardy.mp4");
videoFps = videoCapture.get(cv2.CAP_PROP_FPS);
size = (
    int(videoCapture.get(cv2.CAP_PROP_FRAME_WIDTH)),
    int(videoCapture.get(cv2.CAP_PROP_FRAME_HEIGHT))
)

videoWriter = cv2.VideoWriter(
    "outputVideo.avi", 
    cv2.VideoWriter_fourcc('I','4','2','0'),
    videoFps,
    size
)

sucess, frame = videoCapture.read();
while sucess:
    videoWriter.write(frame)
    sucess, frame = videoCapture.read();