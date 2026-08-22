import subprocess
import threading
import tkinter as tk
from tkinter import filedialog, scrolledtext, ttk

CLAMSCAN_PATH = r"C:\Program Files\ClamAV\clamscan.exe"

LIGHT = {"bg": "#f0f0f0", "fg": "#000000", "text_bg": "#ffffff"}
DARK = {"bg": "#2b2b2b", "fg": "#e0e0e0", "text_bg": "#1e1e1e"}
dark_mode = False

def apply_theme():
    theme = DARK if dark_mode else LIGHT
    root.config(bg=theme["bg"])
    for widget in (button, status, theme_button):
        widget.config(bg=theme["bg"], fg=theme["fg"])
    output.config(bg=theme["text_bg"], fg=theme["fg"], insertbackground=theme["fg"])

def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode
    theme_button.config(text="☀️ Light Mode" if dark_mode else "🌙 Dark Mode")
    apply_theme()

def scan_apk():
    path = filedialog.askopenfilename(filetypes=[("APK files", "*.apk")])
    if not path:
        return

    button.config(state="disabled")
    output.delete("1.0", tk.END)
    progress.start(10)  # indeterminate animation — we don't know total scan time upfront
    status.config(text=f"Scanning {path} ...")

    # Run the actual scan on a separate thread so the GUI stays responsive
    threading.Thread(target=run_scan, args=(path,), daemon=True).start()

def run_scan(path):
    try:
        process = subprocess.Popen(
            [CLAMSCAN_PATH, "-v", path],  # -v = verbose, prints each file as it's checked
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, bufsize=1
        )
    except FileNotFoundError:
        root.after(0, finish_scan, f"Could not find clamscan.exe at:\n{CLAMSCAN_PATH}", False)
        return

    full_output = []
    for line in process.stdout:
        full_output.append(line)
        root.after(0, append_line, line)

    process.wait()
    clean = "Infected files: 0" in "".join(full_output)
    root.after(0, finish_scan, "".join(full_output), clean)

def append_line(line):
    output.insert(tk.END, line)
    output.see(tk.END)  # auto-scroll so the latest activity is always visible

def finish_scan(full_text, clean):
    progress.stop()
    button.config(state="normal")
    status.config(text="✅ Clean" if clean else "⚠️ Malware detected!")

root = tk.Tk()
root.title("APK Scanner")
root.geometry("600x450")

button = tk.Button(root, text="Choose APK to Scan", command=scan_apk)
button.pack(pady=10)

theme_button = tk.Button(root, text="🌙 Dark Mode", command=toggle_theme)
theme_button.pack(pady=(0, 10))

progress = ttk.Progressbar(root, mode="indeterminate")
progress.pack(fill="x", padx=10)

status = tk.Label(root, text="Idle")
status.pack(pady=5)

output = scrolledtext.ScrolledText(root)
output.pack(fill="both", expand=True, padx=10, pady=10)

apply_theme()
root.mainloop()
