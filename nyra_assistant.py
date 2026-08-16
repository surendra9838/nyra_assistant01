import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import datetime
import cv2



def say(text):

    engine=pyttsx3.init()
    
    # This command for change voice of assistant
    voices=engine.getProperty("voices")
    engine.setProperty("voice",voices[2].id)

    engine.setProperty("rate",120)


    engine.say(text)
    engine.runAndWait()
    # engine.stop()

    # voices=engine.getProperty("voices")
    # for i, voice in enumerate(voices):
        # print(i,voice.name, voice.id)


        # This code used for using camera
def open_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera could not be opened.")
        return

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Could not read camera.")
            break

        cv2.imshow("AI Assistant Camera", frame)

        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()        

def takeCommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        # r.pause_threshold= 1
        audio=r.listen(source)
        try:
            # print("Recognizing...")
            query=r.recognize_google(audio,language="en-in")
            print(f"User said:{query}")
            say(query)
            return query.lower()
        except Exception as e:
            say("I'm not Understanding , Can You Repeat")
            return ""


if __name__=='__main__':
    print('vs code')
    say("Hi Boss , i am nyra ,how i can help you ")
    while True:
        print("Listening....")
        query= takeCommand()

        
        if "exit"in query or "stop" in query:
            say("Good bye Sir")
            break

        sites=[["youtube","https://youtube.com"],
               ["google","https://google.com"],
               ["wikipedia","https://wikipedia.com"],
               ["instagram","https://instagram.com"], 
                ["linkedin","https://linkedin.com"],
                ["Github","https://github.com"]]
        
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                say(f"Opening {site[0]} Sir...")
                webbrowser.open(site[1])

        if "play music" in query:
            musicPath=(r"C:\Users\surendra chaurasiya\Music\mukmmal ishq h mera.mp3.mpeg")
            os.startfile(musicPath)

        if " time" in query:
                # strfTime=datetime.datetime.now().strftime("%H:%M:%S")
            hour=datetime.datetime.now().strftime("%H")
            min=datetime.datetime.now().strftime("%M")
            say(f"sir time is {hour} hour {min} minutes")

        if "open camera" in query:
            say("Opening camera Sir")
            open_camera()


        
    

    


    



