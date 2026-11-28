import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
while True:
    r = sr.Recognizer()
    try:
             

            with sr.Microphone() as source2:
                 
                
                r.adjust_for_ambient_noise(source2, duration=0.2)


                audio2 = r.listen(source2)
                command = r.recognize_google(audio2)
                command = command.lower()
                if "jarvis" in command:
                    if 'thanks' not in command:
                        
                        command = command.split('jarvis')
                        del command[0]
                        command = str(command[0])
                        command = 'jarvis'+command
                        command = command.replace("jarvis","")
                    if "what is " in command or "what's" in command:
                        try:
                            command = command.replace("what is","")
                            command = command.replace("what's","")
                            exec("product ="+command)
                            print(str(product)+'\n')
                            speak(str(product))
                        except:
                            print('Try again.')
                            continue
                    elif 'play ' in command:
                        command = command.replace("play","")
                        print("playing: "+command+'\n')
                        speak("playing"+command)
                        pywhatkit.playonyt(command)
                    elif ' time' in command:
                        now = datetime.datetime.now().strftime('%I:%M %p')
                        print(now +'\n')
                        speak(now)

                    elif 'who is ' in command or "who's" in command:
                        command = command.replace("who is ","")
                        command = command.replace("who's","")
                        try:
                            result = wikipedia.summary(command, sentences = 2)
                            print(result+'\n')
                            speak(result)
                        except wikipedia.exceptions.PageError as e:
                            print("Could not find a Wikipedia article, please try again\n")
                            continue
                    elif 'thank you' in command or 'thanks' in command:
                        print("No problem homie\n")
                        speak("no problem homie")
                    elif "joke" in command:
                        My_joke = pyjokes.get_joke()
                        print(My_joke+'\n')
                        speak(My_joke)
                
    except sr.RequestError as e:
        continue
         
    except sr.UnknownValueError:
        continue
