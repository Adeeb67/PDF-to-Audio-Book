# PDF-to-Audio-Book
Convert PDF text to audio using Python (text-to-speech).
Requirements: Go to the terminal and type pip install pyttsx3 pypdf
Reads text from any PDF file (text-based, not scanned images)  
Converts PDF text to speech using Python ('pyttsx3')  
Allows selection of specific page(s) to read  
Beginner-friendly and easy to use  
File path: Copy the full PDF path and add r before quotes like r"C:\path\to\file.pdf" to avoid errors with backslashes.
Page numbers: PyPDF uses zero-based indexing. Page 0 = first page. For example, to read the 4th page, set page_number = 3.

Important : Only works with text-based PDFs, not scanned images.
