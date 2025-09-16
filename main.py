import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import openai

# ---------- Configuration ----------
openai.api_key = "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"    # Replace with your OpenAI API key
newsapi = "pub_bf921f95e97e4842bb67d40ac1e182a4"

# ---------- Engine Initialization ----------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ---------- AI ChatGPT Communication ----------
def ask_ai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        reply = response['choices'][0]['message']['content']
        speak(reply)
        print("AI:", reply)
    except Exception as e:
        speak("Sorry, I couldn't connect to AI.")
        print("OpenAI Error:", e)

# ---------- Command Processing ----------
def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
        speak("Opening Google")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
        speak("Opening LinkedIn")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
        speak("Opening Instagram")
    elif "play" in c:
        speak("Playing music is not yet fully supported.")
    elif "news" in c:
        url = f"https://newsdata.io/api/1/news?apikey={newsapi}&country=in&language=en&category=top"
        try:
            r = requests.get(url)
            if r.status_code == 200:
                data = r.json()
                articles = data.get('results', [])
                speak("Here are the top news headlines.")
                for article in articles[:5]:
                    speak(article['title'])
            else:
                speak("Failed to fetch news.")
        except Exception as e:
            print("News API Error:", e)
            speak("There was a problem getting the news.")
    elif any(keyword in c for keyword in ["tell me", "what is", "who is", "how do", "explain"]):
        ask_ai(c)
    elif "stop" in c:
        speak("Goodbye!")
        exit()
    else:
        ask_ai(c)  # Default fallback to AI chat

# ---------- Voice Recognition Loop ----------
if __name__ == "__main__":
    speak("Initializing Jarvis...")

    recognizer = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("Say 'Jarvis' to activate.")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=2)
                trigger = recognizer.recognize_google(audio)

                if "stop" in trigger.lower():
                    speak("Goodbye!")
                    break

                if "jarvis" in trigger.lower():
                    speak("I'm listening. Say 'stop' to exit.")
                    while True:
                        with sr.Microphone() as source:
                            print("Listening for your command...")
                            audio = recognizer.listen(source, timeout=5)
                            command = recognizer.recognize_google(audio)
                            if "stop" in command.lower():
                                speak("Goodbye!")
                                exit()
                            processCommand(command)

        except sr.UnknownValueError:
            print("Didn't catch that.")
        except sr.RequestError as e:
            print("Speech Recognition Error:", e)
