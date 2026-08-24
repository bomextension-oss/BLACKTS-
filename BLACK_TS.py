import tkinter as tk
from tkinter import messagebox
import webbrowser

APP_NAME = "BLACK-TS"

def open_irctc():
    webbrowser.open("https://www.irctc.co.in/")

def show_about():
    messagebox.showinfo(
        APP_NAME,
        "BLACK-TS\nDesktop railway booking assistant.\n\n"
        "Uses the official IRCTC website. "
        "It does not bypass CAPTCHA, anti-bot controls, or payment authorization."
    )

app = tk.Tk()
app.title(APP_NAME)
app.geometry("520x320")
app.resizable(False, False)

tk.Label(app, text=APP_NAME, font=("Arial", 24, "bold")).pack(pady=(35, 8))
tk.Label(
    app,
    text="Railway Booking Assistant",
    font=("Arial", 12)
).pack(pady=(0, 25))

tk.Button(
    app, text="Open Official IRCTC",
    width=28, height=2, command=open_irctc
).pack(pady=8)

tk.Button(
    app, text="About / Safety",
    width=28, height=2, command=show_about
).pack(pady=8)

tk.Label(
    app,
    text="Booking, CAPTCHA and payment are completed on the official site.",
    font=("Arial", 9)
).pack(side="bottom", pady=20)

app.mainloop()
