import cv2
import mediapipe as mp
from scipy.spatial import distance
from playsound import playsound
import threading
import os

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

LEFT_EYE = [33,160,158,133,153,144]
RIGHT_EYE = [362,385,387,263,373,380]
MOUTH = [13,14,78,308]

EYE_THRESHOLD = 0.21
MOUTH_THRESHOLD = 0.6
FRAME_CHECK = 40

eye_frames = 0
fatigue_score = 0

alarm_on = False
yawn_detected = False


def play_alarm():
    base_dir = os.path.dirname(__file__)
    sound_path = os.path.join(base_dir, "alarm.wav")
    playsound(sound_path)


def eye_aspect_ratio(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)


def mouth_ratio(mouth):
    A = distance.euclidean(mouth[0], mouth[1])
    B = distance.euclidean(mouth[2], mouth[3])
    return A / B


while True:

    success, frame = cap.read()
    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    h, w, _ = frame.shape

    # reset state each frame
    eye_closed = False
    yawning = False
    status = "AWAKE"

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            left_eye = []
            right_eye = []
            mouth = []

            for idx in LEFT_EYE:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                left_eye.append((x,y))
                cv2.circle(frame,(x,y),2,(0,255,0),-1)

            for idx in RIGHT_EYE:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                right_eye.append((x,y))
                cv2.circle(frame,(x,y),2,(0,255,0),-1)

            for idx in MOUTH:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                mouth.append((x,y))
                cv2.circle(frame,(x,y),2,(255,0,0),-1)

            ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2
            mar = mouth_ratio(mouth)

            cv2.putText(frame,f"EAR: {ear:.2f}",(30,40),
                        cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,0),2)

            cv2.putText(frame,f"MAR: {mar:.2f}",(30,70),
                        cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,0),2)

            # Eye detection
            if ear < EYE_THRESHOLD:
                eye_frames += 1
            else:
                eye_frames = 0

            if eye_frames >= FRAME_CHECK:
                eye_closed = True
                fatigue_score += 1

            # Yawn detection
            if mar > MOUTH_THRESHOLD:
                yawning = True

                if not yawn_detected:
                    fatigue_score += 1
                    yawn_detected = True
            else:
                yawn_detected = False

            # Recovery when driver alert
            if not eye_closed and not yawning:
                fatigue_score -= 0.2

            fatigue_score = max(0, fatigue_score)

            # Status priority
            if fatigue_score > 6:
                status = "SLEEP ALERT"

                if not alarm_on:
                    alarm_on = True
                    threading.Thread(target=play_alarm, daemon=True).start()

            elif eye_closed:
                status = "DROWSY"

            elif yawning:
                status = "YAWNING"

            else:
                status = "AWAKE"

            if fatigue_score < 5:
                alarm_on = False

            cv2.putText(frame,f"STATUS: {status}",
                        (30,120),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0,0,255),
                        3)

            cv2.putText(frame,f"FATIGUE SCORE: {int(fatigue_score)}",
                        (30,160),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0,255,255),
                        2)

    cv2.imshow("Driver Monitoring System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()