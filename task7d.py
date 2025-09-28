import speech_recognition as sr  # converts speech into text using Google Speech API
from gpiozero import LED   # to control RPI GPIO pins
from time import sleep   # to use sleep command which pauses execution for given number of seconds
import os # to ignore the warnings 

os.environ['PYTHONWARNINGS'] = 'ignore' # whatever the warning is, ignore it

led = LED(17)  # set up led on GPIO 17
recognizer = sr.Recognizer()  # creates an object that will process audio input

# function to listen for commands
def listen_command():
    with sr.Microphone() as source:  # opens the microphone as input source
        print("Listening for command...")
        audio = recognizer.listen(source)  # records speech until silence is detected

    try:  # speech conversion
        command = recognizer.recognize_google(audio).lower()  # sends to Google Speech API
        print(f"Command: {command}")
        return command  # returns the recognized command

    # error handling
    except sr.UnknownValueError:  # if speech is unclear/ not recognized
        print("Sorry, I could not understand")
        return ""  # returns an empty string if no valid command is recognized

    except sr.RequestError:  # if there is an internet issue
        print("Network Error")
        return ""  # returns an empty string if no valid command is recognized

# LED control functions
def led_on():
    led.on()  # turn on the LED
    print("LED ON")

def led_off():
    led.off()  # turn off the LED
    print("LED OFF")

# main loop
while True:
    command = listen_command()  # continuously listen commands until program is closed

    # if command contains light/turn on, LED turns ON
    if "light on" in command or "turn on" in command:
        led_on()

    # if command contains light/turn off, LED turns OFF
    elif "light off" in command or "turn off" in command:
        led_off()

    # if user says exit/quit, program stops
    elif "exit" in command or "quit" in command:
        print("Exiting...")
        break

    sleep(2)  # a small delay between listening cycles