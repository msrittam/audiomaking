import pyttsx3
text = "this is python"
engine = pyttsx3.init()
engine.save_to_file(text, 'newsrittam.mp3')
engine.runAndWait()
# pyttsx3 python make mp3 file
# pyttsx3 python
# www.geeksforgeeks.org/python/python-text-to-speech-by-using-pyttsx3/
# www.geeksforgeeks.org/python/how-to-save-pyttsx3-results-to-mp3-or-wav-file/
