"""This program required good internet connection because in this I use recognize_google which requires internet
    to process audio."""
import win32com.client # or pyttsx3
import datetime
import pyautogui as pg
import cv2
import wikipedia as wiki
import webbrowser as wb
import speech_recognition as sr
import os
import requests
import pyjokes
import random
import assistant_info
from plyer import notification as nt

speaker = win32com.client.Dispatch("SAPI.SpVoice")
voices=speaker.GetVoices()  # to get voices present inside computer
# set voice to change the voice
voice_index = 1 #set 0 for male voice and 1 for female voice
speaker.Voice = voices.Item(voice_index) #it will set the voices

def speak(audio):
    """This function is use to speak the parameter passes to it during execution. """
    speaker.Speak(audio)

def randomnum():
    """This function will randomly """
    lst=[0,3,4,5]
    num=random.choice(lst)
    return num

def greet():
    """This function is use to greet at starting of program. """
    hour=datetime.datetime.now().hour
    if 0<=hour<12:
        print("Good Morning Boss, How may I help you ?\n")
        speak(" Good Morning Boss")
    elif 12<=hour<17:
        print("Good Afternoon Boss, How may I help you ?\n")
        speak(" Good Afternoon Boss")
    else:
        print("Good Evening Boss, How may I help you ?\n")
        speak(" Good Evening Boss")
    speak("How may I help you ?")

def speechtotext():
    """ This function will perform task and return query means speech to text """
    mic=sr.Recognizer()
    #used to capture audio form microphone.
    with sr.Microphone() as source:
        print("Listening Sir....")
        mic.phrase_threshold=0.2
        mic.pause_threshold=0.9
        mic.energy_threshold=200
        mic.adjust_for_ambient_noise(source)
        audio=mic.listen(source) #use to listen audio through microphone and saving in audio variable
    try:
        print("Recognizing....")
        query = mic.recognize_google(audio) #convert speech to text
        print(f"Task:{query}")
    except Exception as e:
        print("Please Say that again...\n")
        speak("Please Say that again")
        return "None"
    return query

def weather(city):
    """This function will give me the weather forcast of specified city"""
    API_KEY = assistant_info.api_key #I could not provide api_key so if you want you can create your own ,I store this api key in my other module and import it here
    BASE_URL = "http://api.weatherapi.com/v1/forecast.json"
    weather_url = f"{BASE_URL}?key={API_KEY}&q={city}&days=3&aqi=no&alerts=no"
    response = requests.get(weather_url).json()
    if city !="none":
        try:
            current_temp = response["current"]["temp_c"]
            humidity = response["current"]["humidity"]
            condition = response["current"]["condition"]["text"]
            print(f"🌤 Condition: {condition}")
            print(f"🌡 Temperature: {current_temp}°C")
            print(f"💧 Humidity: {humidity}%")
            if current_temp >=45:
                speak(f"Its to hot outside sir with a temperature of {current_temp}°C")

            speak(f" sir The weather in {city} is {condition} with a temperature of {current_temp} degrees Celsius and  Humidity of {humidity} percentage")
        except Exception as ex:
            speak(f"I could not able to fetch weather of {city}.")

def photoclicker():
    """ This function will open the camera and click the photo on the countdown of 3 and stored as captueredimage"""
    """I dont know why my camera is not opening during running of this function, but it click the photo and save it."""
    try:
        speak("opening camera")
        camera = cv2.VideoCapture(0)
        speak("taking photo in ")
        for i in range(3, 0, -1):
            speak(i)
            if not i==1:
                pg.sleep(1)
        speak("say cheese....")
        ret, picture = camera.read() #returns two values one is (True or false) OR actual photo
        if ret:
            photo_path = assistant_info.photopath
            cv2.imwrite(photo_path, picture)
            speak("Photo saved")
        else:
            speak("Failed to capture image.")
        camera.release()
        cv2.destroyAllWindows()

    except Exception:
        speak("sorry sir,I could not able to fetch the camera")

if __name__=="__main__":
    #to greet the user
    greet()
    """This function is going to perform some query not all but some task can it perform"""
    """like current time,searching information on google or wikipedia(need to mention keywords like google or wikipedia),
    opening youtube,opening google ,opening vs code if it present in your machine , change voice to male or female,
     asking assistant how is she or he """

    while True:
        query=speechtotext().lower()
        match query:
            # task 1
            case query if "wikipedia" in query:
                speak("Searching in wikipedia..")
                query = query.replace("wikipedia", " ")
                result = wiki.summary(query, sentences=3)
                print(result)
                speak("According to Wikipedia")
                speak(audio=result)
            # task 2
            case query if "change voice" in query or "change the voice" in query :
                if voice_index==1:
                    voice_index = 0
                    speak("changing voice")
                    speaker.Voice = voices.Item(voice_index)  # it will set the voices to jarvis
                    speak("Voice change to Jarvis")
                    print("Hello \"Boss\", How may I help you?")
                    speak("Hello\"Boss\", How may I help you?")
                elif voice_index==0:
                    voice_index=1
                    speak("changing voice")
                    speaker.Voice = voices.Item(voice_index)  # it will set the voices to friday
                    speak("Voice change to friday")
                    print("Hello \"Boss\", How may I help you?")
                    speak("Hello\"Boss\", How may I help you?")

            # task 3
            case query if "search" in query or "find" in query or "information" in query:
                search_query = query.replace("search", "").strip()
                google_url = f"https://www.google.com/search?q={search_query}"
                wb.open(google_url)
                speak(f"Searching Google for {search_query}")
            # task 4
            case query if "open youtube" in query:
                youtube_query = query.replace("open youtube ", "").strip()
                youtube_url = f"https://www.youtube.com/search?q={youtube_query}"
                speak(f"Opening Youtube Sir for {youtube_query}")
                wb.open(youtube_url)
            # task 5
            case query if "open google" in query:
                speak("Opening Google Sir")
                wb.open("www.google.com")
            # task 6
            case query if "time" in query:
                current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
                print(f"Sir the current time is {current_time}")
                speak(f"Sir the current time is {current_time}")
            # task 7
            case query if "open vs code" in query:
                speak("Opening vs code")
                path = assistant_info.vs_path
                os.startfile(path)
            # task 8
            case query if "how are you" in query or "how r u" in query:
                speak("  I am functioning optimally Sir. All systems are green and standing by for your next command.")
            # task 9
            case query if "play music" in query:
                musicdirectory = assistant_info.music_path
                songs=os.listdir(musicdirectory)
                os.startfile(os.path.join(musicdirectory,songs[randomnum()]))
            # task-10
            case query if "weather" in query:
                 speak("sir specify me the location")
                 city=speechtotext().lower()
                 weather(city)
            #task-11
            case query if "spotify" in query:
                speak("opening spotify")
                os.system("spotify")
            #task-12
            case query if "joke" in query or "jokes" in query:
                joke=pyjokes.get_joke()
                print(joke)
                speak(joke)
            #task-13
            case query if "volume up" in query or "volumeup" in query  or "increase volume" in query:
                for i in range(10):
                    pg.press("volumeup")
                speak("volume has increased to 15 %")
            #task-14
            case query if "volume down" in query or "volumedown" in query or "decrease volume" in query:
                for i in range(10):
                    pg.press("volumedown")
                speak("volume has decreased to 15 %")
            #task-15
            case query if "open camera" in query or "click my photo" in query:
                photoclicker()
            #case-16
            case query if "add task" in query or "add new task" in query:
                task=query.replace("add task" or"add new task","")
                if task !="":
                    task=task.strip()
                    speak("task has been added in list to"+task)
                    with open("todo.txt", "a") as file :
                        file.write(task+".\n")
                else:
                    speak("please specify me again..")
            #task-17
            case query if "notification" in query or query in "notifications":
                with open("todo.txt", "r") as file:
                    tasks=file.read()
                    nt.notify(
                        title="Today's Task:",
                        message=tasks )
            
            # task-18_
            case query if "exit" in query or "quit" in query:
                speak(" understood Sir,The task has been successfully completed.")
                exit()