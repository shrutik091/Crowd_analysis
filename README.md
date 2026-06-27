## AI Crowd Monitoring System

---

### Overview
This project is a lightweight, real-time crowd monitoring script built with Python and OpenCV. It uses a webcam feed and a Haar Cascade classifier to detect faces, maintain a live count of people in the frame, and track the video's Frames Per Second (FPS). If the number of people exceeds a predefined limit, the system triggers an alert and automatically captures a snapshot of the crowd.

### Features
* **Real-Time Face Detection:** Utilizes OpenCV's `haarcascade_frontalface_default.xml` to quickly identify faces in a live video stream.
* **Live People Counting:** Displays the current number of detected individuals directly on the video feed.
* **Automated Crowd Alerts:** Triggers an on-screen visual alert when the crowd size reaches a customizable threshold (default is 5 people).
* **Auto-Snapshot:** Automatically saves a `.jpg` image of the frame locally whenever the crowd threshold is breached.
* **Performance Tracking:** Includes a live FPS counter to monitor system performance.
* **Fail-safes:** Automatically attempts to switch camera indexes if the primary webcam is unavailable.

### Prerequisites
To run this script, you will need Python installed on your machine along with the OpenCV library. 

Install the required library using pip:
`pip install opencv-python`

**Important Note:** Ensure that the `haarcascade_frontalface_default.xml` file is located in the exact same directory as `main.py`. You can download this file directly from the official [OpenCV GitHub repository](https://github.com/opencv/opencv/tree/master/data/haarcascades).

### Usage
1. Clone this repository to your local machine.
2. Navigate to the project folder in your terminal.
3. Run the script:
   `python main.py`
4. A window will open displaying your webcam feed with detection bounding boxes and analytics. 
5. Press the **'Q'** key on your keyboard to safely exit the application and release the webcam.

### Configuration
You can easily tweak the script by adjusting the variables in `main.py`:
* **CROWD_THRESHOLD:** Change this integer to increase or decrease the number of people required to trigger an alert and snapshot.
* **Camera Index:** If you are using an external webcam, you may need to change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` or another index.
