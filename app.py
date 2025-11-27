import tkinter as tk
from gui import AppGUI
from face_recognition_logic import FaceRecognitionLogic
import cv2
import time
import winsound

class FacialRecognitionApp:
    def __init__(self, window):
        self.gui = AppGUI(window, "Facial Recognition App")
        self.logic = FaceRecognitionLogic(self.gui)
        self.gui.set_app(self)

        self.update_id = None
        self.delay = 15

        self.is_registering = False
        self.registration_name = ""
        self.registration_step = 0
        self.registration_poses = ["Center", "Left", "Right", "Up", "Down"]
        self.last_capture_time = 0

    def start_camera(self):
        self.logic.start_camera()
        self.update_frame()

    def stop_camera(self):
        if self.update_id:
            self.gui.window.after_cancel(self.update_id)
            self.update_id = None
        self.logic.stop_camera()
        self.is_registering = False

    def start_registration(self, name):
        self.is_registering = True
        self.registration_name = name
        self.registration_step = 0
        self.gui.set_status(f"Registering {name}. Please look at the camera.")

    def update_frame(self):
        frame = self.logic.get_frame()
        if frame is None:
            self.stop_camera()
            self.gui.show_warning("Camera Feed", "Failed to retrieve frame from camera.")
            return

        if self.is_registering:
            self.handle_registration_step(frame)
        else:
            processed_frame, _ = self.logic.process_frame(frame)
            self.gui.show_frame(processed_frame)

        self.update_id = self.gui.window.after(self.delay, self.update_frame)

    def handle_registration_step(self, frame):
        if self.registration_step < len(self.registration_poses):
            pose = self.registration_poses[self.registration_step]
            self.gui.set_status(f"Please look {pose} and hold still.")

            # Simple delay to allow user to pose
            if time.time() - self.last_capture_time > 2:
                # Find the largest face in the frame
                face_locations = self.logic.get_face_locations(frame)
                if face_locations:
                    # For simplicity, we take the first face found.
                    # A better approach would be to find the largest one.
                    top, right, bottom, left = face_locations[0]
                    face_image = frame[top:bottom, left:right]

                    # Save the face
                    self.save_new_face(face_image, self.registration_name)
                    self.gui.set_status(f"Captured {pose} pose.")
                    winsound.Beep(600, 200) # Audio feedback
                    self.last_capture_time = time.time()
                    self.registration_step += 1
                else:
                    self.gui.set_status(f"No face detected. Please look {pose}.")
            
            self.gui.show_frame(frame) # Show the live feed

        else:
            self.is_registering = False
            self.logic.load_known_faces()
            self.gui.show_info("Registration Complete", f"Thank you, {self.registration_name}. Your face is now registered.")
            self.gui.set_status("Registration complete. Ready for recognition.")

    def save_new_face(self, face_image, name):
        # Convert color space for saving
        save_image = cv2.cvtColor(face_image, cv2.COLOR_RGB2BGR)
        self.logic.save_new_face(save_image, name)

    def run(self):
        self.gui.run()

if __name__ == "__main__":
    root = tk.Tk()
    app = FacialRecognitionApp(root)
    app.run()
