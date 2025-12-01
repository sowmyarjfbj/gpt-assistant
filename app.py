from openai import OpenAI
from apikey import api_data 
import speech_recognition as sr
import pyttsx3
import webbrowser
import sounddevice as sd
import numpy as np

# OpenAI setup
Model = "gpt-4o"
client = OpenAI(api_key=api_data)

def Reply(question):
    completion = client.chat.completions.create(
        model=Model,
        messages=[
            {'role': "system", "content": "You are a helpful assistant"},
            {'role': 'user', 'content': question}
        ],
        max_tokens=200
    )
    answer = completion.choices[0].message.content
    return answer

# Text-to-speech setup
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

speak("Hello, how are you?")

# Voice input using sounddevice
def takeCommand():
    r = sr.Recognizer()
    print("Listening .......")
    # Record 5 seconds of audio from default mic
    duration = 5  
    sample_rate = 16000
    audio_data = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()  # Wait until recording is finished
    audio_bytes = audio_data.tobytes()
    audio = sr.AudioData(audio_bytes, sample_rate, 2)

    try:
        print("Recognizing ....")
        query = r.recognize_google(audio, language='en-in')
        print(f"User Said: {query}\n")
    except Exception:
        print("Say that again .....")
        return "None"
    return query

# Main loop
if __name__ == '__main__':
    while True:
        query = takeCommand().lower()
        if query == 'none':
            continue

        ans = Reply(query)
        print(ans)
        speak(ans)

        if "open youtube" in query:
            webbrowser.open('https://www.youtube.com')
        if "open google" in query:
            webbrowser.open('https://www.google.com')

        if any(word in query for word in ["bye", "exit", "quit", "stop"]):
            speak("Goodbye!")
            break
