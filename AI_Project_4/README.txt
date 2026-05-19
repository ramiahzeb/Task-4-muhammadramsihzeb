========================================
AI PROJECT 4 - OCR TEXT RECOGNITION
SETUP AND RUN GUIDE
========================================

Hello,

This project is a simple OCR (Optical Character Recognition) application built using Python.

The program reads text from images using:
- OpenCV
- pytesseract
- Tesseract OCR

This guide explains how to set up and run the project step by step.

--------------------------------------------------

1. INSTALL PYTHON
--------------------------------------------------

Download Python from the official website:

https://www.python.org/downloads/

IMPORTANT:

During installation make sure to check:

[✓] Add python.exe to PATH

Then click:

Install Now

--------------------------------------------------

2. INSTALL TESSERACT OCR
--------------------------------------------------

Download Tesseract OCR from:

https://github.com/UB-Mannheim/tesseract/wiki

Install it using the default installation path:

C:\Program Files\Tesseract-OCR

--------------------------------------------------

3. OPEN THE PROJECT
--------------------------------------------------

Open the AI_Project_4 folder inside VS Code.

--------------------------------------------------

4. OPEN TERMINAL
--------------------------------------------------

In VS Code:

Terminal → New Terminal

A terminal window will open at the bottom.

--------------------------------------------------

5. INSTALL REQUIRED LIBRARIES
--------------------------------------------------

Run the following command:

python -m pip install opencv-python pytesseract numpy

This will install all required Python packages.

--------------------------------------------------

6. CONFIGURE TESSERACT PATH
--------------------------------------------------

Open main.py and make sure this line exists after importing pytesseract:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

Example:

import cv2
import pytesseract
from pytesseract import Output

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

--------------------------------------------------

7. RUN THE PROJECT
--------------------------------------------------

Run the following command:

python main.py sample_images/sample.jpg

--------------------------------------------------

8. RUN WITH CUSTOM IMAGE
--------------------------------------------------

You can also run:

python main.py

Then enter the image path manually.

--------------------------------------------------

9. OPTIONAL COMMANDS
--------------------------------------------------

Use adaptive threshold:

python main.py sample_images/sample.jpg --threshold adaptive

Increase image scale:

python main.py sample_images/sample.jpg --scale 3

Change OCR mode:

python main.py sample_images/sample.jpg --psm 6

--------------------------------------------------

10. EXPECTED OUTPUT
--------------------------------------------------

The program will:
- detect text from image
- display text in terminal
- show processed image window

Example:

--------------------------------
Recognized Text:
Hello World
--------------------------------

Average OCR confidence: 95%

--------------------------------------------------

11. COMMON ERRORS
--------------------------------------------------

Python Not Found:

Reinstall Python and make sure:

[✓] Add python.exe to PATH

--------------------------------------------------

Tesseract Not Found:

Make sure this file exists:

C:\Program Files\Tesseract-OCR\tesseract.exe

And add this line inside main.py:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

--------------------------------------------------

12. PROJECT FEATURES
--------------------------------------------------

- OCR text recognition
- Image preprocessing
- OpenCV integration
- pytesseract OCR
- Confidence calculation
- Beginner-friendly code
- Command-line support

--------------------------------------------------

Thank you for using this OCR project.
========================================
END OF FILE
========================================