import cv2
import mediapipe as mp
import math
import numpy as np
from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Webcam
cap = cv2.VideoCapture(0)

# MediaPipe
mpHands = mp.solutions.hands
hands = mpHands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mpDraw = mp.solutions.drawing_utils

# Volume
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_,
    CLSCTX_ALL,
    None
)

volume = cast(interface, POINTER(IAudioEndpointVolume))
volMin, volMax, _ = volume.GetVolumeRange()

while True:
    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mpDraw.draw_landmarks(
                img,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            h, w, c = img.shape

            lmList = []

            for id, lm in enumerate(handLms.landmark):
                cx = int(lm.x * w)
                cy = int(lm.y * h)
                lmList.append((cx, cy))

            if len(lmList) >= 9:

                x1, y1 = lmList[4]
                x2, y2 = lmList[8]

                cv2.circle(img, (x1, y1), 12, (255, 0, 255), cv2.FILLED)
                cv2.circle(img, (x2, y2), 12, (255, 0, 255), cv2.FILLED)

                cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

                length = math.hypot(x2 - x1, y2 - y1)

                vol = np.interp(length, [20, 220], [volMin, volMax])
                volume.SetMasterVolumeLevel(vol, None)

                volBar = np.interp(length, [20, 220], [400, 150])
                volPer = np.interp(length, [20, 220], [0, 100])

                cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
                cv2.rectangle(img, (50, int(volBar)), (85, 400), (0, 255, 0), cv2.FILLED)

                cv2.putText(
                    img,
                    f'{int(volPer)}%',
                    (30, 440),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 0, 0),
                    3
                )

    cv2.imshow("Hand Gesture Volume Controller", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()