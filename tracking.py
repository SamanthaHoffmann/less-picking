import cv2
import mediapipe as mp

# Initialize MediaPipe Holistic
mp_holistic = mp.solutions.holistic
mp_drawing = mp.solutions.drawing_utils # For visualization

cap = cv2.VideoCapture(0)

with mp_holistic.Holistic(min_detection_confidence=0.5, min_tracking_confidence=0.5) as holistic:
    while cap.isOpened():
        ret, frame = cap.read()
        import cv2
        import mediapipe as mp

        # Initialize MediaPipe Holistic
        mp_holistic = mp.solutions.holistic
        mp_drawing = mp.solutions.drawing_utils  # For visualization

        cap = cv2.VideoCapture(0)

        with mp_holistic.Holistic(min_detection_confidence=0.5, min_tracking_confidence=0.5) as holistic:
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break

                # Recolor Feed to RGB for MediaPipe
                image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = holistic.process(image)

                # Recolor back to BGR for rendering
                image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

                # # 1. REPORT FACE INFO (Nose tip example)
                # if results.face_landmarks:
                #     nose = results.face_landmarks.landmark[1]
                #     print(f"Nose: X={nose.x:.2f}, Y={nose.y:.2f}")

                # # 2. REPORT HAND INFO (Index finger tip example)
                # if results.right_hand_landmarks:
                #     index_finger = results.right_hand_landmarks.landmark[8]
                #     print(f"Right Index: X={index_finger.x:.2f}, Y={index_finger.y:.2f}")
                
                # right hand picking fingers tracked
                if results.right_hand_landmarks:
                    right_index_finger = results.right_hand_landmarks.landmark[8]
                    right_thumb_finger = results.right_hand_landmarks.landmark[4]

                    # print(f"Right Index: X={right_index_finger.x:.2f}, Y={right_index_finger.y:.2f}")
                    # print(f"Right Thumb: X={right_thumb_finger.x:.2f}, Y={right_thumb_finger.y:.2f}")
                
                # left hand picking fingers tracked
                if results.left_hand_landmarks:
                    left_index_finger = results.left_hand_landmarks.landmark[8]
                    left_thumb_finger = results.left_hand_landmarks.landmark[4]

                    # print(f"Left Index: X={left_index_finger.x:.2f}, Y={left_index_finger.y:.2f}")
                    # print(f"Left Thumb: X={left_thumb_finger.x:.2f}, Y={left_thumb_finger.y:.2f}")

                # triggers if left hand pinching
                if results.left_hand_landmarks:
                    left_index_finger = results.left_hand_landmarks.landmark[8]
                    left_thumb_finger = results.left_hand_landmarks.landmark[4]

                    if abs(left_index_finger.x - left_thumb_finger.x) < 0.05 and abs(left_index_finger.y - left_thumb_finger.y) < 0.05:
                        print("Left hand pinching")
                
                # triggers if right hand pinching
                if results.right_hand_landmarks:
                    right_index_finger = results.right_hand_landmarks.landmark[8]
                    right_thumb_finger = results.right_hand_landmarks.landmark[4]

                    if abs(right_index_finger.x - right_thumb_finger.x) < 0.05 and abs(right_index_finger.y - right_thumb_finger.y) < 0.05:
                        print("Right hand pinching")
                
                # triggers if index fingers are pinching
                if results.right_hand_landmarks and results.left_hand_landmarks:
                    right_index_finger = results.right_hand_landmarks.landmark[8]
                    left_index_finger = results.left_hand_landmarks.landmark[8]

                    if abs(right_index_finger.x - left_index_finger.x) < 0.1 and abs(right_index_finger.y - left_index_finger.y) < 0.1:
                        print("Index fingers pinching")

                # Draw landmarks on the screen so you can see it working
                if results.face_landmarks:
                    mp_drawing.draw_landmarks(image, results.face_landmarks, mp_holistic.FACEMESH_CONTOURS)
                if results.right_hand_landmarks:
                    mp_drawing.draw_landmarks(image, results.right_hand_landmarks, mp_holistic.HAND_CONNECTIONS)
                if results.left_hand_landmarks:
                    mp_drawing.draw_landmarks(image, results.left_hand_landmarks, mp_holistic.HAND_CONNECTIONS)

                cv2.imshow('Raw Webcam Feed', image)

                if cv2.waitKey(10) & 0xFF == ord('q'):
                    break


cap.release()
cv2.destroyAllWindows()