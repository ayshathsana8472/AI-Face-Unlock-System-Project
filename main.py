"""
AI Face Unlock System - Main Entry Point
Starts with the lock screen interface
"""
from lock_screen import LockScreen

if __name__ == "__main__":
    print("🚀 Starting AI Face Unlock System...")
    
    # ============================================
    # CONFIGURATION
    # ============================================
    # Set to True for fullscreen (real lock screen)
    # Set to False for windowed mode (with minimize, maximize, close buttons)
    FULLSCREEN_MODE = False  # Change this to True for fullscreen
    
    # Start the lock screen
    lock = LockScreen(fullscreen=FULLSCREEN_MODE)
    lock.run()


