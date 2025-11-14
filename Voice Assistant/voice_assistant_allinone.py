import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes
import pywhatkit
import os
import time

# ------------------- SPEAK FUNCTION -------------------
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.say(text)
    engine.runAndWait()

# ------------------- LISTEN FUNCTION -------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        print("📝 Recognizing...")
        query = r.recognize_google(audio)
        print("You said:", query)
        return query.lower()

    except:
        speak("Sorry, I didn't catch that. Please repeat.")
        return ""

# ------------------- MAIN FUNCTION -------------------
def run_assistant():
    speak("Voice Assistant Activated. How can I help you?")

    while True:
        query = listen()

        if query == "":
            continue

        # ------------ EXIT ------------
        if "exit" in query or "stop" in query or "bye" in query:
            speak("Goodbye! Have a great day!")
            break

        # ------------ TIME ------------
        elif "time" in query:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time_now}")

        # ------------ DATE ------------
        elif "date" in query:
            date_today = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date_today}")

        # ------------ JOKE ------------
        elif "joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)

        # ------------ WIKIPEDIA ------------
        elif "wikipedia" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("No information found on Wikipedia.")

        # ------------ GOOGLE SEARCH ------------
        elif "search" in query:
            speak("Searching on Google")
            pywhatkit.search(query.replace("search", ""))

        # ------------ YOUTUBE PLAY ------------
        elif "play" in query:
            song = query.replace("play", "")
            speak(f"Playing {song} on YouTube")
            pywhatkit.playonyt(song)

        # ------------ OPEN WEBSITES ------------
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open instagram" in query:
            speak("Opening Instagram")
            webbrowser.open("https://instagram.com")

        # ------------ SYSTEM COMMANDS ------------
        elif "open notepad" in query:
            speak("Opening Notepad")
            os.system("notepad")

        elif "open calculator" in query:
            speak("Opening Calculator")
            os.system("calc")

        # ------------ FALLBACK ANSWER ------------
        else:
            speak("Sorry, I didn't understand that. Try another command.")

# ------------------- RUN ASSISTANT -------------------
run_assistant()
