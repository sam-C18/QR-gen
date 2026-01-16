import os
import qrcode
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
from PIL import Image, ImageTk

# -----------------------
# SETTINGS
# -----------------------
QR_FOLDER = "qr_history"
DELETE_AFTER_DAYS = 7

if not os.path.exists(QR_FOLDER):
    os.makedirs(QR_FOLDER)


# -----------------------
# CLEANUP FUNCTION
# -----------------------
def auto_cleanup():
    cutoff = datetime.now() - timedelta(days=DELETE_AFTER_DAYS)

    for file in os.listdir(QR_FOLDER):
        if file.endswith(".png"):
            path = os.path.join(QR_FOLDER, file)
            if datetime.fromtimestamp(os.path.getmtime(path)) < cutoff:
                try:
                    os.remove(path)
                except:
                    pass


# -----------------------
# QR GENERATION
# -----------------------
def generate_qr():
    data = entry.get().strip()

    if data == "":
        messagebox.showerror("Error", "Enter text or URL.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"QR_{timestamp}.png"
    filepath = os.path.join(QR_FOLDER, filename)

    img = qrcode.make(data)
    img.save(filepath)

    preview(filepath)
    messagebox.showinfo("Done", f"QR saved as {filename}")

    auto_cleanup()


# -----------------------
# SHOW QR PREVIEW
# -----------------------
def preview(path):
    img = Image.open(path).resize((220, 220))
    tk_img = ImageTk.PhotoImage(img)
    preview_label.config(image=tk_img)
    preview_label.image = tk_img


# -----------------------
# UI SETUP (Professional Neon)
# -----------------------
root = tk.Tk()
root.title("Neon QR Generator")
root.geometry("520x680")
root.configure(bg="#0A0A0A")  # deep black for professional look

# Center container with better spacing
frame = tk.Frame(root, bg="#0A0A0A")
frame.pack(pady=35, padx=25)


# -----------------------
# PROFESSIONAL ANIMATED BORDER PULSE
# -----------------------
neon_colors = ["#00D9FF", "#00B8E6", "#0099CC", "#00B8E6", "#00D9FF"]
neon_index = 0

def pulse():
    global neon_index
    entry.configure(highlightbackground=neon_colors[neon_index])
    generate_btn.configure(highlightbackground=neon_colors[neon_index])
    neon_index = (neon_index + 1) % len(neon_colors)
    root.after(200, pulse)


# -----------------------
# PROFESSIONAL HOVER ANIMATION
# -----------------------
def on_enter(e):
    generate_btn.config(bg="#00D9FF", fg="#0A0A0A")

def on_leave(e):
    generate_btn.config(bg="#1A1A1A", fg="#00D9FF")

def on_entry_focus_in(e):
    entry.configure(highlightthickness=3)

def on_entry_focus_out(e):
    entry.configure(highlightthickness=2)


# -----------------------
# TITLE (Professional Neon)
# -----------------------
title = tk.Label(
    frame,
    text="QR Generator",
    fg="#00D9FF",
    bg="#0A0A0A",
    font=("Segoe UI", 26, "normal")
)
title.pack(pady=(0, 35))


# -----------------------
# INPUT BOX (Professional Neon Glow)
# -----------------------
entry = tk.Entry(
    frame,
    width=32,
    font=("Segoe UI", 13),
    bg="#151515",
    fg="#E0E0E0",
    insertbackground="#00D9FF",
    highlightthickness=2,
    highlightbackground="#00D9FF",
    highlightcolor="#00D9FF",
    relief="flat",
    bd=0
)
entry.pack(ipady=12, pady=15)
entry.bind("<FocusIn>", on_entry_focus_in)
entry.bind("<FocusOut>", on_entry_focus_out)


# -----------------------
# BUTTON (Professional Neon)
# -----------------------
generate_btn = tk.Button(
    frame,
    text="Generate QR Code",
    font=("Segoe UI", 13, "normal"),
    bg="#1A1A1A",
    fg="#00D9FF",
    activebackground="#00D9FF",
    activeforeground="#0A0A0A",
    relief="flat",
    width=18,
    pady=12,
    command=generate_qr,
    cursor="hand2",
    bd=0,
    highlightthickness=2,
    highlightbackground="#00D9FF"
)
generate_btn.pack(pady=25)

generate_btn.bind("<Enter>", on_enter)
generate_btn.bind("<Leave>", on_leave)


# -----------------------
# QR Preview (Professional Neon Frame)
# -----------------------
preview_frame = tk.Frame(
    root,
    bg="#00D9FF",
    relief="flat",
    bd=0
)
preview_frame.pack(pady=25)

inner_frame = tk.Frame(
    preview_frame,
    bg="#0A0A0A",
    relief="flat",
    bd=0
)
inner_frame.pack(padx=3, pady=3)

preview_label = tk.Label(
    inner_frame,
    bg="#0A0A0A"
)
preview_label.pack(padx=8, pady=8)


# -----------------------
# FOOTER (Professional Accent)
# -----------------------
footer = tk.Label(
    root,
    text="Auto-cleanup: 7 days retention",
    fg="#666666",
    bg="#0A0A0A",
    font=("Segoe UI", 9)
)
footer.pack(side="bottom", pady=25)


# Start animations
pulse()
auto_cleanup()

root.mainloop()
