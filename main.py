
import tkinter as tk
from tkinter import messagebox
import time


# ==========================================
# 1. SIMULATED OHBOT
# ==========================================

class MockOhBot:

    def notify(self, message):
        print("[OhBot says]:", message)

    def nod(self):
        print("[OhBot action]: Nodding head")

    def look_around(self):
        print("[OhBot action]: Moving eyes")

    def time_over(self):
        print("[OhBot says]: Presentation time is over!")
        print("[OhBot action]: Nodding head")


# ==========================================
# 2. PRESENTATION TIMER
# ==========================================

class PresentationTimer:

    def __init__(self, root):

        self.root = root
        self.robot = MockOhBot()

        self.duration = 0
        self.remaining = 0

        self.running = False
        self.paused = False

        self.last_remaining = 0
        self.alerts = [300, 120, 60]
        self.triggered_alerts = set()

        self.start_time = None
        self.pause_time = 0
        self.last_tick = None

        self.create_interface()

    # ======================================
    # 3. GRAPHICAL INTERFACE
    # ======================================

    def create_interface(self):

        self.root.title("OhBot Presentation TimeTracker")
        self.root.geometry("550x400")

        title = tk.Label(
            self.root,
            text="Presentation TimeTracker",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=20)

        tk.Label(
            self.root,
            text="Presentation duration (minutes):",
            font=("Arial", 12)
        ).pack()

        self.duration_entry = tk.Entry(
            self.root,
            font=("Arial", 14),
            justify="center"
        )
        self.duration_entry.insert(0, "15")
        self.duration_entry.pack(pady=10)

        self.timer_label = tk.Label(
            self.root,
            text="15:00",
            font=("Arial", 45, "bold"),
            fg="green"
        )
        self.timer_label.pack(pady=20)

        self.status_label = tk.Label(
            self.root,
            text="Ready to start",
            font=("Arial", 12)
        )
        self.status_label.pack(pady=10)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="Start",
            command=self.start,
            width=12
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Pause",
            command=self.pause,
            width=12
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Reset",
            command=self.reset,
            width=12
        ).grid(row=0, column=2, padx=5)

    # ======================================
    # 4. START TIMER
    # ======================================

    def start(self):

        if self.running:
            return

        if not self.paused:

            try:
                minutes = int(self.duration_entry.get())

                if minutes <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid duration",
                    "Please enter a positive number of minutes."
                )
                return

            self.duration = minutes * 60
            self.remaining = self.duration
            self.triggered_alerts.clear()

        self.running = True
        self.paused = False

        self.start_time = time.monotonic()
        self.last_tick = self.start_time

        self.status_label.config(text="Presentation in progress")

        self.update_timer()

    # ======================================
    # 5. PAUSE TIMER
    # ======================================

    def pause(self):

        if self.running:

            self.running = False
            self.paused = True

            self.status_label.config(text="Presentation paused")

    # ======================================
    # 6. RESET TIMER
    # ======================================

    def reset(self):

        self.running = False
        self.paused = False

        self.remaining = 0
        self.triggered_alerts.clear()

        self.timer_label.config(
            text="00:00",
            fg="green"
        )

        self.status_label.config(text="Ready to start")

    # ======================================
    # 7. UPDATE TIMER
    # ======================================

    def update_timer(self):

        if not self.running:
            return

        now = time.monotonic()

        elapsed = now - self.last_tick
        self.last_tick = now

        previous = self.remaining
        self.remaining = max(0, self.remaining - elapsed)

        self.check_alerts(previous, self.remaining)

        minutes = int(self.remaining // 60)
        seconds = int(self.remaining % 60)

        self.timer_label.config(
            text=f"{minutes:02d}:{seconds:02d}"
        )

        if self.remaining <= 60:
            self.timer_label.config(fg="red")
        elif self.remaining <= 120:
            self.timer_label.config(fg="orange")
        else:
            self.timer_label.config(fg="green")

        if self.remaining <= 0:

            self.running = False
            self.status_label.config(text="Time is over!")

            self.robot.time_over()
            messagebox.showinfo(
                "Time is over",
                "The presentation time has ended!"
            )

            return

        self.root.after(200, self.update_timer)

    # ======================================
    # 8. TIME ALERTS
    # ======================================

    def check_alerts(self, previous, current):

        for alert in self.alerts:

            if (
                previous > alert >= current
                and alert not in self.triggered_alerts
            ):

                self.triggered_alerts.add(alert)

                if alert == 300:
                    self.robot.notify(
                        "Five minutes remaining"
                    )

                elif alert == 120:
                    self.robot.notify(
                        "Two minutes remaining"
                    )
                    self.robot.nod()

                elif alert == 60:
                    self.robot.notify(
                        "One minute remaining"
                    )
                    self.robot.look_around()


# ==========================================
# 9. RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = PresentationTimer(root)

    root.mainloop()

