import tkinter as tk
from tkinter import messagebox
from auth import parbaudit_lietotaju, izveidot_lietotaju


class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Pieteikšanās")
        self.root.geometry("400x400")
        self.root.configure(bg="black")

        self.user = None

        self.build_ui()

    def build_ui(self):
        tk.Label(
            self.root,
            text="Lietotāja sistēma",
            bg="black",
            fg="white",
            font=("Verdana", 18, "bold")
        ).pack(pady=30)

        tk.Label(
            self.root,
            text="Lietotājvārds",
            bg="black",
            fg="white",
            font=("Verdana", 12)
        ).pack()

        self.username_entry = tk.Entry(
            self.root,
            bg="gray40",
            fg="white",
            insertbackground="white",
            font=("Verdana", 12),
            width=25
        )
        self.username_entry.pack(pady=5)

        tk.Label(
            self.root,
            text="Parole",
            bg="black",
            fg="white",
            font=("Verdana", 12)
        ).pack()

        self.password_entry = tk.Entry(
            self.root,
            show="*",
            bg="gray40",
            fg="white",
            insertbackground="white",
            font=("Verdana", 12),
            width=25
        )
        self.password_entry.pack(pady=5)

        tk.Button(
            self.root,
            text="Pieteikties",
            bg="gray40",
            fg="white",
            font=("Verdana", 10, "bold"),
            width=15,
            command=self.login
        ).pack(pady=15)

        tk.Button(
            self.root,
            text="Reģistrēties",
            bg="gray40",
            fg="white",
            font=("Verdana", 10, "bold"),
            width=15,
            command=self.register
        ).pack()

    def login(self):
        lietotajvards = self.username_entry.get().strip()
        parole = self.password_entry.get().strip()

        user = parbaudit_lietotaju(lietotajvards, parole)

        if user:
            self.user = user
            self.root.destroy()
        else:
            messagebox.showerror("Kļūda", "Nepareizs lietotājvārds vai parole.")

    def register(self):
        lietotajvards = self.username_entry.get().strip()
        parole = self.password_entry.get().strip()

        ok, zinja = izveidot_lietotaju(lietotajvards, parole)

        if ok:
            messagebox.showinfo("Veiksmīgi", "Lietotājs izveidots. Tagad vari pieteikties.")
        else:
            messagebox.showerror("Kļūda", zinja)
