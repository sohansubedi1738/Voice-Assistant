import speech_recognition as sr
import webbrowser
import win32com.client
import musiclibrary
import weather
speaker = win32com.client.Dispatch("SAPI.SpVoice")
def speak(text):
    speaker.Speak(text)
def process_command(command):
    print("Command received: " + command)
    if "open google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in command.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in command.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "weather in" in command.lower():
        city = command.lower().split("weather in ")[-1].strip()
        temperature, wind_speed, rain_probability = weather.get_weather(city)
        print(f"The current temperature in {city} is {temperature} degrees Celsius, with a wind speed of {wind_speed} kilometers per hour and a precipitation probability of {rain_probability} percent.")
        speak(f"The current temperature in {city} is {temperature} degrees Celsius, with a wind speed of {wind_speed} kilometers per hour and a precipitation probability of {rain_probability} percent.")
    elif command.lower().startswith("play"):
        song_name = command.lower().split(" ", 1)[1]
        if song_name in musiclibrary.music:
            link = musiclibrary.music.get(song_name)
            speak(f"Playing {song_name}")
            webbrowser.open(link)
        else:
            speak(f"Sorry, I don't have {song_name} in my music library.")
if __name__ == "__main__":
    speak("HI SIR")
    while True:

        r = sr.Recognizer()
        #Listen for the wake word Michael
        print("Listening for wake word...")
        try:
            with sr.Microphone() as source:
                        r.adjust_for_ambient_noise(source, duration=0.5)
                        audio = r.listen(source,timeout=5, phrase_time_limit=10)
            word = r.recognize_google(audio)
            if(word.lower() == "michael"):
                print("Wake word detected: " + word)
                speak("Yes sohan")
                #Listen for command
                with sr.Microphone() as source:
                    print("Michael is listening...")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    process_command(command)
        except Exception as e:
            print("Could not detect speech; {0}".format(e))
