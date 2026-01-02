import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 225)  # Speed percent (can go over 100)



def speak(text: str) -> None:
    engine.say(text)
    engine.runAndWait()

# Test
#speak("I am Friday, how may i help you ")