#!/usr/bin/env python3
"""
Speech-to-Text and Text-to-Speech AI Application
Uses Google's API for both speech recognition and text-to-speech
"""

import speech_recognition as sr
from gtts import gTTS
import os
import sys
import tempfile
import platform
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class SpeechAIGUI:
    def __init__(self, root):
        """Initialize the GUI application"""
        self.root = root
        self.root.title("🤖 ConvertIn - Both Speech-to-Text & Text-to-Speech")
        self.root.geometry("950x750")
        self.root.configure(bg='#2b2b2b')
        
        self.recognizer = sr.Recognizer()
        
        # Supported languages (STT code, TTS code, Display name)
        self.languages = {
            'English (US)': ('en-US', 'en'),
            'English (UK)': ('en-GB', 'en'),
            'English (Australia)': ('en-AU', 'en'),
            'English (India)': ('en-IN', 'en'),
            'Spanish': ('es-ES', 'es'),
            'French': ('fr-FR', 'fr'),
            'German': ('de-DE', 'de'),
            'Italian': ('it-IT', 'it'),
            'Portuguese (Brazil)': ('pt-BR', 'pt'),
            'Chinese (Mandarin)': ('zh-CN', 'zh-CN'),
            'Japanese': ('ja-JP', 'ja'),
            'Korean': ('ko-KR', 'ko'),
            'Arabic': ('ar-SA', 'ar'),
            'Hindi': ('hi-IN', 'hi'),
            'Russian': ('ru-RU', 'ru'),
            'Turkish': ('tr-TR', 'tr'),
            'Urdu (Pakistan)': ('ur-PK', 'ur'),
            'Bengali': ('bn-IN', 'bn'),
            'Tamil': ('ta-IN', 'ta'),
            'Telugu': ('te-IN', 'te')
        }
        
        self.current_language = 'English (US)'
        self.is_processing = False
        # Using Google TTS for online text-to-speech
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg='#2b2b2b')
        title_frame.pack(pady=15)
        
        title_label = tk.Label(
            title_frame,
            text="🎤🔊 Speech AI - Complete Solution",
            font=('Arial', 24, 'bold'),
            bg='#2b2b2b',
            fg='white'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="✅ Speech-to-Text  |  ✅ Text-to-Speech  |  ✅ 20 Languages  |  ✅ High Accuracy",
            font=('Arial', 10),
            bg='#2b2b2b',
            fg='#00ff00'
        )
        subtitle_label.pack()
        

        
        # Settings Frame
        settings_frame = tk.LabelFrame(
            self.root,
            text="⚙️ Settings & Controls",
            font=('Arial', 11, 'bold'),
            bg='#2b2b2b',
            fg='white',
            relief=tk.FLAT,
            borderwidth=2
        )
        settings_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # Language Selection
        lang_frame = tk.Frame(settings_frame, bg='#2b2b2b')
        lang_frame.pack(pady=5, padx=10, fill=tk.X)
        
        lang_label = tk.Label(
            lang_frame,
            text="🌍 Language:",
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='white',
            width=15,
            anchor='w'
        )
        lang_label.pack(side=tk.LEFT, padx=5)
        
        self.lang_var = tk.StringVar(value=self.current_language)
        self.lang_dropdown = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=list(self.languages.keys()),
            state='readonly',
            width=25,
            font=('Arial', 10)
        )
        self.lang_dropdown.pack(side=tk.LEFT, padx=5)
        self.lang_dropdown.bind('<<ComboboxSelected>>', self.on_language_change)
        
        lang_help = tk.Label(
            lang_frame,
            text="← Works for BOTH speech recognition and voice output",
            font=('Arial', 9),
            bg='#2b2b2b',
            fg='#888888'
        )
        lang_help.pack(side=tk.LEFT, padx=10)
        
        # TTS Engine Selection - REMOVED (only Google TTS now)
        
        # Speed Control
        speed_frame = tk.Frame(settings_frame, bg='#2b2b2b')
        speed_frame.pack(pady=5, padx=10, fill=tk.X)
        
        speed_label = tk.Label(
            speed_frame,
            text="⚡ Speech Speed:",
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='white',
            width=15,
            anchor='w'
        )
        speed_label.pack(side=tk.LEFT, padx=5)
        
        self.speed_var = tk.IntVar(value=150)
        speed_scale = tk.Scale(
            speed_frame,
            from_=80,
            to=250,
            orient=tk.HORIZONTAL,
            variable=self.speed_var,
            bg='#2b2b2b',
            fg='white',
            highlightthickness=0,
            troughcolor='#444444',
            activebackground='#007acc',
            length=250
        )
        speed_scale.pack(side=tk.LEFT, padx=5)
        
        self.speed_value_label = tk.Label(
            speed_frame,
            text="150 WPM",
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='#00ff00',
            width=12
        )
        self.speed_value_label.pack(side=tk.LEFT, padx=5)
        self.speed_var.trace('w', self.update_speed_label)
        
        # Volume Control
        volume_frame = tk.Frame(settings_frame, bg='#2b2b2b')
        volume_frame.pack(pady=5, padx=10, fill=tk.X)
        
        volume_label = tk.Label(
            volume_frame,
            text="🔈 Volume:",
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='white',
            width=15,
            anchor='w'
        )
        volume_label.pack(side=tk.LEFT, padx=5)
        
        self.volume_var = tk.DoubleVar(value=0.9)
        volume_scale = tk.Scale(
            volume_frame,
            from_=0.0,
            to=1.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            variable=self.volume_var,
            bg='#2b2b2b',
            fg='white',
            highlightthickness=0,
            troughcolor='#444444',
            activebackground='#007acc',
            length=250
        )
        volume_scale.pack(side=tk.LEFT, padx=5)
        
        self.volume_value_label = tk.Label(
            volume_frame,
            text="90%",
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='#00ff00',
            width=12
        )
        self.volume_value_label.pack(side=tk.LEFT, padx=5)
        self.volume_var.trace('w', self.update_volume_label)
        
        # Accuracy Enhancement
        accuracy_frame = tk.Frame(settings_frame, bg='#2b2b2b')
        accuracy_frame.pack(pady=5, padx=10, fill=tk.X)
        
        self.enhance_audio_var = tk.BooleanVar(value=True)
        enhance_check = tk.Checkbutton(
            accuracy_frame,
            text="🎯 Enhanced Accuracy Mode (Better noise filtering for speech recognition)",
            variable=self.enhance_audio_var,
            font=('Arial', 10, 'bold'),
            bg='#2b2b2b',
            fg='white',
            selectcolor='#007acc',
            activebackground='#2b2b2b',
            activeforeground='white'
        )
        enhance_check.pack(side=tk.LEFT, padx=5)
        
        # Main content area - Minimal design
        content_frame = tk.Frame(self.root, bg='#2b2b2b')
        content_frame.pack(pady=8, padx=20, fill=tk.BOTH, expand=True)
        
        # Section 1: Speech to Text - Small button
        stt_section = tk.Frame(content_frame, bg='#2b2b2b')
        stt_section.pack(fill=tk.X, pady=2)
        
        stt_title = tk.Label(
            stt_section,
            text="📝 Ready to Record",
            font=('Arial', 9),
            bg='#2b2b2b',
            fg='#00ff00',
            anchor='w'
        )
        stt_title.pack(fill=tk.X)
        
        # Section 2: Text Display - Smaller
        text_section = tk.Frame(content_frame, bg='#2b2b2b')
        text_section.pack(fill=tk.BOTH, expand=True, pady=5)
        
        text_title = tk.Label(
            text_section,
            text="📄 TEXT",
            font=('Arial', 9),
            bg='#2b2b2b',
            fg='white',
            anchor='w'
        )
        text_title.pack(anchor='w', pady=(0, 2))
        
        self.text_display = scrolledtext.ScrolledText(
            text_section,
            height=6,
            font=('Arial Unicode MS', 11),
            wrap=tk.WORD,
            bg='#1e1e1e',
            fg='white',
            insertbackground='white',
            relief=tk.FLAT,
            padx=8,
            pady=8
        )
        self.text_display.pack(fill=tk.BOTH, expand=True)
        
        # Section 3: Text to Speech - Minimal
        tts_section = tk.Frame(content_frame, bg='#2b2b2b')
        tts_section.pack(fill=tk.X, pady=2)
        
        tts_title = tk.Label(
            tts_section,
            text="🔊 Audio",
            font=('Arial', 9),
            bg='#2b2b2b',
            fg='white',
            anchor='w'
        )
        tts_title.pack(fill=tk.X)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="✅ Ready",
            font=('Arial', 9),
            bg='#2b2b2b',
            fg='#00ff00',
            anchor='w'
        )
        self.status_label.pack(pady=3, padx=20, anchor='w')
        
        # Action Buttons - Compact
        button_frame = tk.Frame(self.root, bg='#2b2b2b')
        button_frame.pack(side=tk.BOTTOM, pady=10)
        
        # Speech to Text Button
        self.stt_button = tk.Button(
            button_frame,
            text="🎤 Record",
            command=self.speech_to_text_thread,
            font=('Arial', 10, 'bold'),
            bg='#007acc',
            fg='white',
            activebackground='#005a9e',
            activeforeground='white',
            relief=tk.RAISED,
            borderwidth=2,
            padx=15,
            pady=8,
            cursor='hand2',
            width=12
        )
        self.stt_button.pack(side=tk.LEFT, padx=5)
        
        # Text to Speech Button
        self.tts_button = tk.Button(
            button_frame,
            text="🔊 Play",
            command=self.text_to_speech_thread,
            font=('Arial', 10, 'bold'),
            bg='#28a745',
            fg='white',
            activebackground='#218838',
            activeforeground='white',
            relief=tk.RAISED,
            borderwidth=2,
            padx=15,
            pady=8,
            cursor='hand2',
            width=12
        )
        self.tts_button.pack(side=tk.LEFT, padx=5)
        
        # Clear Button
        self.clear_button = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_text,
            font=('Arial', 10, 'bold'),
            bg='#dc3545',
            fg='white',
            activebackground='#c82333',
            activeforeground='white',
            relief=tk.RAISED,
            borderwidth=2,
            padx=15,
            pady=8,
            cursor='hand2',
            width=10
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)
    
    def update_speed_label(self, *args):
        """Update speed label"""
        speed = self.speed_var.get()
        self.speed_value_label.config(text=f"{speed} WPM")
    
    def update_volume_label(self, *args):
        """Update volume label"""
        volume = self.volume_var.get()
        self.volume_value_label.config(text=f"{int(volume*100)}%")
    
    def on_language_change(self, event):
        """Handle language change"""
        self.current_language = self.lang_var.get()
        self.update_status(f"✅ Language set to: {self.current_language} (For BOTH features)", 'info')
    
    def update_status(self, message, status_type='info'):
        """Update status label"""
        colors = {
            'info': '#00ff00',
            'error': '#ff0000',
            'warning': '#ffaa00',
            'processing': '#00aaff'
        }
        self.status_label.config(text=message, fg=colors.get(status_type, '#00ff00'))
        self.root.update_idletasks()
    
    def speech_to_text_thread(self):
        """Run speech-to-text in a separate thread"""
        if self.is_processing:
            messagebox.showinfo("Please Wait", "Already processing. Please wait...")
            return
        thread = threading.Thread(target=self.speech_to_text)
        thread.daemon = True
        thread.start()
    
    def speech_to_text(self):
        """Convert speech to text with maximum accuracy"""
        if self.is_processing:
            return
        
        self.is_processing = True
        self.stt_button.config(state='disabled', bg='#555555')
        self.update_status("🎤 LISTENING... Speak clearly into your microphone NOW!", 'processing')
        
        try:
            with sr.Microphone() as source:
                # Enhanced noise reduction for better accuracy
                if self.enhance_audio_var.get():
                    self.update_status("🔧 Optimizing audio quality (Enhanced Mode ON)...", 'processing')
                    self.recognizer.adjust_for_ambient_noise(source, duration=2)
                    self.recognizer.energy_threshold = 4000
                    self.recognizer.dynamic_energy_threshold = True
                else:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                self.update_status("✅ READY! Speak clearly now... (Recording)", 'processing')
                
                # Listen for audio with extended time
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=30)
                
                self.update_status("🔄 Processing your speech with maximum accuracy...", 'processing')
                
                # Get language code
                stt_code, _ = self.languages[self.current_language]
                
                # Convert to text with best accuracy
                text = self.recognizer.recognize_google(audio, language=stt_code)
                
                # Display text
                self.text_display.delete(1.0, tk.END)
                self.text_display.insert(1.0, text)
                
                # For RTL languages (Arabic, Urdu)
                if stt_code in ['ar-SA', 'ur-PK']:
                    self.text_display.tag_configure("rtl", justify='right')
                    self.text_display.tag_add("rtl", 1.0, tk.END)
                
                self.update_status(f"✅ SUCCESS! Speech converted to text ({len(text)} characters)", 'info')
                messagebox.showinfo("Success", f"Speech recognized successfully!\n\n{len(text)} characters transcribed.")
                
        except sr.WaitTimeoutError:
            self.update_status("❌ No speech detected within 10 seconds", 'error')
            messagebox.showerror("Timeout", "No speech detected.\n\nTips:\n• Speak louder\n• Check microphone\n• Reduce background noise")
            
        except sr.UnknownValueError:
            self.update_status("❌ Could not understand the audio", 'error')
            messagebox.showerror("Recognition Failed", "Could not understand the audio.\n\nTips:\n• Speak more clearly\n• Reduce background noise\n• Speak closer to microphone\n• Try enabling Enhanced Accuracy")
            
        except sr.RequestError as e:
            self.update_status("❌ Internet connection error", 'error')
            messagebox.showerror("Connection Error", f"Could not connect to Google Speech Recognition.\n\nPlease check your internet connection.\n\nError: {e}")
            
        except Exception as e:
            self.update_status(f"❌ Error: {str(e)}", 'error')
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")
        
        finally:
            self.is_processing = False
            self.stt_button.config(state='normal', bg='#007acc')
    
    def text_to_speech_thread(self):
        """Run text-to-speech in a separate thread"""
        if self.is_processing:
            messagebox.showinfo("Please Wait", "Already processing. Please wait...")
            return
        thread = threading.Thread(target=self.text_to_speech)
        thread.daemon = True
        thread.start()
    
    def text_to_speech(self):
        """Convert text to speech with selected voice"""
        if self.is_processing:
            return
        
        self.is_processing = True
        self.tts_button.config(state='disabled', bg='#555555')
        
        try:
            text = self.text_display.get(1.0, tk.END).strip()
            
            if not text:
                messagebox.showwarning("No Text", "Please enter or speak some text first!")
                return
            
            # Always use Google TTS
            self.google_tts(text)
            
            messagebox.showinfo("Success", f"Text converted to speech!")
                
        except Exception as e:
            self.update_status(f"Error: {str(e)}", 'error')
            messagebox.showerror("Error", f"Text-to-speech failed:\n{str(e)}")
        
        finally:
            self.is_processing = False
            self.tts_button.config(state='normal', bg='#28a745')
    
    def google_tts(self, text):
        """Google TTS - Best quality, supports all languages"""
        self.update_status("🔄 Converting text to speech using Google TTS...", 'processing')
        
        _, tts_code = self.languages[self.current_language]
        
        # Adjust speed
        speed = self.speed_var.get()
        use_slow = speed < 120
        
        tts = gTTS(text=text, lang=tts_code, slow=use_slow)
        
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        temp_filename = temp_file.name
        temp_file.close()
        
        tts.save(temp_filename)
        
        self.update_status("🔊 Playing audio... Listen!", 'processing')
        
        if platform.system() == 'Windows':
            os.system(f'start {temp_filename}')
        elif platform.system() == 'Darwin':
            os.system(f'afplay {temp_filename}')
        else:
            os.system(f'mpg123 {temp_filename} 2>/dev/null || ffplay -nodisp -autoexit {temp_filename} 2>/dev/null')
        
        import time
        time.sleep(3)
        
        try:
            os.remove(temp_filename)
        except:
            pass
        
        self.update_status("✅ Speech completed! Audio played successfully.", 'info')
    
    
    def clear_text(self):
        """Clear the text display"""
        self.text_display.delete(1.0, tk.END)
        self.update_status("Text cleared", 'info')


def main():
    """Entry point of the application"""
    try:
        root = tk.Tk()
        app = SpeechAIGUI(root)
        root.mainloop()
    except KeyboardInterrupt:
        print("\n⚠️  Application interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
