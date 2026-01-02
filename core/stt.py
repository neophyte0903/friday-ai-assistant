from faster_whisper import WhisperModel
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

# Load the Whisper model
model = WhisperModel('base',compute_type="int8")

''' Record audio from the microphone and save it as a WAV file '''
def record_audio(duration=5, fs=16000):
    audio=sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()  # Wait until recording is finished
    write('input.wav', fs, audio)  # Save as WAV file
    return 'input.wav'

def speech_to_text(audio_file):
    segments, _ = model.transcribe('input.wav')
    return " ".join([segment.text for segment in segments]) # Combine all segments into a single string

#tst=record_audio()
#transcription = speech_to_text(tst)
#print("Transcription:", transcription)

