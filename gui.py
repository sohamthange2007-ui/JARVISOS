import psutil
import customtkinter as ctk
from tkinter.scrolledtext import ScrolledText
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
class JarvisGUI:
    def __init__(self):
        # Window
        self.window = ctk.CTk()
        self.window.title("JARVIS AI")
        self.window.geometry("950x600")

        # Title
        self.title = ctk.CTkLabel(
            self.window,
            text="🤖 JARVIS AI",
            font=("Arial", 30, "bold"),
        )
        self.title.pack(pady=10)

        # Main layout
        self.main = ctk.CTkFrame(self.window)
        self.main.pack(fill="both", expand=True, padx=10, pady=10)
        self.main.grid_columnconfigure((0, 1, 2), weight=1)

        # Left column
        self.left = ctk.CTkFrame(self.main)
        self.left.grid(row=0, column=0, sticky="nsew", padx=10)

        self.status = ctk.CTkLabel(self.left, text="💤 Sleeping", font=("Arial", 20))
        self.status.pack(pady=20)

        self.mic = ctk.CTkLabel(self.left, text="🎤", font=("Arial", 60))
        self.mic.pack(pady=20)

        # Center column
        self.center = ctk.CTkFrame(self.main)
        self.center.grid(row=0, column=1, sticky="nsew", padx=10)

        self.ai = ctk.CTkLabel(self.center, text="🔵", font=("Arial", 120))
        self.ai.pack(expand=True)


        # Right column
        self.right = ctk.CTkFrame(self.main)
        self.right.grid(row=0, column=2, sticky="nsew", padx=10)

        self.cpu = ctk.CTkLabel(self.right, text="CPU : -- %", font=("Arial", 18))
        self.cpu.pack(pady=10)

        self.ram = ctk.CTkLabel(self.right, text="RAM : -- %", font=("Arial", 18))
        self.ram.pack(pady=10)

        self.battery = ctk.CTkLabel(self.right, text="Battery : -- %", font=("Arial", 18))
        self.battery.pack(pady=10)

        self.time = ctk.CTkLabel(self.right, text="", font=("Arial", 18))
        self.time.pack(pady=20)

        # Chat area
        self.chat = ScrolledText(self.window, height=12, bg="#1E1E1E", fg="white", font=("Consolas", 12))
        self.chat.pack(fill="both", expand=True, padx=10, pady=10)
        self.chat.config(state="disabled")

        # Animation state
        self.ai_size = 120
        self.ai_growing = True

        self.mic_size = 60
        self.mic_growing = True

        # Start periodic updates and animations
        self.update_clock()
        self.update_system_info()
        self.animate_mic()
        self.animate_ai()

    def animate_ai(self):
        if self.ai_growing:
            self.ai_size += 2
            if self.ai_size >= 140:
                self.ai_growing = False
        else:
            self.ai_size -= 2
            if self.ai_size <= 120:
                self.ai_growing = True

        self.ai.configure(font=("Arial", self.ai_size))
        self.window.after(80, self.animate_ai)


    def animate_mic(self):
        if self.mic_growing:
            self.mic_size += 1
            if self.mic_size >= 70:
                self.mic_growing = False
        else:
            self.mic_size -= 1
            if self.mic_size <= 60:
                self.mic_growing = True

        self.mic.configure(font=("Arial", self.mic_size))
        self.window.after(120, self.animate_mic)


    def update_system_info(self):
        cpu = psutil.cpu_percent(interval=None)
        ram = psutil.virtual_memory().percent

        battery = psutil.sensors_battery()
        battery_text = f"{battery.percent}%" if battery else "N/A"

        self.cpu.configure(text=f"CPU : {cpu}%")
        self.ram.configure(text=f"RAM : {ram}%")
        self.battery.configure(text=f"Battery : {battery_text}")

        self.window.after(1000, self.update_system_info)

    def update_clock(self):
        self.time.configure(text=datetime.now().strftime("%I:%M:%S %p"))
        self.window.after(1000, self.update_clock)

    def set_status(self, text):
        self.status.configure(text=text)

    def add_message(self, sender, message):
        self.chat.config(state="normal")
        self.chat.insert("end", f"{sender}: {message}\n\n")
        self.chat.see("end")
        self.chat.config(state="disabled")

    def show_ai(self, message):
        """Display an AI message in the chat and update the status."""
        self.add_message("Jarvis", message)
        self.set_status("Speaking")

    def run(self):
        self.window.mainloop()


        