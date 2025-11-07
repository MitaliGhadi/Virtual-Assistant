import pyttsx3
import speech_recognition as sr
import wikipedia
import pyjokes
import datetime
import time

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    print(f"Assistant: {text}")  # Also print what it says
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Please repeat.")
        return ""
    except sr.RequestError:
        speak("Network error. Please check your internet connection.")
        return ""

def set_reminder():
    speak("What should I remind you about?")
    reminder = listen().lower()
    if reminder == "":
        speak("I didn’t get that. Please try again.")
        return

    speak("In how many minutes?")
    try:
        minutes = int(listen())
        speak(f"Okay, I will remind you in {minutes} minutes.")
        time.sleep(minutes * 60)
        speak(f"Reminder: {reminder}")
    except:
        speak("I couldn’t understand the time. Please try again later.")

def virtual_assistant():
    while True:
        query = listen().lower()
        
        if "wikipedia" in query or "wiki" in query or "tell me about" in query or "who is" in query:
                speak("Searching Wikipedia...")
                query = query.replace("wikipedia", "")
                query = query.replace("about", "")
                query = query.replace("tell me", "")
                query = query.replace("who is", "")
                query = query.strip()
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia, " + results)
                except wikipedia.exceptions.DisambiguationError:
                    speak("There are multiple results for that topic. Please be more specific.")
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I couldn’t find anything on that topic.")


        # if "wikipedia" in query or "wiki" in query:
        #     speak("Searching Wikipedia...")
        #     query = query.replace("wikipedia", "")
        #     results = wikipedia.summary(query, sentences=2)
        #     speak("According to Wikipedia, " + results)


        elif "hi" in query or "hello" in query:
            speak("Hi there! How can I help you?")

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")

        elif "set reminder" in query or "remind me" in query:
            set_reminder()

        elif "exit" in query or "quit" in query:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I can’t help with that yet.")

if __name__ == "__main__":
    speak("Hello, I am your assistant! How can I help you today?")
    virtual_assistant()

# import pyttsx3 # text to speech
# import speech_recognition as sr # speech recognition library 
# import wikipedia # wikipedia apilibrary
# import  pyjokes #library for jokes

# #initializing the engine and voice properties of text-to-speech module
# engine=pyttsx3.init()

# #defining the speech recognition function
# def listen():
#     r=sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening to you....")
#         audio=r.listen(source)
#     try:
#         print("recognizing....")
#         query=r.recognize_google(audio,language='en-in') # to get command
#         print(f"user said:{query}")
#         return query
#     except sr.UnknownValueError:
#         print("Soryy, I couldnt understand. Can you please repeat?")
#         speak("Sorry, I couldnt understand. Can you please repeat?")
#         return ""
#     except sr.RequestError:
#         print("Soryy, I couldnt understand. Can you please repeat?")
#         speak("Sorry, I couldnt understand. Can you please repeat?")
#         return ""
    
    
# # defining text to speech function
# def speak(text):
#         engine.say(text)
#         engine.runAndWait()
        
# #now defining the main functionality
# def virtual_assistant():
#     while True:
#         query=listen().lower()# to hear query and convert it into lower case
        
#         if "wikipedia" in query or "wiki" in query:
#              speak("Searchind wikipedia for your question....")
#              query=query.replace('wikipedia','') #removing 'wikipedia from users query 
#              results=wikipedia.summary(query,sentences=2)# to store results from wikisearch
#              speak("According to Wikipedia ")
#              speak(results)
#         elif "hi" in query :
#             speak("hi dear") 
#         elif "joke" in query:
#             joke=pyjokes.get_joke()
#             speak(joke)
#         elif 'quit' in query or "exit" in query:
#             speak("Good Bye")
#             break
#         else:
#             speak(" I am soory as i cant assit you with that")
            
            
            
# if __name__ == "__main__":
#     speak("Hello i am your assitant! How can i help you")
#     virtual_assistant()