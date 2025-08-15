# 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

from os import walk, system, startfile
import os
import json
import platform
from speech_recognition import Recognizer, Microphone, UnknownValueError, RequestError
from pyttsx3 import init
from pyautogui import screenshot
from cv2 import imshow, VideoCapture, waitKey, imwrite, destroyAllWindows
from webbrowser import open_new_tab
from wikipedia import summary
from time import strftime, sleep
from requests import get
from termcolor import colored
from pyperclip import copy
from json import load, JSONDecodeError
import win32com.client
import openai
import subprocess


config = None  # Cache


def load_config():
    global config
    if config is None:
        with open("Legacy_config.json", "r") as f:
            config = load(f)
    return config


name = load_config().get("Name")
print(name)

def copy_to_clipboard(text):
    """Copy the provided text to the clipboard."""
    copy(text)


# Initialize the engine once
engine = init()


def speak(text):
    if name == "Legacy":
        engine = init("sapi5")
        voice = engine.getProperty("voices")
        engine.setProperty("voice", voice[1].id)
        engine.say(text)
        engine.runAndWait()
    elif name == "Legacy2" :
        engine = init("sapi5")
        voice = engine.getProperty("voices")
        engine.setProperty("voice", voice[0].id)
        engine.say(text)
        engine.runAndWait()
    elif name == "Legacy3" :
        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        speaker.Speak(text)
    else:
        engine = init("sapi5")
        voice = engine.getProperty("voices")
        engine.setProperty("voice", voice[1].id)
        engine.say(text)
        engine.runAndWait()


def news():
    main_url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=c7bad203865d49ef9e930959f84488ea"
    main_page = get(main_url).json()
    article = main_page["articles"]
    head = []
    num = ["first", "second", "third"]
    for ar in article:
        head.append(ar["title"])
    for i in range(len(num)):
        print(f"\nToday's {num[i]} news is :")
        print(colored(f"{head[i]}", "yellow"))
        speak(f"\nToday's {num[i]} news is : \n{head[i]}")


def FindFolder(query):
    query = query.split("find ")[-1].split(" folder")[0]
    if "the" in query:
        query = query.split("the ")[-1]

    def find_folder(folder_name):
        folder_name = folder_name.lower()  # Convert the folder name to lowercase
        system_type = platform.system()

        if system_type == "Windows":
            # Get all available drives (C, D, etc.) on Windows
            drives = [
                f"{chr(d)}:\\" for d in range(65, 91) if os.path.exists(f"{chr(d)}:\\")
            ]
            # Move C:\ to the end of the list if present
            if "C:\\" in drives:
                drives.remove("C:\\")
                drives.append("C:\\")
        else:
            # For Unix-based systems, start from the root '/'
            drives = ["/"]

        for drive in drives:
            speak(f"Searching in {drive.split(':')[0]}...")
            for root, dirs, files in walk(drive):
                for dir_name in dirs:
                    if dir_name.lower() == folder_name:
                        folder_path = os.path.join(root, dir_name)
                        print(f"Folder found in {drive.split(':')[0]}: {folder_path}")
                        return folder_path
            print(f"Folder not found in {drive.split(':')[0]}.")

        return None

    def write_to_config(folder_path, config_path="Legacy_config.json", query=query):
        # Load or create the config file
        config = {}
        query = query.replace(" ", "-")
        if os.path.exists(config_path):
            with open(config_path, "r") as file:
                config = json.load(file)

        # Update the config with the folder path
        config[f"{query}-folder"] = folder_path

        # Write the updated config back to the file
        with open(config_path, "w") as file:
            json.dump(config, file, indent=4)

    folder_name = query

    folder_path = find_folder(folder_name)

    if folder_path:
        speak(f"Folder found")
        write_to_config(folder_path)
        print(f"Folder path written to Legacy_config.json")
    else:
        speak("Folder not found on any drive.")


def get_openai_response(prompt):
    try:
        try:
            openai.api_key = load_config().get("api_key")
            models = "gpt-4o-mini"
            response_text = " "
            response = openai.chat.completions.create(
                model=models,
                messages=[{"role": "user", "content": f"{prompt}"}],
                stream=True,
            )
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    response_text = response_text + chunk.choices[0].delta.content

        except:
            openai.api_key = load_config().get("reserved_api_key")
            models = "gpt-4o-mini"
            response_text = " "
            response = openai.chat.completions.create(
                model=models,
                messages=[{"role": "user", "content": f"{prompt}"}],
                stream=True,
            )
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    response_text = response_text + chunk.choices[0].delta.content
            
        return response_text
    except Exception as e:
        return str(e)


chatstr = ""


class MainThread:

    # def takeCommand(self):
    #     text = ""
    #     try:
    #         r = Recognizer()

    #         # Specify the correct device index for the microphone
    #         with Microphone(
    #             device_index=1
    #         ) as source:  # You can also try device_index=5
    #             print(colored("\nListening . . .", "green"))
    #             speak("Listening your command.")

    #             r.adjust_for_ambient_noise(
    #                 source
    #             )  # Adjust for noise in the environment
    #             audio = r.listen(source)

    #             # Convert speech to text using Google API
    #             try:
    #                 print("Recognizing your command . . .")
    #                 speak("Recognizing your command . . .")
    #                 text = r.recognize_google(audio)
    #             except UnknownValueError:
    #                 print("Sorry, could not understand your speech.")
    #             except RequestError as e:
    #                 print(f"Request error: {e}")
    #         print(colored(f"Command: {text}", "yellow"))
    #         return text.lower()
    #     except OSError as e:
    #         print(f"Microphone not accessible: {e}")

    def run(self):
        self.TaskExecution()

    def taskExecution(self, query):
        self.query = query

        def get_config_value(command):
            try:
                # Open and load the config.json file
                with open("Legacy_config.json", "r") as file:
                    config_data = load(file)

                # Replace spaces with hyphens in the command
                modified_command = command.replace(" ", "-")

                # Iterate over the keys in config.json and check if they are in the modified command
                for key in config_data:
                    if key in modified_command:
                        return key, config_data[key]

                return " "

            except FileNotFoundError:
                return "Legacy_config.json file not found."
            except JSONDecodeError:
                return "Error decoding the Legacy_config.json file."

        if not "None" in self.query or self.query:

            if "open camera" in self.query or "open the camera" in self.query:
                speak("Opening Camera.")
                cap = VideoCapture(0)

                if not cap.isOpened():
                    speak("Failed to open camera.")
                    return
                frame_count = 0
                update_interval = (
                    1  # Show image every 1 frames (Make Movement in Image Smooth)
                )

                while True:
                    ret, img = cap.read()
                    if not ret:
                        speak("Failed to capture image.")
                        break

                    if frame_count % update_interval == 0:
                        imshow("webcam", img)

                    frame_count += 1
                    k = waitKey(10)

                    if k == 27:  # Esc to exit
                        break
                    elif k == 13:  # Enter to capture image
                        timestamp = strftime("%Y%m%d-%H%M%S")
                        image_path = f"photo_{timestamp}.png"
                        imwrite(image_path, img)
                        print(f"Picture saved as {image_path}")
                        speak(f"Picture saved")

                cap.release()
                destroyAllWindows()

            if (
                "music" in self.query
                or "song" in self.query
                or "open youtube" in self.query
            ):
                speak("Opening youtube for you to play musics !")
                system("start https://www.youtube.com/")
                speak("You can search for any music here")

            if "message" in self.query :
                system("start https://web.whatsapp.com/")
                speak("Here you can send message.")

            if (
                "open google" in self.query
                or "open the google" in self.query
                or "according google" in self.query
                or "according the google" in self.query
            ):
                # speak("Sir! What should I search on google")
                # self.query = self.takeCommand().lower()
                # open_new_tab(f"https://www.google.com/search?q={self.query}")
                open_new_tab(f"https://www.google.com")

            if "open" in self.query and "web" in self.query:
                webname = self.query.replace(" ", "")
                webname = webname.split("open")[-1].split("web")[0]
                if "the" in webname:
                    webname = webname.split("the")[-1]
                open_new_tab(f"https://{webname}.com")

            if "hide" in self.query and "folder" in self.query:
                try:
                    path = get_config_value(self.query)
                    if path:
                        subprocess.run(f'attrib +h +s +r "{path[1]}"', shell=True)
                except:
                    print(colored(" ", "light_red"))
            
            if ("reveal" in self.query or "unhide" in self.query) and "folder" in self.query:
                try:
                    path = get_config_value(self.query)
                    if path:
                        subprocess.run(f'attrib -h -s -r "{path[1]}"', shell=True)
                except:
                    print(colored(" ", "light_red"))
            
            if "open" in self.query:
                try:
                    path = get_config_value(self.query)
                    print(path)
                    if path:
                        # speak(f"Opening {path[0]}")
                        startfile(path[1])
                except:
                    print(colored(" ", "light_red"))

            if (
                "according to wikipedia" in self.query
                or "according to the wikipedia" in self.query
            ):
                speak("give me a minute Sir!")
                self.query = self.query.replace("wikipedia", "")
                line = 3
                results = summary(self.query, sentences=line)
                print("", results)
                speak(f"According to my knowledge .....{results}")

            if "update" in self.query:
                speak("Please wait Sir. till I fetch the news.")
                news()

            if "shutdown" in self.query or "shut down" in self.query:
                speak("I am going to shutdown your pc")
                system("shutdown /s /t 1")

            if "restart" in self.query:
                speak("your pc is going to restart")
                system("shutdown /r  /t 1")

            if "sleep" and ("system" or "pc") in self.query:
                speak("your pc is going to sleep")
                system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

            if "wait" in self.query:
                speak("Im gona wait a minute.")
                sleep(60)

            if (
                "where are we" in self.query
                or "where am I" in self.query
                or "where we are" in self.query
                or "where I am" in self.query
            ):
                try:
                    speak("Lemme check? ")
                    ipAdd = get("https://api.ipify.org").text
                    url = "https://get.geojs.io/v1/ip/geo/" + ipAdd + ".json"
                    geo_request = get(url)
                    geo_data = geo_request.json()
                    city = geo_data["city"]
                    country = geo_data["country"]
                    print(
                        f"\nI am not sure , but I think we are in {city} city of {country} country"
                    )
                    speak(
                        f"I am not sure , but I think we are in {city} city of {country} country"
                    )

                except Exception as e:
                    speak(
                        f"sorry Sir. due to network issue , I am unable to find where we are now."
                    )
                    pass

            if "screenshot" in self.query:
                # speak("Please tell me the name of this screenshot Sir.")
                # self.query = self.takeCommand().lower()
                speak(
                    "Can you plese hold the screen for a second. I am going to take screenshot. "
                )
                sleep(3)
                image = screenshot()
                image.save(f"Screenshot.png")
                speak("Screenshot has been taken and saved in our main folder.")

            elif "help" in self.query:
                speak("You should check the home page.")
                print(
                    """
    ACCORDING TO WIKIPEDIA      ~ Search anything from wikipedia.
    UPDATE                      ~ To fetch daily news/updates.
    FIND FOLDER_NAME FOLDER     ~ Find any folder on your pc.
    OPEN FOLDER_NAME FOLDER     ~ Open any folder.
    OPEN WEBSITE_NAME WEBSITE   ~ Open any folder.
    SHUTDOWN                    ~ Shutdown your pc.
    SLEEP PC                    ~ Sleep your pc.
    RESTART                     ~ Restart your pc.
    OPEN CAMERA                 ~ To open camera.
    OPEN GOOGLE                 ~ Search anything from Google.
    TAKE SCREENSHOT             ~ To take screenshot.
    WHERE ARE WE                ~ To find your current location.
    WAIT                        ~ Assistant wait for a minute.
    SLEEP                       ~ Sleep your assistant.
    MUSIC                       ~ OPEN YOUTUBE TO PLAY MUSIC.
    """
                )

            if "find" in self.query and "folder" in self.query:
                speak("started Finding Folder . . .")
                results = FindFolder(self.query)

            if "ai" in self.query:
                results = get_openai_response(self.query)
                print(results)
                speak(results)

            if (
                not "open" in self.query
                and not "find" in self.query
                and not "help" in self.query
                and not "screenshot" in self.query
                and not "where" in self.query
                and not "shutdown" in self.query
                and not "restart" in self.query
                and not "sleep" in self.query
                and not "wait" in self.query
                and not "update" in self.query
                and not "according" in self.query
                and not "song" in self.query
                and not "music" in self.query
                and not "folder" in self.query
            ):

                speak("Lemme go through my knowledge")
                try:
                    # line = 1

                    # results = summary(self.query, sentences=line)
                    # print("", results)
                    # speak(f"{results}")
                    results = get_openai_response(self.query)
                    print(results)
                    speak(results)
                except:
                    speak("Sorry ! its out of my knowledge.")

        elif "None" in self.query or not self.query:
            speak(f"Sorry Sir! I couldn't hear , what you just command me?")

        speak("Is there anything else I can assisst you with?")
