import tkinter as tk
from tkinter import messagebox
from auth import izveidot_lietotaju

class Registracija:
    def __init__(self, root):
        root.title("Reģistrācija")
        root.configure(bg="#1e1e1e")

        tk.Label(root, text="Lietotājvārds", fg="white", bg="#1e1e1e").pack()
        self.user = tk.Entry(root)
        self.user.pack()

        tk.Label(root, text="Parole", fg="white", bg="#1e1e1e").pack()
        self.passw = tk.Entry(root, show="*")
        self.passw.pack()

        tk.Button(root, text="Izveidot kontu", command=self.register).pack(pady=10)

    def register(self):
        ok, msg = izveidot_lietotaju(self.user.get(), self.passw.get())
        if ok:
            messagebox.showinfo("OK", "Lietotājs izveidots!")
        else:
            messagebox.showerror("Kļūda", msg)
