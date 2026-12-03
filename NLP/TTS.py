## 7. Convert Audio File to Text and Text File to Audio File

### Required Installation

# Run these commands in Command Prompt/Terminal:

# ```bash
# pip install nltk SpeechRecognition gTTS pyaudio
# ```

# If `pyaudio` gives an installation error, you can use:

# ```bash
# pip install pipwin
# pipwin install pyaudio
# ```

# ### Python Program

# ```python
# Python Program to:
# 1. Convert Audio File to Text
# 2. Convert Text File to Audio

import nltk
import speech_recognition as sr
from gtts import gTTS

# Download NLTK resource
nltk.download('punkt')
nltk.download('punkt_tab')

# ------------------------------------------------
# Given Text
# ------------------------------------------------

text = "Jatiya Kabi Kazi Nazrul Islam University (JKKNIU) is a premier public university in Trishal, Mymensingh, established in 2006."

# ------------------------------------------------
# PART A: AUDIO FILE TO TEXT
# ------------------------------------------------

print("========== AUDIO TO TEXT ==========")

audio_file = "input.wav"

recognizer = sr.Recognizer()

try:
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    result = recognizer.recognize_google(audio)

    print("Converted Text:")
    print(result)

except Exception as e:
    print("Error:", e)


# ------------------------------------------------
# PART B: TEXT FILE TO AUDIO
# ------------------------------------------------

print("\n========== TEXT TO AUDIO ==========")

# Create a text file
with open("input.txt", "w", encoding="utf-8") as file:
    file.write(text)

# Read text from file
with open("input.txt", "r", encoding="utf-8") as file:
    text_from_file = file.read()

print("Text from file:")
print(text_from_file)

# Convert text to speech
tts = gTTS(text=text_from_file, lang='en', slow=False)

# Save audio file
tts.save("output.mp3")

print("\nAudio file created successfully: output.mp3")
# ```

# ### Input Files

# Keep an audio file named:

# ```text
# input.wav
# ```

# in the same folder as the Python program.

# The program automatically creates:

# ```text
# input.txt
# output.mp3
# ```

# ### Expected Output

# ```text
# ========== AUDIO TO TEXT ==========

# Converted Text:
# Jatiya Kabi Kazi Nazrul Islam University is a premier public university
# in Trishal, Mymensingh, established in 2006.

# ========== TEXT TO AUDIO ==========

# Text from file:
# Jatiya Kabi Kazi Nazrul Islam University (JKKNIU) is a premier public
# university in Trishal, Mymensingh, established in 2006.

# Audio file created successfully: output.mp3
# ```

# ### Explanation

# **Audio → Text:** `SpeechRecognition` captures the speech from `input.wav` and uses Google's speech-recognition service to convert it into text.

# **Text → Audio:** `gTTS` (Google Text-to-Speech) converts the text from `input.txt` into an MP3 audio file.

# **NLTK:** NLTK is included for the NLP toolkit setup; the actual speech conversion is performed by `SpeechRecognition` and `gTTS`.
