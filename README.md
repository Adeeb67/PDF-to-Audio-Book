<!-- ========================================================= -->
<!--                     PROJECT HEADER                        -->
<!-- ========================================================= -->

<h1 align="center">🔊 PDF to Audio Book</h1>

<p align="center">
Convert PDF text into speech using Python Text-to-Speech technology.
</p>

<p align="center">

![Status](https://img.shields.io/badge/status-completed-success)
![Python](https://img.shields.io/badge/python-3.9+-blue)
![Type](https://img.shields.io/badge/type-Automation%20Tool-green)
![TTS](https://img.shields.io/badge/technology-Text%20to%20Speech-purple)
![Beginner Friendly](https://img.shields.io/badge/level-beginner-orange)
![Maintained](https://img.shields.io/badge/maintained-yes-brightgreen)

</p>

---

## 📌 Project Overview

**PDF to Audio Book** is a Python-based utility that converts text-based
PDF documents into spoken audio using Text-to-Speech (TTS).

The tool reads text directly from PDF files and generates audio output,
allowing users to listen to documents like audiobooks.

---

## ✨ Features

✅ Converts PDF text to speech using Python  
✅ Reads text from any text-based PDF file  
✅ Supports selecting specific pages to read  
✅ Beginner-friendly implementation  
✅ Simple command-line usage  

---

## ⚠️ Important Note

This program works **only with text-based PDFs**.

❌ Scanned image PDFs are not supported.

---

## 🧠 Technologies Used

- Python
- pyttsx3 (Text-to-Speech Engine)
- PyPDF (PDF text extraction)

---

## 📁 Repository Structure

```
PDF-to-Audio-Book/
│
├── PDF-Audio-Book.py   # Main script
├── Adeeb.pdf           # Sample PDF file
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Adeeb67/PDF-to-Audio-Book.git
```

Navigate into the folder:

```bash
cd PDF-to-Audio-Book
```

Install dependencies:

```bash
pip install pyttsx3 pypdf
```

---

## ▶️ How to Use

Run the script:

```bash
python PDF-Audio-Book.py
```

### Provide PDF File Path

Use raw string format to avoid path errors:

```python
r"C:\path\to\file.pdf"
```

---

## 📄 Page Selection

PyPDF uses **zero-based indexing**:

- Page 0 → First page
- Page 1 → Second page
- Page 3 → Fourth page

Example:

```python
page_number = 3
```

---

## 📊 Output

- Spoken audio generated from PDF text
- Converts documents into audiobook-style narration

---

## 🎓 Learning Outcomes

This project demonstrates:

- File handling in Python
- PDF text extraction
- Text-to-Speech integration
- Automation scripting
- Practical Python utilities

---

## 👨‍💻 Developer

**Mohammed Adeeb**

Computer Science & Data Analytics Student  
Building practical automation and analytics tools.

---

## ⭐ Support

If you like this project:

⭐ Star the repository  
🍴 Fork it  
📢 Share feedback  

---

<p align="center">
Built with 💻 + 🔊 by Mohammed Adeeb
</p>
