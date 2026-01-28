# =========================================
# FIX IMPORT PATH
# =========================================
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# =========================================
# IMPORTS
# =========================================
import customtkinter as ctk
from PIL import Image, UnidentifiedImageError
import threading
import subprocess

from voice_assistant import start_voice_assistant

# =========================================
# UI SETTINGS
# =========================================
ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("🚀 AI Smart Desktop")
app.attributes("-fullscreen", True)
app.configure(fg_color=("#0a0e27", "#0a0e27"))

# =========================================
# HEADER
# =========================================
header_frame = ctk.CTkFrame(
    app,
    fg_color=("#1a1f3a", "#1a1f3a"),
    height=100
)
header_frame.pack(fill="x", padx=20, pady=(20, 10))
header_frame.pack_propagate(False)

title_label = ctk.CTkLabel(
    header_frame,
    text="🚀 AI Smart Desktop",
    font=("Segoe UI", 36, "bold"),
    text_color="#2196F3"
)
title_label.pack(side="left", padx=30, pady=20)

# Lock button
lock_btn = ctk.CTkButton(
    header_frame,
    text="🔒 Lock",
    font=("Segoe UI", 18),
    width=120,
    height=50,
    corner_radius=25,
    fg_color=("#f44336", "#d32f2f"),
    hover_color=("#d32f2f", "#c62828"),
    command=lambda: [app.destroy(), os.system("python lock_screen.py")]
)
lock_btn.pack(side="right", padx=30, pady=20)

# =========================================
# APPS GRID
# =========================================
# Pre-calculate paths to avoid f-string backslash issues
downloads_path = os.path.expanduser('~\\Downloads')

apps = [
    ("VS Code", "icons/vscode.png", "code"),
    ("WhatsApp", "icons/whatsapp.png", "start whatsapp:"),
    ("YouTube", "icons/youtube.png", "start https://youtube.com"),
    ("Antigravity", "icons/antigravity.png", "start https://deepmind.google"),
    ("Excel", "icons/excel.png", "start excel"),
    ("PowerPoint", "icons/powerpoint.png", "start powerpnt"),
    ("Google Chrome", "icons/chrome.png", "start chrome"),
    ("Brave", "icons/brave.png", "start brave"),
    ("Downloads", "icons/downloads.png", f"explorer {downloads_path}"),
    ("Folders", "icons/folders.png", "explorer"),
    ("Calculator", "icons/calculator.png", "calc"),
    ("Settings", "icons/settings.png", "start ms-settings:")
]

# Scrollable frame for apps
scroll_frame = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent"
)
scroll_frame.pack(expand=True, fill="both", padx=20, pady=10)

# Apps container
apps_container = ctk.CTkFrame(
    scroll_frame,
    fg_color="transparent"
)
apps_container.pack(expand=True, pady=20)

row = col = 0

for name, icon, cmd in apps:
    icon_path = os.path.join(os.path.dirname(__file__), icon)
    
    # Create app button frame
    app_frame = ctk.CTkFrame(
        apps_container,
        fg_color=("#1a1f3a", "#1a1f3a"),
        corner_radius=20,
        width=180,
        height=200
    )
    app_frame.grid(row=row, column=col, padx=20, pady=20)
    app_frame.grid_propagate(False)
    
    # Try to load icon
    try:
        img = ctk.CTkImage(Image.open(icon_path), size=(80, 80))
        icon_label = ctk.CTkLabel(
            app_frame,
            image=img,
            text=""
        )
        icon_label.pack(pady=(20, 10))
    except (UnidentifiedImageError, FileNotFoundError):
        # Use emoji as fallback
        emoji_map = {
            "VS Code": "💻",
            "WhatsApp": "💬",
            "YouTube": "📺",
            "Antigravity": "🤖",
            "Excel": "📊",
            "PowerPoint": "📽️",
            "Google Chrome": "🌐",
            "Brave": "🦁",
            "Downloads": "📥",
            "Folders": "📁",
            "Calculator": "🔢",
            "Settings": "⚙️"
        }
        
        emoji_label = ctk.CTkLabel(
            app_frame,
            text=emoji_map.get(name, "📱"),
            font=("Segoe UI", 60)
        )
        emoji_label.pack(pady=(20, 10))
    
    # App name
    name_label = ctk.CTkLabel(
        app_frame,
        text=name,
        font=("Segoe UI", 16, "bold"),
        text_color="#ffffff"
    )
    name_label.pack(pady=(0, 10))
    
    # Launch button
    launch_btn = ctk.CTkButton(
        app_frame,
        text="Open",
        font=("Segoe UI", 14),
        width=120,
        height=35,
        corner_radius=17,
        fg_color=("#2196F3", "#1976D2"),
        hover_color=("#1976D2", "#1565C0"),
        command=lambda c=cmd: os.system(c)
    )
    launch_btn.pack(pady=(0, 15))
    
    col += 1
    if col == 4:
        col = 0
        row += 1

# =========================================
# FOOTER
# =========================================
footer_frame = ctk.CTkFrame(
    app,
    fg_color=("#1a1f3a", "#1a1f3a"),
    height=60
)
footer_frame.pack(fill="x", padx=20, pady=(10, 20))
footer_frame.pack_propagate(False)

footer_label = ctk.CTkLabel(
    footer_frame,
    text="🎤 Voice Assistant (Optional) | Click apps to launch or use voice commands",
    font=("Segoe UI", 16),
    text_color="#a0a0a0"
)
footer_label.pack(pady=15)

# =========================================
# VOICE ASSISTANT (BACKGROUND)
# =========================================
threading.Thread(
    target=start_voice_assistant,
    daemon=True
).start()

app.mainloop()


