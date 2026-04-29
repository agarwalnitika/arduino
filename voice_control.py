import speech_recognition as sr
import serial
import time
import pyttsx3

# Initialize serial connection to Arduino
arduino = serial.Serial(port='/dev/cu.usbmodem1101', baudrate=9600, timeout=.1)

# Initialize the recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()



def set_female_voice():
    """Set the TTS engine to use a female voice."""
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'female' in voice.name.lower():  # Adjust the condition based on your system's voice names
            engine.setProperty('voice', voice.id)
            return
    print("Female voice not found. Using default voice.")

def send_command(command):
    """Send command to Arduino."""
    arduino.write(bytes(command, 'utf-8'))
    time.sleep(0.05)

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

# Set the TTS engine to use a female voice
set_female_voice()

with sr.Microphone() as source:
    print("Say 'on' to turn on the LED or 'off' to turn it off.")
    speak("Hey, I am Jarvis. How may I help you today?")
    while True:
        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio).lower()
            print(f"Recognized command: {command}")
            if 'on' in command:
                send_command('1')
                speak("Turning on the LED.")
            elif 'off' in command:
                send_command('0')
                speak("Turning off the LED.")
            elif 'google' in command:
                speak('hey google' + command)
            else:
                print("Command not recognized. Please say 'on' or 'off'.")
        except sr.UnknownValueError:
            print("Could not understand audio. Please try again.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
