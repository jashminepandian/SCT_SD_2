import tkinter as tk
from tkinter import ttk, messagebox
import random

class NumberGuessingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎲 Number Guessing Game")
        self.resizable(False, False)
        self.configure(bg="#e9f7ff")

        # State
        self.secret_number = None
        self.attempts = 0
        self.range_max = tk.IntVar(value=100)  # default difficulty

        # --- Styles ---
        self.title_label = {"bg": "#e9f7ff", "font": ("Segoe UI", 18, "bold")}
        self.big_label   = {"bg": "#e9f7ff", "font": ("Segoe UI", 14, "bold")}
        self.small_label = {"bg": "#e9f7ff", "font": ("Segoe UI", 11)}
        self.entry_style = {"font": ("Segoe UI", 12)}
        self.btn3d = {
            "font": ("Segoe UI", 12, "bold"),
            "relief": "raised",     # 3D look
            "bd": 6,                # border width for 3D depth
            "cursor": "hand2",
            "activebackground": "#bde0fe",
            "activeforeground": "#003049",
            "bg": "#8ecae6",
            "fg": "#073b4c",
            "highlightthickness": 0
        }
        self.btn3d_danger = {**self.btn3d, "bg": "#ff6b6b", "fg": "white", "activebackground": "#ffa3a3"}
        self.btn3d_ok = {**self.btn3d, "bg": "#80ed99", "fg": "#0b3d1f", "activebackground": "#b9f7c7"}

        # --- UI ---
        tk.Label(self, text="Guess the Number!", **self.title_label).grid(row=0, column=0, columnspan=3, pady=(16, 8))

        # Difficulty
        tk.Label(self, text="Difficulty (range):", **self.small_label).grid(row=1, column=0, sticky="e", padx=(16, 6))
        self.diff_combo = ttk.Combobox(self, state="readonly", values=["1–50", "1–100", "1–500", "1–1000"], width=10)
        self.diff_combo.grid(row=1, column=1, sticky="w")
        self.diff_combo.current(1)  # 1–100
        self.diff_combo.bind("<<ComboboxSelected>>", self.on_change_difficulty)

        # Entry
        tk.Label(self, text="Enter your guess:", **self.small_label).grid(row=2, column=0, sticky="e", padx=(16, 6), pady=(10, 0))
        self.guess_entry = tk.Entry(self, **self.entry_style, width=12, justify="center")
        self.guess_entry.grid(row=2, column=1, sticky="w", pady=(10, 0))
        self.guess_entry.bind("<Return>", lambda e: self.on_guess())

        # Buttons
        self.guess_btn = tk.Button(self, text="Guess", command=self.on_guess, **self.btn3d_ok, width=10)
        self.guess_btn.grid(row=2, column=2, padx=(10, 16), pady=(8, 0))

        self.new_btn = tk.Button(self, text="New Game  (Ctrl+N)", command=self.new_game, **self.btn3d, width=16)
        self.new_btn.grid(row=3, column=0, columnspan=2, pady=10, padx=(16, 6), sticky="w")

        self.quit_btn = tk.Button(self, text="Quit", command=self.quit, **self.btn3d_danger, width=10)
        self.quit_btn.grid(row=3, column=2, pady=10, padx=(10, 16), sticky="e")

        # Feedback + attempts
        self.feedback_var = tk.StringVar(value="I have chosen a number. Start guessing!")
        self.feedback = tk.Label(self, textvariable=self.feedback_var, **self.big_label)
        self.feedback.grid(row=4, column=0, columnspan=3, pady=(6, 4))

        self.attempts_var = tk.StringVar(value="Attempts: 0")
        tk.Label(self, textvariable=self.attempts_var, **self.small_label).grid(row=5, column=0, columnspan=3)

        # History
        tk.Label(self, text="Your guesses:", **self.small_label).grid(row=6, column=0, columnspan=3, pady=(10, 2))
        self.history = tk.Listbox(self, height=6, width=36, font=("Consolas", 11), activestyle="none")
        self.history.grid(row=7, column=0, columnspan=3, padx=16, pady=(0, 14))

        # Shortcuts
        self.bind_all("<Control-n>", lambda e: self.new_game())

        # Kick off
        self.new_game()

    # --- Logic ---
    def on_change_difficulty(self, _event=None):
        text = self.diff_combo.get()
        self.range_max.set(int(text.split("–")[1]))
        self.new_game()

    def new_game(self):
        self.secret_number = random.randint(1, self.range_max.get())
        self.attempts = 0
        self.attempts_var.set("Attempts: 0")
        self.feedback_var.set(f"New game started! Guess a number between 1 and {self.range_max.get()}.")
        self.history.delete(0, tk.END)
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

    def on_guess(self):
        raw = self.guess_entry.get().strip()
        if not raw:
            messagebox.showwarning("Input needed", "Please enter a number.")
            return
        try:
            guess = int(raw)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a whole number.")
            return

        if not (1 <= guess <= self.range_max.get()):
            messagebox.showwarning("Out of range", f"Enter a number between 1 and {self.range_max.get()}.")
            return

        self.attempts += 1
        self.attempts_var.set(f"Attempts: {self.attempts}")
        self.history.insert(tk.END, f"{self.attempts:02d}: {guess}")

        if guess < self.secret_number:
            self.feedback_var.set("Too low! Try again.")
        elif guess > self.secret_number:
            self.feedback_var.set("Too high! Try again.")
        else:
            self.feedback_var.set(f"🎉 Correct! {guess} is the number.")
            messagebox.showinfo("Winner!", f"🎉 Congratulations!\nYou guessed it in {self.attempts} attempts.\n\nNumber was: {self.secret_number}")

        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

if __name__ == "__main__":
    app = NumberGuessingApp()
    app.mainloop()
