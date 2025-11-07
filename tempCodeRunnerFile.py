import pyttsx3 # text to speech
import speech_recognition as sr # speech recognition library 
import wikipedia # wikipedia apilibrary
import  pyjokes #library for jokes

#initializing the engine and voice properties of text-to-speech module
engine=pyttsx3.init()

#defining the speech recognition function
def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening to you....")
        audio=r.listen(source)
    try:
        print("recognizing....")
        query=r.recognize_google(audio,language='en-in') # to get command
        print(f"user said:{query}")
        return query
    except sr.UnknownValueError:
        print("Soryy, I couldnt understand. Can you please repeat?")
        speak("Sorry, I couldnt understand. Can you please repeat?")
        return ""
    except sr.RequestError:
        print("Soryy, I couldnt understand. Can you please repeat?")
        speak("Sorry, I couldnt understand. Can you please repeat?")
        return ""
    
    
# defining text to speech function
def speak(text):
        engine.say(text)
        engine.runAndWait()
        
#now defining the main functionality
def virtual_assistant():
    while True:
        query=listen().lower()# to hear query and convert it into lower case
        
        if "wikipedia" in query or "wiki" in query:
             speak("Searchind wikipedia for your question....")
             query=query.replace('wikipedia','') #removing 'wikipedia from users query 
             results=wikipedia.summary(query,sentences=2)# to store results from wikisearch
             speak("According to Wikipedia ")
             speak(results)
        elif "hi" in query :
            speak("hi dear") 
        elif "joke" in query:
            joke=pyjokes.get_joke()
            speak(joke)
        elif 'quit' in query or "exit" in query:
            speak("Good Bye")
            break
        else:
            speak(" I am soory as i cant assit you with that")
            
            
            
if __name__ == "__main__":
    speak("Hello i am ypur assitant! How can i help you")
    virtual_assistant()