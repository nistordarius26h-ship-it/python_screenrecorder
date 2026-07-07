import pyautogui
import cv2
import numpy as np

resolution = (1920, 1080)
codec = cv2.VideoWriter_fourcc(*"XVID")

filename = "Recording.avi" # name of the output file
fps = 60.0 # frame rate
out = cv2.VideoWriter(filename, codec, fps, resolution) # creating a VideoWriter object
cv2.namedWindow("Live", cv2.WINDOW_NORMAL) # create an Empty window
cv2.resizeWindow("Live", 480, 270) # resize this window

while True:
    img = pyautogui.screenshot() # take screenshot
    frame = np.array(img) # convert the image into a numpy array
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) # convert it from BGR(Blue, Green, Red) to RGB
    out.write(frame) # Write it to the output file
    cv2.imshow('Live', frame) # display the recording screen
    if cv2.waitKey(1) == ord('q'): # stop recording when we press 'q'
        break

# release the video writer and destroy all windows
out.release()
cv2.destroyAllWindows()