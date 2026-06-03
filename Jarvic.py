import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import tkinter as tk
from tkinter import messagebox
import threading
import time
import smtplib
import tkinter.ttk as ttk

# Initialize TTS engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Jarvis Sir. Please tell me how may I help you")
    displayResponse("Jarvis: I am Jarvis Sir. Please tell me how may I help you")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        displayUserSpeech(query)
    except Exception:
        return "None"
    return query.lower()

def runJarvis():
    query = takeCommand()

    if 'wikipedia' in query:
        speak('Searching Wikipedia...')
        query = query.replace("wikipedia", "")
        results = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        speak(results)
        displayResponse(f"According to Wikipedia: {results}")

    elif 'open youtube' in query:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube...")
        displayResponse("Opening YouTube...")

    elif 'open google' in query:
        webbrowser.open("https://www.google.com")
        speak("Opening Google...")
        displayResponse("Opening Google...")

    elif 'open stackoverflow' in query:
        webbrowser.open("https://stackoverflow.com")
        speak("Opening StackOverflow...")
        displayResponse("Opening StackOverflow...")

    elif 'play music' in query:
        # Opens Spotify website
        webbrowser.open("https://open.spotify.com/")
        speak("Opening Spotify...")
        displayResponse("Opening Spotify...")

    elif 'the time' in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"Sir, the time is {strTime}")
        displayResponse(f"Current time is {strTime}")

    elif 'open code' in query or 'open vs code' in query:
        # Your VS Code location
        codePath = r"C:\Users\acer\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Visual Studio Code\Visual Studio Code.lnk"
        os.startfile(codePath)
        speak("Opening Visual Studio Code...")
        displayResponse("Opening Visual Studio Code...")

    elif 'email to shivani' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "shivani.powar@dpu.edu.in"    
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry . I am not able to send this email")    

    elif 'email to r' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "raunakbotu8jk@gmail.com"    
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry . I am not able to send this email")

    else:
        speak("I didn’t understand that. Please try again.")
        displayResponse("I didn’t understand that. Please try again.")

def displayResponse(response):
    response_label.config(text=f"Jarvis: {response}")

def displayUserSpeech(query):
    user_label.config(text=f"You: {query}")

def start_jarvis():
    messagebox.showinfo("Jarvis", "Voice Assistant Started")
    wishMe()
    while running:
        runJarvis()

def stop_jarvis():
    global running
    running = False
    speak("Shutting down Jarvis.")
    displayResponse("Jarvis: Shutting down.")
    user_label.config(text="You: Stop")
    stop_button.config(state="disabled")
    start_button.config(state="normal")

def start_thread():
    global running
    running = True
    stop_button.config(state="normal")
    start_button.config(state="disabled")
    thread = threading.Thread(target=start_jarvis)
    thread.daemon = True
    thread.start()

# --------------------- EMAIL ---------------------
def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('akshar1905@gmail.com', 'gxen sbrb vcvg atst')
    server.sendmail('akshar1905@gmail.com', to, content)
    server.close()

# --------------------- MODERN GUI ---------------------

root = tk.Tk()
root.title("Jarvis - Voice Assistant")
root.geometry("500x500")
root.resizable(False, False)
root.configure(bg="#23272f")

style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#23272f")
style.configure("TLabel", background="#23272f", foreground="#f5f6fa", font=("Segoe UI", 12))
style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground="#00adb5", background="#23272f")
style.configure("TButton", font=("Segoe UI", 12), padding=8)
style.map("TButton",
          background=[("active", "#00adb5"), ("!active", "#393e46")],
          foreground=[("active", "#23272f"), ("!active", "#f5f6fa")])

main_frame = ttk.Frame(root, padding=30)
main_frame.pack(expand=True, fill="both")

label = ttk.Label(main_frame, text="Welcome to Jarvis", style="Header.TLabel", anchor="center")
label.pack(pady=(0, 30))

start_button = ttk.Button(main_frame, text="Start Jarvis", command=start_thread, style="TButton")
start_button.pack(pady=10, fill="x")

stop_button = ttk.Button(main_frame, text="Stop Jarvis", command=stop_jarvis, style="TButton", state="disabled")
stop_button.pack(pady=10, fill="x")

response_label = ttk.Label(main_frame, text="Jarvis: ", wraplength=350, anchor="w", style="TLabel")
response_label.pack(pady=(30, 5), fill="x")

user_label = ttk.Label(main_frame, text="You: ", wraplength=350, anchor="w", style="TLabel")
user_label.pack(pady=(5, 0), fill="x")

root.mainloop()
