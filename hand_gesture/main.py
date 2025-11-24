import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import pyautogui
import cv2
cam  = cv2.VideoCapture(0)
h_mesh = mp.solutions.hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5, min_tracking_confidence=0.5)
screen_w, screen_h = pyautogui.size()
def thums_up(h_landmark):
    thumb_tip = h_landmark.landmark[4]
    index_tip = h_landmark.landmark[8]
    if thumb_tip.y < index_tip.y:
        return True
    else:
        return False


while True:
    _,frame = cam.read()
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    output = h_mesh.process(rgb_frame)
    landmark_points = output.multi_hand_landmarks
    frame_h, frame_w, _ = frame.shape


    if landmark_points:
        landmarks = landmark_points[0].landmark
        for id, landmark in enumerate(landmarks):
            x = int(landmark.x*frame_w)
            y = int(landmark.y*frame_h)
            cv2.circle(frame,(x,y),3,(0,255,0))
            if id == 8:
                screen_x = screen_w / frame_w * x
                screen_y = screen_h / frame_h * y
                pyautogui.moveTo(screen_x, screen_y)

        tp = [landmarks[8],landmarks[12]]

        for landmark in tp:
            x1 = int(landmark.x * frame_w)
            y1 = int(landmark.y * frame_h)
            cv2.circle(frame, (x1, y1), 3, (0, 255, 255))

            print(tp[0].y)



    cv2.imshow('gesture-control',frame)
    cv2.waitKey(1)