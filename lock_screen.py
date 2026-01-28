import customtkinter as ctk
from datetime import datetime
import psutil
import os

ctk.set_appearance_mode("dark")

class LockScreen:
    def __init__(self, fullscreen=True):
        self.app = ctk.CTk()
        self.app.title("🔒 AI Face Unlock System - Lock Screen")
        self.fullscreen = fullscreen
        
        if fullscreen:
            self.app.attributes("-fullscreen", True)
        else:
            # Windowed mode with maximize
            self.app.geometry("1400x900")
            self.app.state('zoomed')  # Maximize window
        
        self.app.configure(fg_color=("#0a0e27", "#0a0e27"))
        
        # Bind ESC key to toggle fullscreen
        self.app.bind("<Escape>", self.toggle_fullscreen)
        self.app.bind("<F11>", self.toggle_fullscreen)
        
        # Top control bar (only visible in windowed mode)
        if not fullscreen:
            self.create_control_bar()
        
        # Main container with gradient effect
        self.main_frame = ctk.CTkFrame(
            self.app, 
            fg_color="transparent"
        )
        self.main_frame.pack(expand=True, fill="both")
        
        # Time display (large, centered)
        self.time_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Segoe UI Light", 120, "bold"),
            text_color="#ffffff"
        )
        self.time_label.pack(pady=(150, 10))
        
        # Date display
        self.date_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Segoe UI", 28),
            text_color="#a0a0a0"
        )
        self.date_label.pack(pady=(0, 30))
        
        # Battery indicator with icon
        self.battery_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=("#1a1f3a", "#1a1f3a"),
            corner_radius=20
        )
        self.battery_frame.pack(pady=20)
        
        self.battery_label = ctk.CTkLabel(
            self.battery_frame,
            text="",
            font=("Segoe UI", 22),
            text_color="#4CAF50"
        )
        self.battery_label.pack(padx=30, pady=15)
        
        # Lock status
        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="🔒 Device Locked",
            font=("Segoe UI", 26),
            text_color="#ff6b6b"
        )
        self.status_label.pack(pady=30)
        
        # Unlock button (modern, glowing effect)
        self.unlock_btn = ctk.CTkButton(
            self.main_frame,
            text="🔓 Unlock with Face ID",
            font=("Segoe UI", 24, "bold"),
            width=350,
            height=70,
            corner_radius=35,
            fg_color=("#2196F3", "#1976D2"),
            hover_color=("#1976D2", "#1565C0"),
            command=self.open_camera_auth
        )
        self.unlock_btn.pack(pady=40)
        
        # Update time and battery
        self.update_display()
        
    def update_display(self):
        """Update time, date, and battery information"""
        # Update time
        current_time = datetime.now().strftime("%H:%M")
        self.time_label.configure(text=current_time)
        
        # Update date
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        self.date_label.configure(text=current_date)
        
        # Update battery
        try:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                charging = battery.power_plugged
              
                if charging:
                    battery_icon = "🔌"
                    color = "#4CAF50"
                elif percent > 50:
                    battery_icon = "🔋"
                    color = "#4CAF50"
                elif percent > 20:
                    battery_icon = "🔋"
                    color = "#FFC107"
                else:
                    battery_icon = "🪫"
                    color = "#f44336"
           
                self.battery_label.configure(
                    text=f"{battery_icon} Battery: {percent}%",
                    text_color=color
                )
        except:
            self.battery_label.configure(text="🔋 Battery: N/A")
        
        # Schedule next update
        self.app.after(1000, self.update_display)
    
    def create_control_bar(self):
        """Create window control bar with minimize, maximize, close buttons"""
        control_bar = ctk.CTkFrame(
            self.app,
            fg_color=("#1a1f3a", "#1a1f3a"),
            height=40
        )
        control_bar.pack(fill="x", side="top")
        control_bar.pack_propagate(False)
        
        # Title
        title = ctk.CTkLabel(
            control_bar,
            text="🔒 AI Face Unlock System",
            font=("Segoe UI", 14, "bold"),
            text_color="#2196F3"
        )
        title.pack(side="left", padx=15)
        
        # Control buttons frame
        buttons_frame = ctk.CTkFrame(control_bar, fg_color="transparent")
        buttons_frame.pack(side="right", padx=10)
        
        # Minimize button
        minimize_btn = ctk.CTkButton(
            buttons_frame,
            text="🗕",
            width=40,
            height=30,
            font=("Segoe UI", 16),
            fg_color="transparent",
            hover_color=("#2a2f4a", "#2a2f4a"),
            command=self.minimize_window
        )
        minimize_btn.pack(side="left", padx=2)
        
        # Maximize/Restore button
        self.maximize_btn = ctk.CTkButton(
            buttons_frame,
            text="🗖",
            width=40,
            height=30,
            font=("Segoe UI", 16),
            fg_color="transparent",
            hover_color=("#2a2f4a", "#2a2f4a"),
            command=self.maximize_window
        )
        self.maximize_btn.pack(side="left", padx=2)
        
        # Close button
        close_btn = ctk.CTkButton(
            buttons_frame,
            text="✕",
            width=40,
            height=30,
            font=("Segoe UI", 16),
            fg_color="transparent",
            hover_color=("#f44336", "#d32f2f"),
            text_color="#ffffff",
            command=self.close_window
        )
        close_btn.pack(side="left", padx=2)
        
        # Fullscreen toggle hint
        hint = ctk.CTkLabel(
            control_bar,
            text="Press ESC or F11 for fullscreen",
            font=("Segoe UI", 10),
            text_color="#666666"
        )
        hint.pack(side="right", padx=15)
    
    def minimize_window(self):
        """Minimize the window"""
        self.app.iconify()
    
    def maximize_window(self):
        """Toggle maximize/restore window"""
        if self.app.state() == 'zoomed':
            self.app.state('normal')
            self.maximize_btn.configure(text="🗖")
        else:
            self.app.state('zoomed')
            self.maximize_btn.configure(text="🗗")
    
    def close_window(self):
        """Close the application"""
        self.app.destroy()
    
    def toggle_fullscreen(self, event=None):
        """Toggle between fullscreen and windowed mode"""
        self.fullscreen = not self.fullscreen
        
        if self.fullscreen:
            self.app.attributes("-fullscreen", True)
        else:
            self.app.attributes("-fullscreen", False)
            self.app.geometry("1400x900")
            self.app.state('zoomed')
    
    def open_camera_auth(self):
        """Open camera authentication window"""
        self.app.destroy()
        os.system("python camera_auth_window.py")
    
    def run(self):
        self.app.mainloop()

if __name__ == "__main__":
    # Set fullscreen=False to start in windowed mode with controls
    # Set fullscreen=True for true lock screen experience
    lock = LockScreen(fullscreen=True)  # Change to False for windowed mode
    lock.run()

