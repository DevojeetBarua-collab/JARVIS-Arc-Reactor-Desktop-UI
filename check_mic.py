import speech_recognition as sr

print("\n--- AVAILABLE MICROPHONES ---")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"Microphone ID {index}: {name}")
print("------------------------------\n")