# Python Screen Recorder

https://github.com/user-attachments/assets/d271d825-1c38-47cd-9350-feb0f8f92797

## Description
Python Screen Recorder is a simple desktop screen recording application built with Python. It continuously captures screenshots of the user's screen and combines them into a video file using OpenCV. This project demonstrates how multiple Python libraries can work together to perform real-time screen capture and video processing.
I created this project to learn more about computer vision and automation with Python. Instead of using external screen recording software, I wanted to understand how a screen recorder works by building one from scratch.
## Features
- Records the entire screen in real time.
- Saves the recording as an AVI video file.
- Displays a live preview while recording.
- Uses a configurable frame rate (60 FPS by default).
- Stops recording by pressing the **Q** key.
## Required Libraries

This project uses three external Python libraries:

- **PyAutoGUI** – Captures screenshots of the screen.
- **NumPy** – Converts screenshots into arrays for processing.
- **OpenCV** – Handles video creation, image conversion, and frame processing.

Install the required libraries using:
```bash
pip install numpy pyautogui opencv-python
```

## How It Works

1. The program defines the screen resolution and video settings.
2. OpenCV creates a `VideoWriter` object that will save the recording as an AVI file.
3. PyAutoGUI captures screenshots continuously.
4. Each screenshot is converted into a NumPy array.
5. OpenCV converts the image from RGB format to BGR format.
6. Each processed frame is written into the output video file.
7. A live preview window displays the recording while it is being captured.
8. Pressing the **Q** key stops the recording.
9. The video file is saved automatically, and all windows are closed.
## Technologies Used
- Python
- PyAutoGUI
- NumPy
- OpenCV
## Future Improvements
Some features I would like to add include:
- Audio recording.
- Recording only a selected area of the screen.
- Pause and resume functionality.
- Saving recordings in MP4 format.
- Custom output filenames.
- A graphical user interface(GUI).

see ya
