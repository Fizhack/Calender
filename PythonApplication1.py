import tkinter as tk
from tkinter import ttk
import time
import calendar
from datetime import datetime

class DigitalClockCalendar(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digital Clock with Calendar")
        self.resizable(False, False)

        # Digital Clock Label
        self.clock_label = ttk.Label(self, font=("Arial", 32), foreground="blue")
        self.clock_label.pack(pady=10)

        # Date Label
        self.date_label = ttk.Label(self, font=("Arial", 16))
        self.date_label.pack(pady=5)

        # Calendar Frame
        self.calendar_frame = ttk.Frame(self)
        self.calendar_frame.pack(padx=10, pady=10)

        self.current_year = datetime.now().year
        self.current_month = datetime.now().month

        self.create_calendar(self.current_year, self.current_month)
        self.update_clock()

    def update_clock(self):
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%A, %B %d, %Y")
        self.clock_label.config(text=current_time)
        self.date_label.config(text=current_date)
        self.after(1000, self.update_clock)

    def create_calendar(self, year, month):
        # Clear previous calendar
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()

        cal = calendar.monthcalendar(year, month)
        month_name = calendar.month_name[month]

        # Month and Year Label
        header = ttk.Label(self.calendar_frame, text=f"{month_name} {year}", font=("Arial", 14, "bold"))
        header.grid(row=0, column=0, columnspan=7, pady=5)

        # Weekday headers
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for idx, day in enumerate(days):
            ttk.Label(self.calendar_frame, text=day, font=("Arial", 10, "bold")).grid(row=1, column=idx, padx=2, pady=2)

        # Days
        for row_idx, week in enumerate(cal, start=2):
            for col_idx, day in enumerate(week):
                if day == 0:
                    label = ttk.Label(self.calendar_frame, text="", width=4)
                else:
                    label = ttk.Label(self.calendar_frame, text=str(day), width=4)
                    # Highlight today
                    if (year, month, day) == (datetime.now().year, datetime.now().month, datetime.now().day):
                        label.config(background="yellow")
                label.grid(row=row_idx, column=col_idx, padx=2, pady=2)

if __name__ == "__main__":
    app = DigitalClockCalendar()
    app.mainloop()
