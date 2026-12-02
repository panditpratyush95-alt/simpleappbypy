import tkinter as tk
from tkinter import messagebox
import time
import threading

class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro Timer 🍅")
        self.root.geometry("300x200")
        self.root.resizable(False, False)

        # Timer settings (in seconds)
        self.WORK_TIME = 25 * 60
        self.SHORT_BREAK = 5 * 60
        self.LONG_BREAK = 15 * 60
        self.CYCLES_BEFORE_LONG = 4

        self.remaining = self.WORK_TIME
        self.running = False
        self.phase = "work"  # "work", "short_break", "long_break"
        self.cycle_count = 0

        # UI elements
        self.label_phase = tk.Label(root, text="Work Time", font=("Arial", 14))
        self.label_phase.pack(pady=10)

        self.label_timer = tk.Label(root, text=self.format_time(self.WORK_TIME), font=("Arial", 40))
        self.label_timer.pack()

        self.btn_start = tk.Button(root, text="Start", command=self.start_timer)
        self.btn_start.pack(side=tk.LEFT, padx=10, pady=20)

        self.btn_pause = tk.Button(root, text="Pause", command=self.pause_timer, state=tk.DISABLED)
        self.btn_pause.pack(side=tk.LEFT, padx=10)

        self.btn_reset = tk.Button(root, text="Reset", command=self.reset_timer)
        self.btn_reset.pack(side=tk.LEFT, padx=10)

        self.update_display()

    def format_time(self, seconds):
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins:02d}:{secs:02d}"

    def update_display(self):
        self.label_timer.config(text=self.format_time(self.remaining))
        phase_names = {
            "work": "Work Time 💪",
            "short_break": "Short Break ☕",
            "long_break": "Long Break 🛌"
        }
        self.label_phase.config(text=phase_names[self.phase])

    def start_timer(self):
        if not self.running:
            self.running = True
            self.btn_start.config(state=tk.DISABLED)
            self.btn_pause.config(state=tk.NORMAL)
            self.btn_reset.config(state=tk.DISABLED)
            threading.Thread(target=self.run_timer, daemon=True).start()

    def pause_timer(self):
        self.running = False
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.btn_reset.config(state=tk.NORMAL)

    def reset_timer(self):
        self.running = False
        self.remaining = self.WORK_TIME
        self.phase = "work"
        self.cycle_count = 0
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.update_display()

    def run_timer(self):
        while self.running and self.remaining > 0:
            time.sleep(1)
            if not self.running:
                break
            self.remaining -= 1
            self.update_display()

        if self.running:
            self.running = False
            self.root.after(0, self.on_timer_finish)

    def on_timer_finish(self):
        if self.phase == "work":
            self.cycle_count += 1
            if self.cycle_count % self.CYCLES_BEFORE_LONG == 0:
                self.phase = "long_break"
                self.remaining = self.LONG_BREAK
                messagebox.showinfo("Pomodoro", "Long break time! 🛌")
            else:
                self.phase = "short_break"
                self.remaining = self.SHORT_BREAK
                messagebox.showinfo("Pomodoro", "Short break! ☕")
        else:
            self.phase = "work"
            self.remaining = self.WORK_TIME
            messagebox.showinfo("Pomodoro", "Back to work! 💪")

        self.update_display()
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.btn_reset.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroTimer(root)
    root.mainloop()