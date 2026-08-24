BLACK-TS
========

Windows EXE banane ke steps:

1. Windows me Python install karein.
2. Is folder ko open karein.
3. Command Prompt me chalayein:
   python -m pip install pyinstaller

4. Phir:
   pyinstaller --noconsole --onefile --clean --name BLACK-TS BLACK_TS.py

5. EXE yahan milega:
   dist\BLACK-TS.exe

IMPORTANT:
BLACK-TS official IRCTC website kholta hai.
Ye CAPTCHA, anti-bot protection ya payment authorization ko bypass nahi karta.
Actual ticket booking aur payment official IRCTC flow me hi hoti hai.
