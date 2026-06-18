import cv2
import mediapipe as mp
import math
import time

# ==========================
# Finger State Function
# ==========================
def get_angle(a, b, c):

    ab = (a[0]-b[0], a[1]-b[1])
    cb = (c[0]-b[0], c[1]-b[1])

    dot = ab[0]*cb[0] + ab[1]*cb[1]

    mag1 = math.hypot(ab[0], ab[1])
    mag2 = math.hypot(cb[0], cb[1])

    if mag1 == 0 or mag2 == 0:
        return 0

    value = max(-1, min(1, dot/(mag1*mag2)))

    return math.degrees(math.acos(value))


def finger_open(hand, finger_name):

    finger_map = {
        "thumb": (2, 3, 4),
        "index": (5, 6, 8),
        "middle": (9, 10, 12),
        "ring": (13, 14, 16),
        "pinky": (17, 18, 20)
    }

    a, b, c = finger_map[finger_name]

    angle = get_angle(
        hand[a],
        hand[b],
        hand[c]
    )

    return angle > 150
    return lmList[tip][1] < lmList[pip][1]

# ==========================
# MediaPipe Setup
# ==========================
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.8
)

# ==========================
# Camera Setup
# ==========================
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FPS, 60)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 960)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 540)

if not cap.isOpened():
    print("Camera not found!")
    exit()

ptime = 0

# Finger Definitions
fingers = [
    ("Thumb", 4, 3, (255, 0, 0)),
    ("Index", 8, 6, (0, 255, 0)),
    ("Middle", 12, 10, (0, 255, 255)),
    ("Ring", 16, 14, (255, 0, 255)),
    ("Pinky", 20, 18, (0, 0, 255))
]

previous_points = {}

# ==========================
# Main Loop
# ==========================
while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    all_hands = []

    if results.multi_hand_landmarks:

        h, w, c = img.shape

        for hand in results.multi_hand_landmarks:

            lmList = []

            for lm in hand.landmark:

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lmList.append((cx, cy))

            all_hands.append(lmList)

            mp_draw.draw_landmarks(
                img,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

    # ====================================
    # Stretch Between Matching Fingers
    # ====================================
    if len(all_hands) == 2:

        hand1 = all_hands[0]
        hand2 = all_hands[1]

        for name1, tip1, pip1, color1 in fingers:

            x1, y1 = hand1[tip1]

            for name2, tip2, pip2, color2 in fingers:


                x2, y2 = hand2[tip2]

                cv2.line(
                    img,
                    (x1, y1),
                    (x2, y2),
                    (255, 255, 255),
                    2,
                    cv2.LINE_AA
                )

    # ==========================
    # FPS Counter
    # ==========================
    ctime = time.time()

    fps = (
        1 / (ctime - ptime)
        if ptime != 0
        else 0
    )

    ptime = ctime

    cv2.putText(
        img,
        f"FPS : {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.imshow(
        "5 Finger Stretch Effect",
        img
    )

    key = cv2.waitKey(1)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()