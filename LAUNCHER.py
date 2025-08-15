import subprocess
import webbrowser
import os
import time
from pyttsx3 import init



# def kill_previous_server(port=1234):
#     try:
#         result = subprocess.check_output(f'netstat -ano | findstr :{port}', shell=True, text=True)
#         lines = result.strip().split("\n")
#         for line in lines:
#             parts = line.split()
#             pid = parts[-1]
#             os.system(f"taskkill /PID {pid} /F")
#     except Exception as e:
#         print("No previous process found or error:", e)

# kill_previous_server(9876)


# Initialize the engine once
engine = init()


def speak(text):
        engine = init("sapi5")
        voice = engine.getProperty("voices")
        engine.setProperty("voice", voice[1].id)
        engine.say(text)
        engine.runAndWait()

speak("Kindly be patient . . . I'll redirect you in 15 seconds.")




# Set environment variable for debugging
os.environ["PYDEVD_DISABLE_FILE_VALIDATION"] = "1"

# Activate the virtual environment and run the Django development server in the same process
subprocess.Popen(["cmd", "/K", "Python_venv\\Scripts\\activate.bat && python manage.py runserver 1234"])

# subprocess.Popen(["pip", "install", "openai"])

# Wait for the server to start (you can increase this time if needed)
time.sleep(15)

# Open the URL in the default web browser
webbrowser.open("http://127.0.0.1:1234/")