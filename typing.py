import tkinter as tk
import time
import random

# Sentences to type
texts = [
    "Python makes programming fun and powerful.",
    "Practice typing to increase your speed and accuracy.",
    "Artificial intelligence is transforming the world.",
    "Coding every day improves logical thinking skills.",
]

class TypingTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("700x400")

        self.text_to_type = random.choice(texts)

        self.label = tk.Label(root, text="Typing Speed Test", font=("Arial", 24))
        self.label.pack(pady=10)

        self.text_label = tk.Label(root, text=self.text_to_type,
                                   font=("Arial", 14), wraplength=650, fg="blue")
        self.text_label.pack(pady=20)

        self.entry = tk.Entry(root, width=80, font=("Arial", 14))
        self.entry.pack()
        self.entry.bind("<KeyPress>", self.start_timer)

        self.result_label = tk.Label(root, text="", font=("Arial", 16))
        self.result_label.pack(pady=20)

        self.start_time = None

        self.button = tk.Button(root, text="Check Result", font=("Arial", 14),
                                command=self.calculate_result)
        self.button.pack()

    def start_timer(self, event):
        if self.start_time is None:
            self.start_time = time.time()

    def calculate_result(self):
        end_time = time.time()
        time_taken = end_time - self.start_time

        typed_text = self.entry.get()

        # Calculate Words Per Minute
        words = len(typed_text.split())
        wpm = words / (time_taken / 60)

        # Calculate Accuracy
        correct_chars = 0
        for i, c in enumerate(typed_text):
            if i < len(self.text_to_type) and c == self.text_to_type[i]:
                correct_chars += 1

        accuracy = (correct_chars / len(self.text_to_type)) * 100

        result = f"WPM: {wpm:.2f}\nAccuracy: {accuracy:.2f}%\nTime: {time_taken:.2f} sec"
        self.result_label.config(text=result)

# Run App
root = tk.Tk()
TypingTest(root)
root.mainloop()
