import customtkinter as ctk
import cv2
from PIL import Image, ImageTk
import threading
import os
import winsound
import pyttsx3

ctk.set_appearance_mode("dark")

class CameraAuthWindow:
    def __init__(self):
        self.app = ctk.CTk()
        self.app.title("Face Authentication")
        self.app.attributes("-fullscreen", True)
        self.app.configure(fg_color=("#0a0e27", "#0a0e27"))
        
        # Initialize text-to-speech
        self.engine = pyttsx3.init()
        
        # Load face recognition model
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()
        self.recognizer.read("data/face_model.yml")
        
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        
        # Main container
        self.main_frame = ctk.CTkFrame(
            self.app,
            fg_color="transparent"
        )
        self.main_frame.pack(expand=True, fill="both", padx=40, pady=40)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="🔐 Face Authentication",
            font=("Segoe UI", 42, "bold"),
            text_color="#2196F3"
        )
        self.title_label.pack(pady=(20, 30))
        
        # Camera feed frame
        self.camera_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=("#1a1f3a", "#1a1f3a"),
            corner_radius=20,
            width=800,
            height=600
        )
        self.camera_frame.pack(pady=20)
        self.camera_frame.pack_propagate(False)
        
        # Camera label
        self.camera_label = ctk.CTkLabel(
            self.camera_frame,
            text="",
            fg_color="transparent"
        )
        self.camera_label.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Status label
        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="👤 Position your face in the camera",
            font=("Segoe UI", 24),
            text_color="#a0a0a0"
        )
        self.status_label.pack(pady=20)
        
        # Cancel button
        self.cancel_btn = ctk.CTkButton(
            self.main_frame,
            text="❌ Cancel",
            font=("Segoe UI", 18),
            width=200,
            height=50,
            corner_radius=25,
            fg_color=("#f44336", "#d32f2f"),
            hover_color=("#d32f2f", "#c62828"),
            command=self.cancel_auth
        )
        self.cancel_btn.pack(pady=20)
        
        # Camera setup
        self.cam = None
        self.running = True
        self.authenticated = False
        
        # Start camera thread
        self.camera_thread = threading.Thread(target=self.process_camera, daemon=True)
        self.camera_thread.start()
        
    def process_camera(self):
        """Process camera feed and perform face recognition"""
        self.cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        
        if not self.cam.isOpened():
            self.status_label.configure(
                text="❌ Camera not available",
                text_color="#f44336"
            )
            return
        
        consecutive_matches = 0
        consecutive_unknowns = 0
        
        while self.running:
            ret, frame = self.cam.read()
            
            if not ret or frame is None:
                continue
            
            # Flip frame for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            # Process detected faces
            for (x, y, w, h) in faces:
                # Draw rectangle around face
                cv2.rectangle(frame, (x, y), (x+w, y+h), (33, 150, 243), 3)
                
                # Predict face
                _, confidence = self.recognizer.predict(gray[y:y+h, x:x+w])
                
                if confidence < 60:  # Authorized face
                    consecutive_matches += 1
                    consecutive_unknowns = 0
                    
                    # Draw green rectangle for authorized
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (76, 175, 80), 3)
                    cv2.putText(frame, "Authorized", (x, y-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.9, (76, 175, 80), 2)
                    
                    self.status_label.configure(
                        text="✅ Face Recognized! Unlocking...",
                        text_color="#4CAF50"
                    )
                    
                    # Unlock after 3 consecutive matches
                    if consecutive_matches >= 3:
                        self.authenticated = True
                        self.unlock_device()
                        return
                        
                else:  # Unknown face
                    consecutive_unknowns += 1
                    consecutive_matches = 0
                    
                    # Draw red rectangle for unknown
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (244, 67, 54), 3)
                    cv2.putText(frame, "Unknown Person", (x, y-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.9, (244, 67, 54), 2)
                    
                    self.status_label.configure(
                        text="⚠️ Unknown Person Detected!",
                        text_color="#f44336"
                    )
                    
                    # Alert after 5 consecutive unknown detections
                    if consecutive_unknowns >= 5:
                        self.trigger_intruder_alert()
                        consecutive_unknowns = 0
            
            # If no face detected
            if len(faces) == 0:
                consecutive_matches = 0
                self.status_label.configure(
                    text="👤 Position your face in the camera",
                    text_color="#a0a0a0"
                )
            
            # Convert frame to PhotoImage for display
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((780, 580), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image=img)
            
            # Update camera label
            self.camera_label.configure(image=photo)
            self.camera_label.image = photo
    
    def trigger_intruder_alert(self):
        """Trigger alert for unknown person"""
        try:
            # Play warning sound
            winsound.Beep(2500, 500)
            
            # Voice alert
            threading.Thread(
                target=lambda: self.engine.say("Warning! Unknown person detected"),
                daemon=True
            ).start()
            threading.Thread(
                target=self.engine.runAndWait,
                daemon=True
            ).start()
        except:
            pass
    
    def unlock_device(self):
        """Unlock device and open launcher"""
        self.running = False
        if self.cam:
            self.cam.release()
        
        self.app.after(1000, lambda: [
            self.app.destroy(),
            os.system("python ui/launcher.py")
        ])
    
    def cancel_auth(self):
        """Cancel authentication and return to lock screen"""
        self.running = False
        if self.cam:
            self.cam.release()
        
        self.app.destroy()
        os.system("python lock_screen.py")
    
    def run(self):
        self.app.protocol("WM_DELETE_WINDOW", self.cancel_auth)
        self.app.mainloop()
        
        # Cleanup
        self.running = False
        if self.cam:
            self.cam.release()

if __name__ == "__main__":
    auth = CameraAuthWindow()
    auth.run()
