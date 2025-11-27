import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import cv2

class AppGUI:
    def __init__(self, window, window_title):
        self.window = window
        self.window.title(window_title)

        self.style = ttk.Style()
        self.style.theme_use('clam')

        main_frame = ttk.Frame(window, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(main_frame, width=640, height=480, bg="black")
        self.canvas.pack(pady=10)

        self.status_bar = ttk.Label(main_frame, text="Welcome! Click 'Start Camera' to begin.", anchor=tk.W)
        self.status_bar.pack(fill=tk.X, pady=5)

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=5)

        self.btn_start = ttk.Button(button_frame, text="Start Camera", command=self.start_camera_callback)
        self.btn_start.pack(side=tk.LEFT, expand=True, padx=5)

        self.btn_stop = ttk.Button(button_frame, text="Stop Camera", command=self.stop_camera_callback, state=tk.DISABLED)
        self.btn_stop.pack(side=tk.LEFT, expand=True, padx=5)

        self.btn_register = ttk.Button(button_frame, text="Start Registration", command=self.start_registration_callback)
        self.btn_register.pack(side=tk.LEFT, expand=True, padx=5)

        self.app = None
        self.popup_open = False

    def set_app(self, app):
        self.app = app

    def start_camera_callback(self):
        if self.app:
            self.app.start_camera()
            self.set_status("Camera started.")
            self.btn_start.config(state=tk.DISABLED)
            self.btn_stop.config(state=tk.NORMAL)
            self.btn_register.config(state=tk.NORMAL)

    def stop_camera_callback(self):
        if self.app:
            self.app.stop_camera()
            self.set_status("Camera stopped.")
            self.btn_start.config(state=tk.NORMAL)
            self.btn_stop.config(state=tk.DISABLED)
            self.btn_register.config(state=tk.DISABLED)
            self.canvas.delete("all")

    def start_registration_callback(self):
        if self.app:
            name = self.ask_for_name()
            if name:
                self.app.start_registration(name)

    def ask_for_name(self):
        dialog = tk.Toplevel(self.window)
        dialog.title("Enter Name")
        dialog.geometry("300x100")
        ttk.Label(dialog, text="Please enter your name:").pack(pady=10)
        name_entry = ttk.Entry(dialog, width=30)
        name_entry.pack(pady=5)
        name_entry.focus_set()

        name = tk.StringVar()

        def submit():
            name.set(name_entry.get())
            dialog.destroy()

        submit_button = ttk.Button(dialog, text="Submit", command=submit)
        submit_button.pack()
        dialog.transient(self.window)
        dialog.grab_set()
        self.window.wait_window(dialog)
        return name.get()

    def show_frame(self, frame):
        self.photo = ImageTk.PhotoImage(image=Image.fromarray(frame))
        self.canvas.create_image(0, 0, image=self.photo, anchor=tk.NW)

    def set_status(self, text):
        self.status_bar.config(text=text)

    def show_error(self, title, message):
        messagebox.showerror(title, message)
        self.btn_start.config(state=tk.NORMAL)
        self.btn_stop.config(state=tk.DISABLED)

    def show_warning(self, title, message):
        messagebox.showwarning(title, message)
    
    def show_info(self, title, message):
        messagebox.showinfo(title, message)

    def on_closing(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            if self.app:
                self.app.stop_camera()
            self.window.destroy()

    def run(self):
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.window.mainloop()
