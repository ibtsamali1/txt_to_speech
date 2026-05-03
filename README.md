# 🎤🔊 Speech AI - Complete Speech-to-Text & Text-to-Speech Solution

## 📋 Project Summary

**ConvertIn** is a comprehensive desktop application that provides both **Speech-to-Text (STT)** and **Text-to-Speech (TTS)** capabilities in a single, user-friendly interface. The application supports **20 languages**, offers enhanced accuracy with noise filtering, and provides adjustable speech speed and volume controls. Built with a modern dark-themed GUI, it's designed for easy transcription, voice output, and multilingual support.

---

## ✨ Key Features

- ✅ **Speech-to-Text Conversion** - Convert spoken words to text with high accuracy
- ✅ **Text-to-Speech Conversion** - Convert written text to natural-sounding audio
- ✅ **20 Language Support** - English (4 variants), Spanish, French, German, Italian, Portuguese, Chinese, Japanese, Korean, Arabic, Hindi, Russian, Turkish, Urdu, Bengali, Tamil, and Telugu
- ✅ **Enhanced Accuracy Mode** - Advanced noise filtering for better speech recognition
- ✅ **Adjustable Speech Speed** - Control playback speed (80-250 WPM)
- ✅ **Volume Control** - Adjust output volume (0-100%)
- ✅ **Dark-Themed GUI** - Modern, comfortable interface for extended use
- ✅ **Real-time Status Updates** - Clear feedback on processing status
- ✅ **Multi-threaded Processing** - Non-blocking UI during recognition/conversion

---

## 🛠️ Tech Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Language** | Python | 3.8+ | Core application |
| **GUI Framework** | Tkinter | Built-in | Desktop user interface |
| **Speech Recognition** | SpeechRecognition | 3.10.0 | Convert speech to text |
| **Text-to-Speech** | Google Text-to-Speech (gTTS) | 2.4.0 | Convert text to speech |
| **Audio Input** | PyAudio | 0.2.13 | Microphone access |

---

## 📦 Module Details & Why Each is Used

### **Core Modules**

#### 1. **SpeechRecognition (3.10.0)**
   - **Purpose**: Captures audio from microphone and converts speech to text
   - **Why Used**: Industry-standard library with Google API support
   - **Key Features**: 
     - Real-time audio capture from microphone
     - Ambient noise adjustment for accuracy
     - Support for multiple languages
     - Timeout and phrase time limit configurations
   - **Usage in App**: Powers the "🎤 Record" button for converting speech to text

#### 2. **gTTS - Google Text-to-Speech (2.4.0)**
   - **Purpose**: Converts written text to natural-sounding speech using Google's API
   - **Why Used**: 
     - Highest quality audio output
     - Supports 20+ languages needed for the app
     - No local resource requirements
     - Adjustable speech speed (normal/slow)
   - **Usage in App**: Powers the "🔊 Play" button for converting text to speech

#### 3. **PyAudio (0.2.13)**
   - **Purpose**: Provides microphone interface for real-time audio input
   - **Why Used**: Cross-platform audio I/O with direct hardware access
   - **Key Features**: Low-latency microphone capture
   - **Usage in App**: Required by SpeechRecognition module for microphone access

### **UI Framework**

#### 4. **Tkinter (Built-in)**
   - **Purpose**: Creates the desktop GUI application
   - **Why Used**: Python's standard GUI library, no external dependencies
   - **Components Used**:
     - `ttk` - Modern combobox for language selection
     - `scrolledtext` - Text display with scrolling
     - `messagebox` - User notifications
   - **Usage in App**: Entire user interface (buttons, sliders, text area, labels)

### **Standard Library Modules**

- **os** - File and system operations for temporary MP3 files
- **sys** - System exit handling
- **tempfile** - Temporary file creation for MP3 storage
- **platform** - Cross-platform system detection (Windows/macOS/Linux)
- **threading** - Non-blocking UI operations during processing
- **time** - Timing and delays

---

## 🚀 Getting Started

### **System Requirements**

- **OS**: Windows, macOS, or Linux
- **Python**: Version 3.8 or higher
- **Microphone**: Required for speech recognition
- **Internet Connection**: Required for Google Speech Recognition and gTTS
- **Storage**: ~500MB for dependencies

### **Installation Steps**

#### **Step 1: Navigate to Project Directory**
```bash
cd d:\txt_to_speech
```

#### **Step 2: Create a Virtual Environment** (Recommended)
```bash
python -m venv venv
```

**Activate Virtual Environment:**
- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

#### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

#### **Step 4: Verify Installation**
```bash
python -c "import speech_recognition; import gtts; import tkinter; print('✅ All dependencies installed!')"
```

### **Running the Application**

```bash
python speech_ai_final.py
```

The GUI window will open with a dark theme interface featuring:
- 🌍 Language selection dropdown
- ⚡ Speech speed and 🔈 volume controls
- 🎤 Record button (Speech-to-Text)
- 🔊 Play button (Text-to-Speech)
- 🗑️ Clear button (Reset text area)

---

## 📖 Usage Guide

### **Speech-to-Text (Recording)**

1. **Select Language**: Choose your preferred language from the dropdown menu
2. **Optional**: Check "Enhanced Accuracy Mode" for noisy environments
3. **Record**: Click the **🎤 Record** button
4. **Speak**: Speak clearly into your microphone
5. **Result**: Recognized text will appear in the text display area

**Tips for Best Accuracy:**
- Speak at a normal pace
- Minimize background noise
- Keep microphone at 6-12 inches from mouth
- Speak as clearly as possible

### **Text-to-Speech (Playback)**

1. **Enter Text**: Type or paste text into the text display area
2. **Select Language**: Choose the language for speech output
3. **Adjust Speed**: Use the speed slider (80-250 WPM)
4. **Adjust Volume**: Set volume level (0-100%)
5. **Play**: Click the **🔊 Play** button
6. **Listen**: Audio will play through your speakers

### **Additional Controls**

- **⚡ Speech Speed**: Drag slider from 80-250 WPM (slower for complex content)
- **🔈 Volume**: Drag slider from 0-100% (adjust for your environment)
- **🗑️ Clear**: Clears all text from the display area
- **Status Bar**: Shows real-time processing status and feedback

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Microphone not detected** | Ensure microphone is connected and set as default input device |
| **"No speech detected"** | Speak louder, reduce background noise, speak closer to microphone |
| **"Could not understand audio"** | Enable Enhanced Accuracy Mode, reduce ambient noise, speak clearly |
| **Internet connection error** | Check internet connection (required for Google STT/TTS) |
| **PyAudio installation fails (Windows)** | Install Visual C++ Build Tools or use pre-built wheels |
| **No audio output** | Check speaker/headphone volume and connection |
| **Application freezes** | Ensure multi-threading is working; restart the application |

### **Platform-Specific Setup**

#### **Windows**
- If PyAudio fails, use: `pip install pipwin` then `pipwin install pyaudio`
- Ensure microphone is set as default device in Sound Settings

#### **macOS**
- Install portaudio first: `brew install portaudio`
- Grant microphone permission in System Preferences > Security & Privacy

#### **Linux**
- Ubuntu/Debian: `sudo apt-get install portaudio19-dev python3-dev`
- Fedora: `sudo dnf install portaudio-devel python3-devel`

---

## 📝 License

This project is provided as-is for educational and personal use.

---

## 💡 Future Enhancement Ideas

- Batch processing for multiple files
- Custom voice profiles and accents
- Audio file upload for STT (instead of just microphone)
- Export to various audio formats (WAV, OGG, etc.)
- Real-time transcription captions
- Sentiment analysis on transcribed text
- Offline speech recognition (using Sphinx)

---

## 🤝 Support

For issues or questions, ensure:
- All dependencies are correctly installed (`pip list`)
- Internet connection is stable and active
- Microphone permissions are granted in OS settings
- Python version is 3.8 or higher (`python --version`)
- No other applications are using the microphone

---

**Built with ❤️ using Python, Tkinter, and AI-powered Speech APIs**
