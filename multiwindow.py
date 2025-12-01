import tkinter as tk

# --- First window ---
win1 = tk.Tk()
win1.title("Display 1")
label1 = tk.Label(win1, text="This is Display Window 1", font=("Arial", 18))
label1.pack(padx=20, pady=20)

# --- Second window ---
win2 = tk.Toplevel()
win2.title("Display 2")
label2 = tk.Label(win2, text="This is Display Window 2", font=("Arial", 18))
label2.pack(padx=20, pady=20)

# --- Third window ---
win3 = tk.Toplevel()
win3.title("Display 3")
label3 = tk.Label(win3, text="This is Display Window 3", font=("Arial", 18))
label3.pack(padx=20, pady=20)

# Start app
win1.mainloop()
