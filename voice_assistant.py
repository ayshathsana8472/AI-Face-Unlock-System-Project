"""
Voice Assistant Module (OPTIONAL)
This module is completely optional - the system works perfectly without it!
No API keys required - uses Google's free speech recognition service.
"""

def start_voice_assistant():
    """
    Optional voice assistant for hands-free app launching.
    If dependencies are missing, this function will silently fail.
    The main system will continue to work perfectly!
    """
    try:
        import speech_recognition as sr
        import pyttsx3
        import os
        
        # Initialize text-to-speech
        try:
            engine = pyttsx3.init()
            
            def speak(text):
                try:
                    engine.say(text)
                    engine.runAndWait()
                except:
                    pass
            
            speak("Voice assistant activated")
        except:
            # If TTS fails, continue without it
            def speak(text):
                print(f"[Voice]: {text}")
        
        # Initialize speech recognizer
        r = sr.Recognizer()
        
        print("🎤 Voice assistant is active! Say 'open [app name]' to launch apps.")
        
        while True:
            try:
                with sr.Microphone() as source:
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                
                # Use Google's FREE speech recognition (no API key needed!)
                cmd = r.recognize_google(audio).lower()
                print(f"🎤 Command: {cmd}")
                
                # Process commands
                if "whatsapp" in cmd or "what's app" in cmd:
                    speak("Opening WhatsApp")
                    os.system("start whatsapp:")
                
                elif "youtube" in cmd or "you tube" in cmd:
                    speak("Opening YouTube")
                    os.system("start https://youtube.com")
                
                elif "code" in cmd or "vs code" in cmd or "visual studio" in cmd:
                    speak("Opening Visual Studio Code")
                    os.system("code")
                
                elif "excel" in cmd:
                    speak("Opening Excel")
                    os.system("start excel")
                
                elif "powerpoint" in cmd or "power point" in cmd:
                    speak("Opening PowerPoint")
                    os.system("start powerpnt")
                
                elif "chrome" in cmd or "google chrome" in cmd:
                    speak("Opening Chrome")
                    os.system("start chrome")
                
                elif "brave" in cmd:
                    speak("Opening Brave")
                    os.system("start brave")
                
                elif "calculator" in cmd or "calc" in cmd:
                    speak("Opening Calculator")
                    os.system("calc")
                
                elif "settings" in cmd:
                    speak("Opening Settings")
                    os.system("start ms-settings:")
                
                elif "lock" in cmd:
                    speak("Locking system")
                    os.system("python lock_screen.py")
                
            except sr.WaitTimeoutError:
                # No speech detected, continue listening
                continue
            except sr.UnknownValueError:
                # Speech not understood, continue listening
                continue
            except sr.RequestError:
                # Network error with Google API, continue without voice
                print("⚠️ Voice recognition unavailable (network issue)")
                break
            except Exception as e:
                # Any other error, continue
                continue
                
    except ImportError as e:
        # PyAudio or speech_recognition not installed
        print("ℹ️ Voice assistant disabled (optional dependencies not installed)")
        print("   System works perfectly without it!")
        print("   To enable voice commands, install: pip install pyaudio speechrecognition")
        return
    except Exception as e:
        # Any other error
        print(f"ℹ️ Voice assistant disabled: {e}")
        return

# Test function
if __name__ == "__main__":
    print("Testing voice assistant...")
    start_voice_assistant()

