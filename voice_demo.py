"""Optional local text-to-speech helper. Microphone speech recognition is hardware/OS dependent."""
import pyttsx3

def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak("Hello. This is the HR and IT helpdesk voice demo.")
