# Audio Book
import pyttsx3
from pypdf import PdfReader
reader = PdfReader(r"C:\Users\moham\Downloads\Adeeb.pdf")
page = reader.pages[0]
text = page.extract_text()
speak=pyttsx3.init()
speak.say(text)
speak.runAndWait()