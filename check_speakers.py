import pyttsx3

print("Initializing engine...")
engine = pyttsx3.init()

print("Attempting to speak...")
engine.say("Hello sir, can you hear me?")
engine.runAndWait()
print("Test completed.")