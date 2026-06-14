import requests
import json
import os

city = input("Enter the name of the city: ")

url = f"http://api.weatherapi.com/v1/current.json?key=01e8ee1788754560bb7181152263005&q={city}"

r = requests.get(url)
# print(r.text)

wdic = json.loads(r.text) # make it to dictionary
w = wdic["current"]["temp_c"]

os.system(f'PowerShell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'The current weather in {city} is {w}\')"')