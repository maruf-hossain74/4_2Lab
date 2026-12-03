# Automatic Speech Recognition (ASR): convert audio into text
# Install once:   pip install SpeechRecognition pyaudio
# (pyaudio is needed only for the microphone; WAV files work without it)
import sys
import speech_recognition as sr

recognizer = sr.Recognizer()


# ---------- 1. Transcribe a recorded audio file (WAV / AIFF / FLAC) ----------
def transcribe_file(path, language="en-US"):
    with sr.AudioFile(path) as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.record(source)          # read the whole file
    return recognize(audio, language)


# ---------- 2. Transcribe live speech from the microphone ----------
def transcribe_mic(language="en-US"):
    with sr.Microphone() as source:
        print("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Please speak now...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
    return recognize(audio, language)


# ---------- 3. Send the audio to the recognition engine ----------
def recognize(audio, language="en-US"):
    try:
        text = recognizer.recognize_google(audio, language=language)  # online
        print("Transcription:", text)
        return text
    except sr.UnknownValueError:
        print("Could not understand the audio.")
    except sr.RequestError as e:
        print("Service unavailable / no internet:", e)
    except sr.WaitTimeoutError:
        print("No speech detected (timeout).")
    return ""


# ---------- 4. Save the result ----------
def save_text(text, filename="transcription.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved to", filename)


if __name__ == "__main__":
    if len(sys.argv) > 1:                      # python asr.py sample.wav
        text = transcribe_file(sys.argv[1])
    else:                                      # python asr.py  -> microphone
        text = transcribe_mic()
    if text:
        save_text(text)
        print("Word count:", len(text.split()))