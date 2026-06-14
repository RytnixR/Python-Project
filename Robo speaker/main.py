#Making text to speech speaker(Robo)

import os

if __name__ == '__main__':
    print("Welcome to Robo Speaker")
    
    while True:
        text = input("Enter what you want me to pronounce (or 'q' to quit): ")
        
        if text.lower() == 'q':
            # Note the clever use of single quotes and double quotes here
            os.system('PowerShell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'Goodbye\')"') # for mac use say command instead of this big line
            break
            
        # Format the command with the user's text
        command = f'PowerShell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
        
        # Run the command
        os.system(command)