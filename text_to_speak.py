import pyttsx3

engine = pyttsx3.init()

text = "Maasar don bolte !!!!"
engine.say(text)
engine.runAndWait()
