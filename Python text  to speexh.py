# import pyttsx3
# engine = pyttsx3.init()

# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()


# speak("")

import pyttsx3

def read_text_file(file_path):
    try:
        with open(file_path, 'r') as file:
            text = file.read()
        return text
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
            return f"An error occurred: {e}"

def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

file_path = 'punctua.txt' # Replace with your file path
text = read_text_file(file_path)

speak_text(text)
