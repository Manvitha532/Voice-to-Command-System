import speech_recognition as sr
import pyttsx3
import os

# Initialize recognizer and speaker
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except:
            print("Sorry, not understood")
            return ""

def execute_command(command):
    if "open notepad" in command:
        os.system("notepad")
    elif "open youtube" in command:
        os.system("start https://www.youtube.com")
    elif "hello" in command:
        speak("Hello! How can I help you?")
    else:
        speak("Command not recognized")

# Main loop
while True:
    command = listen()
    execute_command(command)
