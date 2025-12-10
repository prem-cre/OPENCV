import cv2
# video_cap = cv2.VideoCapture(0)
# while True:
#     ret,video = video_cap.read()
#     cv2.imshow('video live',video)
#     if cv2.waitKey(10) == ord("a"):
#         break
# video_cap.release()


#
# face_cap =cv2.CascadeClassifier('C:/Users/PREM KUMAR/IdeaProjects/OPEN  CV/venv/Lib/site-packages/cv2/data/haarcascade_frontalface_default.xml')
# video_cap = cv2.VideoCapture(0)
# while True:
#     ret,video = video_cap.read()
#     col = cv2.cvtColor(video,cv2.COLOR_BGR2GRAY)
#     faces = face_cap.detectMultiScale(col,scaleFactor=1.1,minNeighbors=5,minSize=(30,30),flags=cv2.CASCADE_SCALE_IMAGE)
#     for (x,y,w,h) in faces:
#         cv2.rectangle(video,(x,y),(x+w,y+h),(0,255,0),2)
#     cv2.imshow('video live',video)
#     if cv2.waitKey(10) == ord("a"):
#         break
# video_cap.release()
#
#
                        # OPENING A VIDEO
# import cv2
# cap = cv2.VideoCapture('')            # no video is there
# while cap.isOpened():
#     r,frame = cap.read()
#     if r == True
#         frame = cv2.resize(frame,(600,500))
#         cv2.imshow('prem',frame)
#         if cv2.waitKey(0) & 0xff == ord('p'):       #here wait key works for frame per sec (playback speed)
#             break
#     else:
#         break
# cap.release()
# cv2.destroyAllWindows()

                    #  BACKGROUND SUBTRACT (SHOWS THE MAIN PERSON AND DELETS THE BACKGROUND)

# import cv2
# cap = cv2.VideoCapture('')            # no video is there
# SUB_M = cv2.createBackgroundSubtractorMOG2()
# while cap.isOpened():
#     r,frame = cap.read()
#     if r == True:
#         frame = cv2.resize(frame,(600,600))
#         SUB_v = SUB_M.apply(frame)
#         cv2.imshow('prem1',SUB_v)
#         cv2.imshow('prem',frame)
#         if cv2.waitKey(0) & 0xff == ord('p'):       #here wait key works for frame per sec (playback speed)
#             break
#     else:
#         break
# cap.release()
# cv2.destroyAllWindows()

                        #   VIDEO PHOTOS(taking photos and storing thm in folder)
# import cv2
# cap = cv2.VideoCapture('')            # no video is there
# SUB_M = cv2.createBackgroundSubtractorMOG2()
# while cap.isOpened():
#     r,frame = cap.read()
#     if r == True:
#         frame = cv2.resize(frame,(600,600))
#         filename = 'org_img_'+ str(c)+'.png'        # before org [ut the fie folder path in double forward slash
#         cv2.imwrite(filename,frame)
#         cv2.imshow('prem',frame)
#         c = c+1
#         if cv2.waitKey(0) & 0xff == ord('p'):       #here wait key works for frame per sec (playback speed)
#             break
#     else:
#         break
# cap.release()
# cv2.destroyAllWindows()
#
                        # VIDEO SAVING
import cv2
# #
# # Initialize video capture from the default webcam
# cap = cv2.VideoCapture(0)
#
# # Define the codec and create VideoWriter object
# fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # Use 'mp4v' for compatibility but media player doesent supports so install other one
# out = cv2.VideoWriter('demo.mp4', fourcc, 40.0, (640, 480))
#
# while cap.isOpened():
#     ret, frame = cap.read()
#     if ret:
#         # Resize and flip the frame
#         frame = cv2.resize(frame, (600, 600))
#         frame = cv2.flip(frame, 1)  # 0 means rotating in x-axis, 1 is y-axis, and -1 is for both axes
#
#         # Write the frame to the output file
#         out.write(frame)
#
#         # Display the frame
#         cv2.imshow('prem', frame)
#
#         # Wait for 25 ms and break the loop if 'p' is pressed
#         if cv2.waitKey(25) & 0xFF == ord('p'):
#             break
#     else:
#         break
#
# # Release everything when the job is finished
# cap.release()
# out.release()
# cv2.destroyAllWindows()

                # face detection using mediapie
# import cv2
# import mediapipe as mp
#
# # Initialize MediaPipe Face Detection
# mp_face_detection = mp.solutions.face_detection
# mp_drawing = mp.solutions.drawing_utils
#
# # Initialize webcam
# video_cap = cv2.VideoCapture(0)
#
# # Set up face detection
# with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
#     while True:
#         ret, frame = video_cap.read()
#         if not ret:
#             break
#
#         # Convert the frame to RGB
#         frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#
#         # Perform face detection
#         results = face_detection.process(frame_rgb)
#
#         # Draw face detections
#         if results.detections:
#             for detection in results.detections:
#                 mp_drawing.draw_detection(frame, detection)
#
#         # Display the frame
#         cv2.imshow('video live', frame)
#
#         # Break the loop when 'a' key is pressed
#         if cv2.waitKey(10) == ord('a'):
#             break
#
# # Release the webcam and close windows
# video_cap.release()
# cv2.destroyAllWindows()


                # hand detection using mediapie

# import cv2
# import mediapipe as mp
#
# # Initialize MediaPipe Hand Detection
# mp_hands = mp.solutions.hands
# mp_drawing = mp.solutions.drawing_utils
#
# # Initialize webcam
# video_cap = cv2.VideoCapture(0)
#
# # Set up hand detection
# with mp_hands.Hands(model_complexity=0, min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
#     while True:
#         ret, frame = video_cap.read()
#         if not ret:
#             break
#
#         # Convert the frame to RGB
#         frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#
#         # Perform hand detection
#         results = hands.process(frame_rgb)
#
#         # Draw hand landmarks
#         if results.multi_hand_landmarks:
#             for hand_landmarks in results.multi_hand_landmarks:
#                 mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#
#         # Display the frame
#         cv2.imshow('Hand Detection', frame)
#
#         # Break the loop when 'a' key is pressed
#         if cv2.waitKey(10) == ord('a'):
#             break
#
# # Release the webcam and close windows
# video_cap.release()
# cv2.destroyAllWindows()



#
# import cv2
# import mediapipe as mp
#
# # Initialize MediaPipe Face Detection
# mp_face_detection = mp.solutions.face_detection
# mp_drawing = mp.solutions.drawing_utils
#
# # Initialize webcam
# video_cap = cv2.VideoCapture(0)
#
# # Parameters
# model_selection = 1  # Use a higher-accuracy model
# min_confidence = 0.5  # Initial detection confidence threshold
#
# # Set up face detection
# with mp_face_detection.FaceDetection(model_selection=model_selection, min_detection_confidence=min_confidence) as face_detection:
#     save_frames = False  # Toggle for saving detected frames
#     frame_counter = 0  # Counter for saved frames
#
#     while True:
#         ret, frame = video_cap.read()
#         if not ret:
#             break
#
#         # Convert the frame to RGB
#         frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#
#         # Perform face detection
#         results = face_detection.process(frame_rgb)
#
#         # Draw face detections
#         if results.detections:
#             for detection in results.detections:
#                 # Draw detection on frame
#                 mp_drawing.draw_detection(frame, detection)
#
#                 # Extract detection confidence and bounding box
#                 confidence = detection.score[0]  # Confidence score
#                 bboxC = detection.location_data.relative_bounding_box
#                 h, w, _ = frame.shape
#                 bbox = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)
#
#                 # Draw confidence score
#                 cv2.putText(
#                     frame,
#                     f'Conf: {confidence:.2f}',
#                     (bbox[0], bbox[1] - 10),
#                     cv2.FONT_HERSHEY_SIMPLEX,
#                     0.5,
#                     (255, 0, 0),
#                     2
#                 )
#
#                 # Save frame if toggle is on and confidence is high
#                 if save_frames and confidence > min_confidence:
#                     frame_counter += 1
#                     filename = f"detected_face_{frame_counter}.jpg"
#                     cv2.imwrite(filename, frame)
#                     print(f"Saved: {filename}")
#
#         # Display the frame
#         cv2.imshow('Video Live', frame)
#
#         # Keyboard controls
#         key = cv2.waitKey(10) & 0xFF
#         if key == 27:  # Exit on 'ESC'
#             break
#         elif key == ord('s'):  # Toggle save frames
#             save_frames = not save_frames
#             print(f"Save frames toggled to: {save_frames}")
#         elif key == ord('c'):  # Increase confidence threshold
#             min_confidence = min(min_confidence + 0.1, 1.0)
#             print(f"Confidence threshold increased to: {min_confidence}")
#         elif key == ord('v'):  # Decrease confidence threshold
#             min_confidence = max(min_confidence - 0.1, 0.1)
#             print(f"Confidence threshold decreased to: {min_confidence}")
#
# # Release the webcam and close windows
# video_cap.release()
# cv2.destroyAllWindows()

#                   COUNTING NO OF PEOPLE INSIDE A FRAME
import cv2
import mediapipe as mp
# Initialize MediaPipe Face Detection
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils
# Initialize webcam
video_cap = cv2.VideoCapture(0)
# Parameters
model_selection = 1  # Use a higher-accuracy model
min_confidence = 0.5  # Initial detection confidence threshold
# Set up face detection
with mp_face_detection.FaceDetection(model_selection=model_selection, min_detection_confidence=min_confidence) as face_detection:
    save_frames = False  # Toggle for saving detected frames
    frame_counter = 0  # Counter for saved frames
    while True:
        ret, frame = video_cap.read()
        if not ret:
            break
        # Convert the frame to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        # Perform face detection
        results = face_detection.process(frame_rgb)

        # Count people in the frame
        people_count = 0

        # Draw face detections
        if results.detections:
            for detection in results.detections:
                # Draw detection on frame
                mp_drawing.draw_detection(frame, detection)
                # Extract detection confidence and bounding box
                confidence = detection.score[0]  # Confidence score
                bboxC = detection.location_data.relative_bounding_box
                h, w, _ = frame.shape
                bbox = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)
                # Draw confidence score
                cv2.putText(
                    frame,
                    f'Conf: {confidence:.2f}',
                    (bbox[0], bbox[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 0, 0),
                    2
                )
                # Count only if confidence is above threshold
                if confidence > min_confidence:
                    people_count += 1

                # Save frame if toggle is on and confidence is high
                if save_frames and confidence > min_confidence:
                    frame_counter += 1
                    filename = f"detected_face_{frame_counter}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"Saved: {filename}")

        # Display people count on frame
        cv2.putText(
            frame,
            f'People count: {people_count}',
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Display the frame
        cv2.imshow('Video Live', frame)
        # Keyboard controls
        key = cv2.waitKey(10) & 0xFF
        if key == 27:  # Exit on 'ESC'
            break
        elif key == ord('s'):  # Toggle save frames
            save_frames = not save_frames
            print(f"Save frames toggled to: {save_frames}")
        elif key == ord('c'):  # Increase confidence threshold
            min_confidence = min(min_confidence + 0.1, 1.0)
            print(f"Confidence threshold increased to: {min_confidence}")
        elif key == ord('v'):  # Decrease confidence threshold
            min_confidence = max(min_confidence - 0.1, 0.1)
            print(f"Confidence threshold decreased to: {min_confidence}")
# Release the webcam and close windows
video_cap.release()
cv2.destroyAllWindows()