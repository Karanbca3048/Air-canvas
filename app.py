import cv2
import numpy as np
from hand_tracking import HandTracker

cap = cv2.VideoCapture(0)

tracker = HandTracker()

canvas = np.zeros((480, 640, 3), dtype=np.uint8)

xp, yp = 0, 0

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    frame = tracker.find_hands(frame)

    lm_list = tracker.find_position(frame)

    if len(lm_list) >= 21:

        fingers = tracker.fingers_up(lm_list)

        cv2.putText(
            frame,
            str(fingers),
            (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Clear canvas when all fingers are up
        if fingers == [1, 1, 1, 1, 1]:
            canvas = np.zeros((480, 640, 3), dtype=np.uint8)
            cv2.putText(
                frame,
                "Canvas Cleared!",
                (150, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

        x1, y1 = lm_list[8][1], lm_list[8][2]

        cv2.circle(frame, (x1, y1), 10, (255, 0, 255), cv2.FILLED)

        # Draw mode
        if fingers[1] == 1 and fingers[2] == 0:

            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            x1 = int((xp + x1) / 2)
            y1 = int((yp + y1) / 2)

            cv2.line(canvas, (xp, yp), (x1, y1), (255, 0, 255), 10)

            xp, yp = x1, y1

        else:
            xp, yp = 0, 0

    frame = cv2.add(frame, canvas)

    cv2.imshow("Air Canvas", frame)

    key = cv2.waitKey(1)

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()