# Facial Recognition App

This is a facial recognition application built with Python, using OpenCV and the `face_recognition` library. It provides a simple graphical user interface (GUI) to recognize known faces from a webcam feed and to register new faces.

## Features

- **Real-time Face Recognition:** Recognizes known faces from a live webcam feed.
- **Guided Face Registration:** A guided process to register new faces by capturing images from different angles (center, left, right, up, down).
- **Audio Feedback:** Provides audio cues during the registration process.
- **Simple UI:** A clean and simple user interface built with `tkinter`.

## Requirements

The application is built with Python and requires the following libraries:

- `opencv-python`
- `Pillow`
- `face-recognition`
- `cmake`
- `dlib`

These dependencies are listed in the `requirements.txt` file.

## Installation

1.  **Clone the repository or download the source code.**

2.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    - On Windows:
      ```bash
      .\venv\Scripts\activate
      ```
    - On macOS and Linux:
      ```bash
      source venv/bin/activate
      ```

4.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```
    *Note: The installation of `dlib` might take some time.*

## Usage

1.  **Run the application:**

    ```bash
    python facial_recognition_app/app.py
    ```

2.  **Using the Application:**

    - **Start/Stop Camera:** Use the "Start Camera" and "Stop Camera" buttons to control the webcam feed.
    - **Face Recognition:** Once the camera is started, the application will automatically detect and recognize faces. Known faces will be labeled with their names, while unknown faces will be labeled as "Unknown".

3.  **Registering a New Face:**

    - Click the "Start Registration" button.
    - A dialog box will appear asking for the name of the person you want to register.
    - Enter the name and click "Submit".
    - Follow the on-screen instructions in the status bar to pose for the camera (look center, left, right, up, down).
    - The application will provide audio feedback after each successful capture.
    - Once all poses are captured, the registration is complete, and the application will be ready to recognize the newly registered face.

## Project Structure

The project is organized into three main Python files:

-   `app.py`: The main application file that contains the main logic and connects the GUI and the face recognition logic.
-   `gui.py`: Defines the `AppGUI` class, which is responsible for the user interface.
-   `face_recognition_logic.py`: Contains the `FaceRecognitionLogic` class, which handles the face detection and recognition algorithms.
-   `known_faces/`: This directory stores the images of the known faces. Each registered person will have one or more images in this directory (e.g., `John_1.png`, `John_2.png`).
-   `requirements.txt`: A list of the Python libraries required for the project.
