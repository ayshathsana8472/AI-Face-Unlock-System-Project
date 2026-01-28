# 🪟 Window Controls Guide

## ✅ **Window Controls Added!**

Your lock screen now has **full window controls** with two modes!

---

## 🎯 **Two Modes Available**

### 1. **Fullscreen Mode** (Default Lock Screen Experience)
- No window borders
- No title bar
- No minimize/maximize/close buttons
- True lock screen feel
- Press **ESC** or **F11** to exit fullscreen

### 2. **Windowed Mode** (With Controls)
- Window title: "🔒 AI Face Unlock System - Lock Screen"
- Top control bar with:
  - 🗕 **Minimize** button
  - 🗖 **Maximize/Restore** button
  - ✕ **Close** button
- Press **ESC** or **F11** to enter fullscreen

---

## 🔧 **How to Switch Modes**

### Method 1: Edit main.py (Permanent)
```python
# Open main.py and change this line:
FULLSCREEN_MODE = False  # Windowed mode with controls
# OR
FULLSCREEN_MODE = True   # Fullscreen mode (no controls)
```

### Method 2: Keyboard Shortcut (Temporary)
While the app is running:
- Press **ESC** to toggle fullscreen on/off
- Press **F11** to toggle fullscreen on/off

---

## 🎨 **Window Controls (Windowed Mode)**

### Top Control Bar:
```
┌─────────────────────────────────────────────────────────┐
│ 🔒 AI Face Unlock System    [ESC/F11]  🗕  🗖  ✕      │
└─────────────────────────────────────────────────────────┘
```

### Buttons:
- **🗕 Minimize** - Minimize window to taskbar
- **🗖 Maximize** - Toggle between maximized and normal size
- **✕ Close** - Exit the application
- **Hint** - "Press ESC or F11 for fullscreen"

---

## 📋 **Quick Reference**

| Action | Method |
|--------|--------|
| Start in Windowed Mode | Set `FULLSCREEN_MODE = False` in main.py |
| Start in Fullscreen | Set `FULLSCREEN_MODE = True` in main.py |
| Toggle Fullscreen | Press **ESC** or **F11** |
| Minimize Window | Click 🗕 button (windowed mode) |
| Maximize Window | Click 🗖 button (windowed mode) |
| Close Application | Click ✕ button (windowed mode) |

---

## 🎯 **Current Configuration**

### In main.py:
```python
FULLSCREEN_MODE = False  # Currently set to WINDOWED mode
```

This means:
✅ Window title visible
✅ Control buttons visible (minimize, maximize, close)
✅ Can press ESC/F11 to go fullscreen
✅ Easier to test and develop

---

## 💡 **Recommended Settings**

### For Development/Testing:
```python
FULLSCREEN_MODE = False  # Windowed mode
```
**Why?**
- Easy to close window
- Can minimize to work on other things
- Can see window title
- Better for debugging

### For Production/Real Lock Screen:
```python
FULLSCREEN_MODE = True  # Fullscreen mode
```
**Why?**
- True lock screen experience
- No distractions
- Professional look
- Immersive interface

---

## 🔄 **How It Works**

### Windowed Mode Features:
1. **Window Title**: Shows "🔒 AI Face Unlock System - Lock Screen"
2. **Control Bar**: Dark blue bar at top with buttons
3. **Minimize**: Hides window to taskbar
4. **Maximize**: Fills screen (but keeps title bar)
5. **Close**: Exits application completely
6. **ESC/F11**: Switches to fullscreen mode

### Fullscreen Mode Features:
1. **No Title Bar**: Clean, distraction-free
2. **No Borders**: Full screen coverage
3. **ESC/F11**: Switches to windowed mode
4. **Immersive**: Like a real lock screen

---

## 🎨 **Visual Comparison**

### Fullscreen Mode:
```
┌─────────────────────────────────────┐
│                                     │
│         ⏰ 12:14                    │
│    Tuesday, January 28, 2026        │
│                                     │
│      🔋 Battery: 85%                │
│                                     │
│      🔒 Device Locked               │
│                                     │
│   [🔓 Unlock with Face ID]          │
│                                     │
└─────────────────────────────────────┘
```

### Windowed Mode:
```
┌─────────────────────────────────────┐
│ 🔒 AI Face Unlock  [ESC] 🗕 🗖 ✕   │ ← Control Bar
├─────────────────────────────────────┤
│                                     │
│         ⏰ 12:14                    │
│    Tuesday, January 28, 2026        │
│                                     │
│      🔋 Battery: 85%                │
│                                     │
│      🔒 Device Locked               │
│                                     │
│   [🔓 Unlock with Face ID]          │
│                                     │
└─────────────────────────────────────┘
```

---

## 🚀 **Try It Now!**

### Test Windowed Mode:
```bash
# main.py is already set to FULLSCREEN_MODE = False
python main.py
```

You'll see:
✅ Window with title bar
✅ Control buttons (minimize, maximize, close)
✅ Can press ESC to toggle fullscreen

### Test Fullscreen Mode:
1. Change `FULLSCREEN_MODE = True` in main.py
2. Run `python main.py`
3. Press ESC to exit fullscreen

---

## 🎯 **Keyboard Shortcuts**

| Key | Action |
|-----|--------|
| **ESC** | Toggle fullscreen on/off |
| **F11** | Toggle fullscreen on/off |

---

## 📝 **Notes**

### Window Title:
- Shows in taskbar
- Shows in Alt+Tab switcher
- Shows in window title bar (windowed mode)
- Format: "🔒 AI Face Unlock System - Lock Screen"

### Control Buttons:
- Only visible in **windowed mode**
- Hidden in **fullscreen mode**
- Hover effects for better UX
- Close button turns red on hover

### Fullscreen Toggle:
- Works in **both modes**
- Instant switching
- Preserves window state
- Smooth transition

---

## 🎉 **Summary**

### What You Asked:
> "where is the window name and minimize quit option"

### What You Got:
✅ **Window title** - "🔒 AI Face Unlock System - Lock Screen"
✅ **Minimize button** - 🗕 (windowed mode)
✅ **Maximize button** - 🗖 (windowed mode)
✅ **Close button** - ✕ (windowed mode)
✅ **Fullscreen toggle** - ESC or F11 key
✅ **Two modes** - Fullscreen and Windowed
✅ **Easy configuration** - One line in main.py

---

## 🔧 **Current Setup**

Your system is now configured for **windowed mode** with all controls visible!

**Run it:**
```bash
python main.py
```

**You'll see:**
- Window title in title bar
- Control buttons (minimize, maximize, close)
- Hint: "Press ESC or F11 for fullscreen"

**Perfect for development and testing!** 🎉

---

*Enjoy your fully controllable lock screen!* 🪟✨
