import os
import sys
import time
import subprocess
import webbrowser
import speech_recognition as sr
import pyautogui
from google import genai
from google.genai import types
import pyttsx3
import asyncio
import threading
import websockets
import json
from dotenv import load_dotenv

# Initialize the offline configuration loader immediately
load_dotenv()

# --- WebSocket Infrastructure Integration ---
CONNECTED_CLIENTS = set()
_io_loop = None

# 1. DEFINE THE HANDLER FIRST
async def socket_handler(websocket):
    global CONNECTED_CLIENTS
    CONNECTED_CLIENTS.add(websocket)
    try:
        await websocket.wait_closed()
    finally:
        CONNECTED_CLIENTS.remove(websocket)

# 2. THEN DEFINE THE SERVER THREAD THAT CALLS IT
def start_server_thread():
    global _io_loop
    
    async def main_server():
        global _io_loop
        # # 1. Safely capture the active, running loop context internally
        _io_loop = asyncio.get_running_loop()
        
        # # 2. Start the WebSocket broadcast server inside the active loop
        async with websockets.serve(socket_handler, "localhost", 8765):
            print("[+] J.A.R.V.I.S. Core Web-Bridge Server Online at ws://localhost:8765")
            await asyncio.Future()  # Keeps the server alive forever in the background

    # Clean execution manager creates, runs, and manages the loop context perfectly
    asyncio.run(main_server())

# 3. INITIALIZE THE BACKGROUND THREAD
threading.Thread(target=start_server_thread, daemon=True).start()

# -------------------------------------------------------------
# 1. INITIALIZATION & SETUP
# -------------------------------------------------------------

# Your Secure Developer Matrix API Key
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini Client
client = genai.Client(api_key=API_KEY)

# Initialize Speech Recognition
recognizer = sr.Recognizer()

def update_web_ui(status, color):
    """Broadcasts Jarvis's live operational state directly to your web application."""
    try:
        global CONNECTED_CLIENTS, _io_loop

        if _io_loop and CONNECTED_CLIENTS:
            payload = json.dumps({"status": status, "color": color})
            for client in CONNECTED_CLIENTS:
                _io_loop.call_soon_threadsafe(asyncio.create_task, client.send(payload))
    except Exception:
        pass

def speak(text):
    """Speaks aloud instantly offline using a paced, controlled Male voice profile."""
    print(f"J.A.R.V.I.S.: {text}")
    
    # 🔍 UPDATED LINE HERE: Changes old function call to the new web bridge
    update_web_ui("SPEAKING...", "#ff3366") 
    
    try:
        # 1. Initialize instant local driver engine (0ms Network Latency)
        local_engine = pyttsx3.init('sapi5')
        
        # 2. HUMAN PACING REGULATION
        local_engine.setProperty('rate', 155)
        local_engine.setProperty('volume', 1.0)
        
        # 3. Force target Index 0 (Microsoft David - Default Male Voice)
        voices = local_engine.getProperty('voices')
        if voices:
            local_engine.setProperty('voice', voices[0].id)
        
        # 4. Speak instantly and flush memory pipeline cleanly
        local_engine.say(text)
        local_engine.runAndWait()
        del local_engine
        
    except Exception as e:
        print(f"Voice Output Glitch: {e}")

def listen_command():
    """Listens to microphone input and converts it to text with full status updates."""
    with sr.Microphone() as source:
        # 🔍 UPDATED LINE HERE: Direct stream to your 3D dashboard orb
        update_web_ui("LISTENING...", "#00ffcc") 
        
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.dynamic_energy_threshold = False
        recognizer.energy_threshold = 800 

        try:
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=4)
        except sr.WaitTimeoutError:
            return None
    
    try:
        print("Processing voice...")
        # 🔍 UPDATED LINE HERE: Streams directly to your browser page now!
        update_web_ui("PROCESSING MATRIX...", "#ffff33") 
        
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        return None
    except sr.RequestError:
        print("System Error: Speech recognition service down.")
        return None

def listen_command_silently():
    """A background listener that intercepts audio inputs cleanly without any terminal log output text."""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.dynamic_energy_threshold = False
        recognizer.energy_threshold = 800
        try:
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=4)
        except sr.WaitTimeoutError:
            return None
            
    try:
        command = recognizer.recognize_google(audio)
        return command.lower()
    except Exception:
        return None

# -------------------------------------------------------------
# 2. DEFINE SYSTEM ACTIONS (TOOL EXECUTION)
# -------------------------------------------------------------

def execute_system_action(action_type, target=None, command=""):
    """Executes local apps or routes popular web services directly through Chrome."""
    try:
        if action_type == "open_app":
            app_name = target.lower().strip()

            # 🟢 NAME-BASED SEARCH AUTOMATED WHATSAPP ENGINE
            if "whatsapp" in app_name:
                try:
                    import urllib.parse
                    
                    # 1. Isolate target contact name from command
                    contact_target = ""
                    if "to " in command:
                        after_to = command.split("to ")[1].strip()
                        if "saying" in after_to:
                            contact_target = after_to.split("saying")[0].strip()
                        elif "msg" in after_to:
                            contact_target = after_to.split("msg")[0].strip()
                        else:
                            contact_target = after_to
                    
                    if not contact_target or contact_target.lower() == "saying":
                        speak("Who is the recipient, sir?")
                        contact_target = listen_command()
                        if not contact_target: return

                    # 2. Isolate message body text
                    message_body = ""
                    if "saying" in command:
                        message_body = command.split("saying")[1].strip()
                    elif "msg" in command:
                        message_body = command.split("msg")[1].strip()
                    
                    if not message_body:
                        speak(f"What message should I transmit to {contact_target}, sir?")
                        message_body = listen_command()
                        if not message_body: return
                    
                    speak(f"Syncing communication routing arrays for {contact_target}, sir.")

                    # 3. Direct Navigation Injection via Search URL Parameters
                    encoded_payload = urllib.parse.quote(f"{message_body}")
                    whatsapp_url = f"https://web.whatsapp.com/send/?text={encoded_payload}&phone_name={urllib.parse.quote(contact_target)}"
                    
                    # Open the link using your default browser session
                    webbrowser.open(whatsapp_url)
                    
                    # 4. LOAD DELAY: Wait 22 seconds for the contact list filter to process
                    time.sleep(22) 
                    
                    # 5. AUTO-SELECT TARGET: Move down from the search bar to the filtered contact
                    pyautogui.press('down')
                    time.sleep(1.5)
                    pyautogui.press('enter')  # Lock into their private chat window screen
                    time.sleep(2)
                    
                    # 6. DISPATCH: Press enter again to fire out the auto-filled message box
                    pyautogui.press('enter') 
                    
                    speak(f"Transmission sequence complete. Message successfully dispatched to {contact_target}, sir.")
                    return
                except Exception as e:
                    speak("I was unable to finalize the WhatsApp transmission handshake, sir.")
                    print(f"WhatsApp Error: {e}")
                    return
            
            # 🌐 THE WEB SITES ROUTING MATRIX
            web_shortcuts = {
                "youtube": "https://www.youtube.com",
                "google": "https://www.google.com",
                "gmail": "https://www.gmail.com",
                "facebook": "https://www.facebook.com",
                "instagram": "https://www.instagram.com",
                "github": "https://www.github.com"
            }
            
            if app_name in web_shortcuts:
                url = web_shortcuts[app_name]
                speak(f"Opening {target} inside Google Chrome now, sir.")
                subprocess.Popen(["cmd", "/c", "start", url])
                return

            # 💻 STANDARD LOCAL APP FILES
            speak(f"Initializing the {target} protocol now, sir.")
            if sys.platform == "win32":
                if "calculator" in app_name or "calc" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "calc"])
                elif "notepad" in app_name or "note" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "notepad"])
                elif "chrome" in app_name or "google chrome" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "chrome"])
                elif "edge" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "msedge"])
                elif "word" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "winword"])
                elif "excel" in app_name:
                    subprocess.Popen(["cmd", "/c", "start", "excel"])
                else:
                    os.system(f"start {app_name}")
                return

        elif action_type == "take_screenshot":
            speak("Taking a snapshot of your display interface, sir.")
            screenshot = pyautogui.screenshot()
            screenshot.save("jarvis_screenshot.png")
            speak("Screenshot captured and logged in your system workspace.")
            return

    except Exception as e:
        print(f"System Action Error: {e}")
        speak("An internal glitch occurred while executing that operation matrix.")

# -------------------------------------------------------------
# 3. CORE AI LOGIC (GEMINI AGENT)
# -------------------------------------------------------------

def ask_gemini(user_prompt):
    """Sends user prompts to the ultra-fast Gemini Flash matrix for low latency."""
    system_instruction = (
        "You are J.A.R.V.I.S., a sophisticated, loyal AI butler. "
        "CRITICAL FOR SYSTEM SPEED: Your responses must be ultra-short, crisp, and punchy. "
        "Never exceed 1 or 2 sentences maximum. Speak with rapid, high-tech British elegance."
    )
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.4
            )
        )
        return response.text
    except Exception as e:
        print(f"API Error: {e}")
        return "I am having trouble connecting to my core servers at the moment, sir."

# -------------------------------------------------------------
# 4. MAIN LOOP
# -------------------------------------------------------------

def main():
    try:
        current_hour = int(time.strftime("%H"))
        if 5 <= current_hour < 12:
            greeting = "Good morning sir."
        elif 12 <= current_hour < 17:
            greeting = "Good afternoon sir."
        elif 17 <= current_hour < 22:
            greeting = "Good evening sir."
        else:
            greeting = "Good night sir."
            
        boot_prompt = f"{greeting} Systems are fully functional. Jarvis is online and at your service."
        speak(boot_prompt)
    except Exception:
        speak("Systems online. Jarvis is at your service, sir.")

    standby_mode = False  

    while True:
        # 🔒 Standby Check (Silent background process)
        if standby_mode:
            command = listen_command_silently()
            if command and ("wake up" in command or "jarvis" in command):
                standby_mode = False
                speak("Systems fully re-engaged. Standing by for your instructions, sir.")
            continue
            
        # 🟢 Active Mode Listener
        command = listen_command()
        if not command:
            # If it didn't hear anything, loop back and try listening again
            continue
            
        # 🛑 Exit Trigger
        if "shutdown" in command or "goodbye" in command or "stop" in command:
            speak("Powering down all core matrices. Systems offline Goodbye sir.")
            break
            
        # 💤 Go To Sleep Trigger
        elif "go to sleep" in command or "standby" in command or "take a break" in command:
            standby_mode = True
            speak("Understood, sir. Powering down sensory grids and entering standby mode. Speak my name to wake me up.")
            print("\n--- SYSTEM IN STANDBY MODE (SENSORS MUTED) ---")
            continue

        # 📸 Screenshot Trigger
        elif "screenshot" in command or "snap" in command:
            execute_system_action("take_screenshot")
            continue

        # 💻 App Opener Trigger
        elif "open" in command:
            target_app = command.replace("open", "").replace("jarvis", "").strip()
            if target_app:
                execute_system_action("open_app", target_app, command=command)
            else:
                speak("Which application would you like me to initialize, sir?")
            continue

        # 🔢 Local Math Calculation Core
        math_command = command.replace("jarvis", "").strip()
        if any(trigger in math_command for trigger in ["plus", "minus", "times", "divided by", "multiplied by", "+", "-", "*", "/", "x", "X"]):
            try:
                equation = math_command
                equation = equation.replace("plus", "+").replace("minus", "-").replace("times", "*")
                equation = equation.replace("multiplied by", "*").replace("divided by", "/").replace("x", "*").replace("X", "*")
                
                clean_equation = "".join(c for c in equation if c in "0123456789+-*/. ")
                result = eval(clean_equation)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                    
                speak(f"The calculation is complete, sir. {clean_equation} equals {result}.")
                continue 
            except Exception:
                speak("I attempted to calculate that locally sir, but the numerical sequence was invalid.")
                continue

        # 🤖 Gemini Response Matrix Fallback
        print(f"Sending command to Gemini: '{command}'")
        raw_response = ask_gemini(command)
        speak(raw_response)
        time.sleep(0.5)

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QMainWindow
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    from PyQt6.QtCore import QUrl, Qt
    import os
    import threading

    print("J.A.R.V.I.S. Core Arc-Reactor HUD Deploying...")
    
    # Run voice operations continuously in backend background lane
    threading.Thread(target=main, daemon=True).start()

    app = QApplication(sys.argv)
    
    window = QMainWindow()
    window.setWindowTitle("J.A.R.V.I.S. Main Engine")
    
    # Adjust window size dimensions to beautifully present your tactical core
    window.setGeometry(200, 50, 1100, 950)
    window.setStyleSheet("background-color: #030811;") 

    view = QWebEngineView()
    ui_path = os.path.abspath(os.path.join(os.getcwd(), "index.html"))
    view.setUrl(QUrl.fromLocalFile(ui_path))
    
    window.setCentralWidget(view)
    window.show()

    sys.exit(app.exec())