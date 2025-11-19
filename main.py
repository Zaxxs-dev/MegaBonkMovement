import tkinter as tk
from tkinter import ttk
import threading
import time
import keyboard
import webbrowser

# ---------------------------
# Auto-Jump & Auto-Strafe Logic
# ---------------------------

auto_jump_enabled = False
auto_strafe_enabled = False
jump_hotkey = "space"
running = True  # thread control

def hold_listener():
    """Background thread that listens for the jump hotkey."""
    global running
    while running:
        if auto_jump_enabled and keyboard.is_pressed(jump_hotkey):
            # spam space every 0.05 seconds
            keyboard.press_and_release("space")
            if auto_strafe_enabled:
                keyboard.press_and_release("d")

            time.sleep(0.05)
        else:
            time.sleep(0.01)

# Start listener thread
listener_thread = threading.Thread(target=hold_listener, daemon=True)
listener_thread.start()

# ---------------------------
# GUI Setup
# ---------------------------

root = tk.Tk()
root.title("Game Helper GUI")
root.geometry("400x250")

style = ttk.Style()

def make_dark():
    root.configure(bg="#2b2b2b")
    style.configure("TFrame", background="#2b2b2b")
    style.configure("TButton", background="#3c3f41", foreground="white")
    style.configure("TLabel", background="#2b2b2b", foreground="white")

def make_light():
    root.configure(bg="#f0f0f0")
    style.configure("TFrame", background="#f0f0f0")
    style.configure("TButton", background="#e0e0e0", foreground="black")
    style.configure("TLabel", background="#f0f0f0", foreground="black")

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

# ---------------------------
# Main Tab
# ---------------------------
main_tab = ttk.Frame(notebook)
notebook.add(main_tab, text="Main")

# Auto-Jump Toggle
def toggle_autojump():
    global auto_jump_enabled
    auto_jump_enabled = not auto_jump_enabled
    aj_button.config(text=f"Auto-Jump: {'ON' if auto_jump_enabled else 'OFF'}")
    if not auto_jump_enabled:
        disable_autostrafe()

def disable_autostrafe():
    global auto_strafe_enabled
    auto_strafe_enabled = False
    as_button.config(text="Auto-Strafe: OFF")

aj_button = ttk.Button(main_tab, text="Auto-Jump: OFF", command=toggle_autojump)
aj_button.pack(pady=10)

# Hotkey Selection
hotkey_label = ttk.Label(main_tab, text="Hotkey for Auto-Jump:")
hotkey_label.pack()

hotkey_var = tk.StringVar(value="space")

def set_hotkey(*args):
    global jump_hotkey
    jump_hotkey = hotkey_var.get()

hotkey_dropdown = ttk.Combobox(main_tab, textvariable=hotkey_var, values=["space", "shift", "ctrl", "alt"], state="readonly")
hotkey_dropdown.pack()
hotkey_dropdown.bind("<<ComboboxSelected>>", set_hotkey)

# Auto-Strafe Toggle (only works if Auto-Jump is ON)
def toggle_autostrafe():
    global auto_strafe_enabled
    if not auto_jump_enabled:
        return  # can't enable
    auto_strafe_enabled = not auto_strafe_enabled
    as_button.config(text=f"Auto-Strafe: {'ON' if auto_strafe_enabled else 'OFF'}")

as_button = ttk.Button(main_tab, text="Auto-Strafe: OFF", command=toggle_autostrafe)
as_button.pack(pady=10)

# ---------------------------
# Miscellaneous Tab
# ---------------------------
misc_tab = ttk.Frame(notebook)
notebook.add(misc_tab, text="Miscellaneous")

theme_label = ttk.Label(misc_tab, text="Theme:")
theme_label.pack(pady=5)

dark_btn = ttk.Button(misc_tab, text="Dark Mode", command=make_dark)
dark_btn.pack(pady=3)

light_btn = ttk.Button(misc_tab, text="Light Mode", command=make_light)
light_btn.pack(pady=3)

def open_github():
    webbrowser.open("https://github.com/Zaxxs-dev")

github_btn = ttk.Button(misc_tab, text="GitHub Page", command=open_github)
github_btn.pack(pady=10)

quit_btn = ttk.Button(misc_tab, text="Quit", command=root.quit)
quit_btn.pack(pady=10)

# Start with light theme
make_light()

root.mainloop()
running = False
