import speech_recognition as sr
from gtts import gTTS
import os
import io

from pydub import AudioSegment

def transcribe_audio(audio_data_bytes):
    r = sr.Recognizer()
    
    # Use pydub to convert potentially non-WAV data to WAV
    audio = AudioSegment.from_file(io.BytesIO(audio_data_bytes))
    wav_io = io.BytesIO()
    audio.export(wav_io, format="wav")
    wav_io.seek(0)

    with sr.AudioFile(wav_io) as audio_file:
        audio_data = r.record(audio_file)
        try:
            text = r.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "Could not understand audio"
        except sr.RequestError as e:
            return f"Error connecting to STT service: {e}"

def generate_tts(text: str, output_path: str):
    tts = gTTS(text=text, lang='en')
    tts.save(output_path)
    return output_path
