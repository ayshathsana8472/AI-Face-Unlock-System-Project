<div align="center">

# 🔐 AI Face Unlock System

### *Secure. Smart. Seamless.*

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.2+-1f538d?style=for-the-badge)](https://github.com/TomSchimansky/CustomTkinter)
[![License](https://img.shields.io/badge/License-Educational-green?style=for-the-badge)](LICENSE)

*A sophisticated AI-powered facial recognition system featuring a modern lock screen interface, real-time camera authentication, intelligent intruder detection, and a voice-controlled desktop launcher.*

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots) • [Documentation](#-documentation)

---

</div>

## 🌟 Overview

Transform your computer into a smart, secure device with **AI Face Unlock System** - a cutting-edge facial recognition solution that combines security with elegance. Experience the future of authentication with our mobile-inspired lock screen, real-time face detection, and intelligent voice assistant.

### ✨ Why Choose This System?

- 🎯 **Advanced Security** - LBPH face recognition with confidence thresholds
- 🎨 **Premium Design** - Modern dark theme with smooth animations
- 🔊 **Voice Control** - Hands-free app launching with natural language
- 🚨 **Intruder Detection** - Automatic alerts for unauthorized access attempts
- ⚡ **Real-time Processing** - Instant face recognition and authentication
- 🖥️ **Smart Launcher** - Quick access to your favorite applications

---

## 🎯 Features

### 🔒 **Intelligent Lock Screen**

<table>
<tr>
<td width="50%">

#### Visual Excellence
- 🕐 **Real-Time Clock** - Large, elegant time display
- 📅 **Date Display** - Full date with day of the week
- 🔋 **Battery Monitor** - Color-coded health indicator
  - 🟢 Green: >50% battery
  - 🟡 Yellow: 20-50% battery
  - 🔴 Red: <20% battery
  - 🔌 Charging indicator
- 🎨 **Modern UI** - Mobile-inspired design

</td>
<td width="50%">

#### Smart Controls
- 🔓 **One-Click Unlock** - Secure Face ID authentication
- ⌨️ **Keyboard Shortcuts**
  - `ESC` / `F11` - Toggle fullscreen
- 🪟 **Window Modes**
  - Fullscreen (true lock screen)
  - Windowed (with minimize/maximize/close)
- 🎯 **Responsive Layout** - Adapts to any screen size

</td>
</tr>
</table>

---

### 📸 **Advanced Camera Authentication**

| Feature | Description |
|---------|-------------|
| 🎥 **Live Feed** | Real-time camera preview during authentication |
| 🤖 **AI Recognition** | LBPH algorithm for accurate face detection |
| ✅ **Authorized Access** | Green rectangle + auto-unlock after 3 matches |
| ❌ **Intruder Alert** | Red rectangle + warning sound + voice alert |
| 🎨 **Visual Feedback** | Color-coded rectangles around detected faces |
| 🔊 **Audio Alerts** | Warning beep + voice notification |
| ⏹️ **Cancel Option** | Return to lock screen anytime |
| ⚙️ **Adjustable Sensitivity** | Customizable confidence threshold |

---

### 🚀 **Smart Desktop Launcher**

<div align="center">

#### 📱 Available Applications

</div>

<table>
<tr>
<td width="25%" align="center">

**💻 Development**
- VS Code
- Calculator

</td>
<td width="25%" align="center">

**🌐 Browsers**
- Google Chrome
- Brave Browser

</td>
<td width="25%" align="center">

**📱 Communication**
- WhatsApp
- YouTube

</td>
<td width="25%" align="center">

**📊 Productivity**
- Excel
- PowerPoint

</td>
</tr>
<tr>
<td colspan="4" align="center">

**🛠️ System Tools**
- Antigravity AI • Downloads Folder • File Explorer • System Settings

</td>
</tr>
</table>

#### 🎯 Launcher Features

- 🖼️ **Fullscreen Interface** - Immersive app grid experience
- 📊 **4-Column Layout** - Responsive, scrollable design
- 🎤 **Voice Commands** - Say "open [app name]" to launch
- 🔒 **Quick Lock** - One-click return to lock screen
- 🎨 **Modern Design** - Dark theme with gradient effects
- 🖱️ **Hover Effects** - Smooth animations on interaction

---

## 🎨 Design Philosophy

<div align="center">

### *Beauty Meets Functionality*

</div>

Our design principles ensure a premium user experience:

| Principle | Implementation |
|-----------|----------------|
| 🌙 **Dark Theme** | Easy on the eyes, modern aesthetic |
| 🎨 **Color Psychology** | Blue for trust, red for alerts, green for success |
| ✨ **Smooth Animations** | Polished hover effects and transitions |
| 📱 **Mobile-Inspired** | Familiar smartphone lock screen design |
| 🎯 **Intuitive Layout** | Clear visual hierarchy and spacing |
| 🔤 **Premium Typography** | Segoe UI font family for clarity |

---

## 🛠️ Installation

### 📋 Prerequisites

Ensure you have **Python 3.8+** installed on your system.

### 📦 Step 1: Clone Repository

```bash
git clone https://github.com/ayshathsana8472/AI-Face-Unlock-System-Project.git
cd AI-Face-Unlock-System-Project
```

### 🔧 Step 2: Install Dependencies

```bash
pip install customtkinter opencv-python pillow psutil pyttsx3 winsound
```

Or use the requirements file (if available):

```bash
pip install -r requirements.txt
```

### 👤 Step 3: Train Your Face Model

```bash
# Collect face data (captures 50 images)
python create_face_data.py

# Train the recognition model
python train_face.py
```

### 🎨 Step 4: Generate App Icons

```bash
python create_icons.py
```

### ✅ Installation Complete!

You're ready to launch the system.

---

## 🚀 Usage

### ▶️ Starting the System

```bash
python main.py
```

### 📖 User Workflow

```mermaid
graph LR
    A[🔒 Lock Screen] --> B[Click Unlock Button]
    B --> C[📸 Camera Opens]
    C --> D{Face Detected?}
    D -->|✅ Authorized| E[🚀 Desktop Launcher]
    D -->|❌ Unknown| F[🚨 Intruder Alert]
    F --> C
    E --> G[Launch Apps]
    G --> H[🔒 Lock Again]
```

### 🎤 Voice Commands

Simply speak naturally to launch applications:

```
"open VS Code"
"open WhatsApp"
"open YouTube"
"open Chrome"
"open Calculator"
"open Settings"
```

### ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `ESC` | Toggle fullscreen mode |
| `F11` | Toggle fullscreen mode |

---

## 📁 Project Structure

```
ai-face-unlock-system/
│
├── 📄 main.py                      # Application entry point
├── 🔒 lock_screen.py               # Lock screen interface
├── 📸 camera_auth_window.py        # Camera authentication window
├── 🤖 face_auth.py                 # Face recognition logic
├── 🚨 intruder_alert.py            # Intruder detection system
├── 🎤 voice_assistant.py           # Voice command handler
├── 👤 create_face_data.py          # Face data collection tool
├── 🧠 train_face.py                # Model training script
├── 🎨 create_icons.py              # Icon generator utility
│
├── 📂 data/
│   ├── face_model.yml              # Trained face recognition model
│   └── faces/                      # Face training images
│       └── user.*.jpg              # Captured face samples
│
├── 📂 ui/
│   ├── launcher.py                 # Desktop launcher interface
│   └── icons/                      # Application icons
│       ├── vscode.png
│       ├── whatsapp.png
│       ├── youtube.png
│       └── ...
│
└── 📂 docs/
    ├── API_FREE_CONFIRMED.md       # API documentation
    ├── CHANGES.md                  # Changelog
    ├── QUICK_START.md              # Quick start guide
    ├── TROUBLESHOOTING.md          # Common issues & solutions
    └── WINDOW_CONTROLS.md          # Window control documentation
```

---

## ⚙️ Configuration

### 🎯 Adjust Face Recognition Sensitivity

Edit `camera_auth_window.py`:

```python
# Line ~80-85
if confidence < 60:  # Lower = stricter matching
    # Authorized user
    label = "Authorized"
    color = (0, 255, 0)  # Green
else:
    # Unknown person
    label = "Unknown"
    color = (0, 0, 255)  # Red
```

**Recommended Values:**
- `40-50`: Very strict (may reject valid users)
- `60-70`: Balanced (recommended)
- `80-100`: Lenient (may accept similar faces)

### 🪟 Toggle Fullscreen Mode

Edit `main.py`:

```python
# Line 15
FULLSCREEN_MODE = False  # True for fullscreen, False for windowed
```

### 🎨 Customize App Launcher

Edit `ui/launcher.py`:

```python
apps = [
    ("App Name", "icons/icon.png", "command_to_launch"),
    ("Custom App", "icons/custom.png", "path/to/app.exe"),
    # Add your own applications here
]
```

---

## 🔐 Security Features

<table>
<tr>
<td width="50%">

### 🛡️ Authentication
- **LBPH Algorithm** - Local Binary Patterns Histograms
- **Confidence Threshold** - Prevents false positives
- **Multi-Frame Verification** - 3 consecutive matches required
- **Real-Time Processing** - Instant face detection

</td>
<td width="50%">

### 🚨 Protection
- **Intruder Detection** - Automatic unknown person alerts
- **Audio Warnings** - Beep sound + voice notification
- **Visual Alerts** - Red rectangle indicators
- **Quick Lock** - Immediate security restoration

</td>
</tr>
</table>

---

## 📸 Screenshots

<div align="center">

### 🔒 Lock Screen Interface

*Modern mobile-inspired design with real-time clock and battery status*

---

### 📸 Camera Authentication

*Live camera feed with face detection and visual feedback*

---

### 🚀 Desktop Launcher

*Fullscreen app grid with voice control capabilities*

</div>

---

## 🎯 Key Improvements

### ✨ Enhanced from Original Version

| Feature | Before | After |
|---------|--------|-------|
| 🔓 **Unlock Method** | Automatic detection | Button-based unlock |
| 🖥️ **Lock Screen** | Basic interface | Mobile-like with time/date/battery |
| 📸 **Camera Feed** | No preview | Live video feedback |
| 🚨 **Intruder Alerts** | None | Sound + voice warnings |
| 🚀 **App Launcher** | Limited apps | 12+ apps with modern grid |
| 🎤 **Voice Control** | Not available | Full voice command support |
| 🎨 **Design** | Basic | Premium UI/UX throughout |
| 🪟 **Window Controls** | Fullscreen only | Windowed mode with controls |

---

## 🐛 Troubleshooting

<details>
<summary><b>📷 Camera Not Working</b></summary>

**Solutions:**
1. Check camera permissions in Windows Settings
2. Ensure no other application is using the camera
3. Try changing camera index in code:
   ```python
   # In camera_auth_window.py
   self.cap = cv2.VideoCapture(0)  # Try 0, 1, or 2
   ```
4. Update camera drivers
5. Test camera with Windows Camera app first

</details>

<details>
<summary><b>👤 Face Not Recognized</b></summary>

**Solutions:**
1. **Retrain Face Model:**
   ```bash
   python create_face_data.py
   python train_face.py
   ```
2. **Adjust Confidence Threshold** (in `camera_auth_window.py`):
   ```python
   if confidence < 70:  # Increase from 60 to 70
   ```
3. **Improve Lighting** - Ensure face is well-lit
4. **Face Position** - Look directly at camera
5. **Remove Obstructions** - No glasses, hats, or masks
6. **Collect More Samples** - Increase training images

</details>

<details>
<summary><b>🎨 Icons Not Showing</b></summary>

**Solutions:**
1. **Regenerate Icons:**
   ```bash
   python create_icons.py
   ```
2. **Check Directory:**
   ```bash
   # Ensure ui/icons/ exists
   dir ui\icons
   ```
3. **Emoji Fallbacks** - System will display emoji if icons missing
4. **Manual Icon Addition** - Place PNG files in `ui/icons/`

</details>

<details>
<summary><b>🎤 Voice Commands Not Working</b></summary>

**Solutions:**
1. Check microphone permissions
2. Ensure `pyttsx3` is installed correctly
3. Speak clearly and close to microphone
4. Check Windows speech recognition settings
5. Verify microphone is set as default input device

</details>

<details>
<summary><b>⚡ Performance Issues</b></summary>

**Solutions:**
1. **Reduce Camera Resolution** (in `camera_auth_window.py`):
   ```python
   self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
   self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
   ```
2. **Close Background Applications**
3. **Update Graphics Drivers**
4. **Disable Animations** (if needed)

</details>

---

## 📚 Documentation

- 📖 [Quick Start Guide](QUICK_START.md) - Get started in 5 minutes
- 🔧 [Troubleshooting Guide](TROUBLESHOOTING.md) - Common issues & fixes
- 🪟 [Window Controls](WINDOW_CONTROLS.md) - Window management details
- 📝 [Changelog](CHANGES.md) - Version history and updates
- 🆓 [API Documentation](API_FREE_CONFIRMED.md) - No API keys required

---

## 💡 Tips for Best Results

<div align="center">

| 💡 Tip | 📝 Description |
|--------|----------------|
| 🌞 **Good Lighting** | Ensure face is well-lit from the front |
| 📸 **Camera Quality** | Use a decent quality webcam (720p+) |
| 👤 **Face Position** | Look directly at camera during training |
| 🎯 **Multiple Angles** | Capture face from slight variations |
| 🔄 **Regular Retraining** | Update model if appearance changes |
| 🎨 **Clean Background** | Avoid cluttered backgrounds during training |

</div>

---

## 🛣️ Roadmap

### 🚀 Planned Features

- [ ] 🔐 Multi-user support
- [ ] 📱 Mobile app integration
- [ ] 🌐 Web dashboard
- [ ] 📊 Usage analytics
- [ ] 🔔 Notification system
- [ ] 🎭 Mask detection
- [ ] 🌙 Night mode optimization
- [ ] 🔊 Custom voice commands
- [ ] 📸 Intruder photo capture
- [ ] ☁️ Cloud backup for face data

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. 🍴 Fork the repository
2. 🌿 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🔀 Open a Pull Request

---

## 📄 License

This project is created for **educational purposes**. Feel free to use and modify for learning and personal projects.

---

## 🙏 Acknowledgments

<div align="center">

### Built With Amazing Technologies

[![OpenCV](https://img.shields.io/badge/OpenCV-Face_Recognition-5C3EE8?style=flat-square&logo=opencv)](https://opencv.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-Modern_UI-1f538d?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)
[![Python](https://img.shields.io/badge/Python-Core_Language-3776AB?style=flat-square&logo=python)](https://www.python.org/)
[![pyttsx3](https://img.shields.io/badge/pyttsx3-Voice_Synthesis-orange?style=flat-square)](https://pyttsx3.readthedocs.io/)

### Special Thanks

- 🎯 **OpenCV Community** - For powerful computer vision tools
- 🎨 **CustomTkinter** - For beautiful modern UI components
- 🐍 **Python Community** - For excellent libraries and support
- 💡 **Contributors** - For ideas and improvements

</div>

---

<div align="center">

## ⭐ Star This Repository

If you find this project useful, please consider giving it a star! ⭐

### 📬 Contact & Support

Have questions or suggestions? Feel free to reach out!

[![GitHub Issues](https://img.shields.io/badge/GitHub-Issues-red?style=for-the-badge&logo=github)](https://github.com/ayshathsana8472/AI-Face-Unlock-System-Project/issues)
[![GitHub Discussions](https://img.shields.io/badge/GitHub-Discussions-green?style=for-the-badge&logo=github)](https://github.com/ayshathsana8472/AI-Face-Unlock-System-Project/discussions)

---

### 💖 Made with Love using AI and Python

**AI Face Unlock System** © 2026

*Secure your digital life with the power of AI* 🚀

---

[![forthebadge](https://forthebadge.com/images/badges/built-with-love.svg)](https://forthebadge.com)
[![forthebadge](https://forthebadge.com/images/badges/made-with-python.svg)](https://forthebadge.com)
[![forthebadge](https://forthebadge.com/images/badges/powered-by-coffee.svg)](https://forthebadge.com)

</div>
