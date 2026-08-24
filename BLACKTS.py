import tkinter as tk
from tkinter import messagebox
import webbrowser
from pathlib import Path
from license_manager import activate, status
from tkinter import simpledialog

APP_NAME = "BLACKTS"

def open_irctc():
    webbrowser.open("https://www.irctc.co.in/")

def open_upi_info():
    messagebox.showinfo(
        "UPI / QR Payment",
        "Payment must be completed on the official IRCTC/payment page.\n\n"
        "BLACKTS does not read, store, autofill, or submit card details, "
        "bank passwords, UPI PINs, or OTPs."
    )

def result_preview():
    win = tk.Toplevel(app)
    win.title("BLACKTS - RESULT")
    win.geometry("820x560")
    win.resizable(False, False)

    # The result artwork is bundled with the application.
    image_path = Path(__file__).resolve().parent / "assets" / "BLACKTS_result_preview.png"
    if image_path.exists():
        try:
            img = tk.PhotoImage(file=str(image_path))
            # Keep the preview compact enough for the window.
            factor = max(1, max(img.width() // 780, img.height() // 500))
            if factor > 1:
                img = img.subsample(factor, factor)
            label = tk.Label(win, image=img, bd=0)
            label.image = img
            label.pack(padx=10, pady=10)
            return
        except tk.TclError:
            pass

    tk.Label(win, text="BLACKTS - RESULT", font=("Arial", 20, "bold")).pack(pady=18)
    tk.Label(win, text="DEMO PREVIEW — not an official booking confirmation",
             fg="darkred", font=("Arial", 10, "bold")).pack()
    frame = tk.Frame(win, bd=1, relief="solid", padx=12, pady=12)
    frame.pack(fill="both", expand=True, padx=18, pady=15)
    tk.Label(frame, text="STATUS : SUCCESS", fg="green", font=("Arial", 18, "bold")).pack(pady=8)
    tk.Label(frame, text="PNR : —   |   TRANSACTION ID : —", font=("Arial", 11)).pack(pady=4)
    tk.Label(frame, text="IRCTC BOOKING", font=("Arial", 20, "bold")).pack(pady=10)
    tk.Label(frame, text="FROM : —————————   TO : —————————", font=("Arial", 11)).pack(pady=5)
    tk.Label(frame, text="TRAIN : —————————   DATE : ———————", font=("Arial", 11)).pack(pady=5)
    tk.Label(frame, text="BOOKING STATUS : CONFIRMED", fg="green", font=("Arial", 15, "bold")).pack(pady=12)
    tk.Label(frame, text="Actual values must come from the official IRCTC confirmation.", font=("Arial", 9)).pack()


def about():
    messagebox.showinfo(
        "About BLACKTS",
        "Desktop railway booking assistant.\n\n"
        "Official IRCTC flow only. CAPTCHA, anti-bot controls and "
        "payment authorization are not bypassed."
    )


def ensure_license():
    ok, msg = status()
    if ok:
        return True
    key = simpledialog.askstring(
        "BLACKTS License",
        "Enter your 30-day license key:",
        parent=app
    )
    if key and activate(key):
        return True
    messagebox.showerror(
        "License Required",
        "Invalid/expired license. A valid 30-day BLACKTS license key is required."
    )
    return False

app = tk.Tk()
app.title(APP_NAME)
app.geometry("540x360")
app.resizable(False, False)

tk.Label(app, text=APP_NAME, font=("Arial", 25, "bold")).pack(pady=(35, 8))
tk.Label(app, text="Railway Booking Assistant", font=("Arial", 12)).pack(pady=(0, 25))

tk.Button(app, text="Open Official IRCTC", width=30, height=2,
          command=open_irctc).pack(pady=7)
tk.Button(app, text="UPI / QR Payment Information", width=30, height=2,
          command=open_upi_info).pack(pady=7)
tk.Button(app, text="Result Preview", width=30, height=2,
          command=result_preview).pack(pady=7)
tk.Button(app, text="About / Safety", width=30, height=2,
          command=about).pack(pady=7)

tk.Label(
    app,
    text="Payment and OTP are completed directly by you on the official flow.",
    font=("Arial", 9)
).pack(side="bottom", pady=20)

if ensure_license():
    app.mainloop()
else:
    app.destroy()
