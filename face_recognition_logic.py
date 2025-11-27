import cv2
import face_recognition
import os

class FaceRecognitionLogic:
    def __init__(self, gui):
        self.gui = gui
        self.video_source = 0
        self.vid = None
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.known_face_encodings = []
        self.known_face_names = []
        self.load_known_faces()

    def load_known_faces(self):
        self.known_face_encodings = []
        self.known_face_names = []
        known_faces_dir = 'known_faces'
        if not os.path.exists(known_faces_dir):
            os.makedirs(known_faces_dir)

        for filename in os.listdir(known_faces_dir):
            if filename.endswith((".jpg", ".png")):
                path = os.path.join(known_faces_dir, filename)
                name_parts = os.path.splitext(filename)[0].split('_')
                name = name_parts[0]
                
                image = face_recognition.load_image_file(path)
                encodings = face_recognition.face_encodings(image)
                if encodings:
                    self.known_face_encodings.append(encodings[0])
                    self.known_face_names.append(name)

    def start_camera(self):
        try:
            self.vid = cv2.VideoCapture(self.video_source)
            if not self.vid.isOpened():
                raise ValueError("Unable to open video source", self.video_source)
        except ValueError as e:
            self.gui.show_error("Camera Error", str(e))

    def stop_camera(self):
        if self.vid and self.vid.isOpened():
            self.vid.release()
            self.vid = None

    def get_frame(self):
        if self.vid and self.vid.isOpened():
            ret, frame = self.vid.read()
            if ret:
                return cv2.flip(frame, 1)
        return None

    def get_face_locations(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return face_recognition.face_locations(rgb_frame)

    def process_frame(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        unknown_face_img = None

        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding, tolerance=0.6)
            name = "Unknown"

            face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
            if len(face_distances) > 0:
                best_match_index = face_distances.argmin()
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]

            if name == "Unknown":
                if unknown_face_img is None:
                    unknown_face_img = frame[top:bottom, left:right]

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)

        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), unknown_face_img

    def save_new_face(self, face_image, name):
        known_faces_dir = 'known_faces'
        
        i = 1
        while True:
            filename = f"{name}_{i}.png"
            path = os.path.join(known_faces_dir, filename)
            if not os.path.exists(path):
                break
            i += 1

        cv2.imwrite(path, face_image)
        self.load_known_faces()
