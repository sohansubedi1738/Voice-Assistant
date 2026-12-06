import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
if __name__ == "__main__":
    speak("HI SIR....")
    while True:
        #Listen for the wake word Dost
        #obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source,timeout=5, phrase_time_limit=10)
            r.pause_threshold = 2

        # recognize speech using Google Speech Recognition
        print("Recognizing...")
        try:
            command = r.recognize_google(audio)
            print("You said: " + command)
        except Exception as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
