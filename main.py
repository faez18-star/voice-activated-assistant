import speech_recognition as sr
import pyttsx3
from datetime import datetime
def speak(text):
    engine=pyttsx3.init()
    engine.setProperty("rate",150)
    engine.say(text)
    engine.runAndWait()
def get_audio():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("speak none")
        audio=r.listen(source)
        try:
            command=r.recognise_google(audio)
            print("you said",command)
            return command.lower()
        except sr.UnknownValueError:
            print("could not understand")
        except sr.RequestError:
            print("error")
    return ""
def respond_(command):
    if "hello" in command:
        speak("hi there")
    elif "time" in command: 
        now=datetime.now()
        speak("the time is",now)
    elif "exit" in command:
        speak ("goodbye")
        return False
    else:
        speak("im not sure")
    return True
def main():
    speak("say something")
    while True:
        command=get_audio
        if command and not respond_(command):
            break
if __name__=="__main__":
    main()