import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
from models import (
    dabut_lietotaja_uzdevumus,
    dabut_visus_uzdevumus,
    pievienot_uzdevumu,
    atjaunot_statusu,
    dzest_uzdevumu
)

class TodoApp:
    def __init__(self, root, user):
        self.root = root
        self.user = user

        self.root.title(
            f"Uzdevumu saraksts – {user['lietotajvards']} ({user['loma']})"
        )
        self.root.geometry("600x670")
        self.root.configure(bg="black")

        self.uzdevumi = []
        self.display_tasks = []
        self.hide_done = tk.BooleanVar()

        self.build_ui()
        self.load_tasks()
        self.refresh_list()
        self.check_reminders()

    def build_ui(self):
        container = tk.Frame(self.root, bg="black")
        container.pack(pady=20)

        title = tk.Label(
            container,
            text="Uzdevumu žurnāls",
            bg="black",
            fg="white",
            font=("Verdana", 20, "bold")
        )
        title.pack(pady=20)

        tk.Checkbutton(
            container,
            text="Slēpt izpildītos",
            variable=self.hide_done,
            command=self.update_list,
            bg="black",
            fg="white",
            selectcolor="black",
            font=("Verdana", 10)
        ).pack()

        self.task_listbox = tk.Listbox(
            container,
            bg="gray20",
            fg="white",
            font=("Verdana", 12),
            width=55,
            height=15,
            selectbackground="gray40",
            bd=2,
            relief="solid"
        )
        self.task_listbox.pack(pady=10)

        input_frame = tk.Frame(container, bg="black")
        input_frame.pack(pady=20)

        self.task_entry = tk.Entry(
            input_frame,
            bg="gray40",
            fg="white",
            insertbackground="white",
            font=("Verdana", 12),
            width=25,
            bd=2,
            relief="solid"
        )
        self.task_entry.grid(row=0, column=0, padx=5)

        self.reminder_entry = tk.Entry(
            input_frame,
            bg="gray40",
            fg="white",
            insertbackground="white",
            font=("Verdana", 12),
            width=20,
            bd=2,
            relief="solid"
        )
        self.reminder_entry.insert(0, "Atgādinājums stundās (max 48)")
        self.reminder_entry.grid(row=0, column=1, padx=5)

        tk.Button(
            input_frame,
            text="Pievienot",
            bg="gray40",
            fg="white",
            font=("Verdana", 10, "bold"),
            width=8,
            command=self.add_task
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            container,
            text="Atzīmēt kā izpildītu",
            bg="gray40",
            fg="white",
            font=("Verdana", 10, "bold"),
            command=self.toggle_done
        ).pack(pady=5)

        tk.Button(
            container,
            text="Dzēst uzdevumu",
            bg="gray40",
            fg="white",
            font=("Verdana", 10, "bold"),
            command=self.delete_task
        ).pack(pady=5)

    def load_tasks(self):
        if self.user["loma"] == "admin":
            self.uzdevumi = dabut_visus_uzdevumus()
        else:
            self.uzdevumi = dabut_lietotaja_uzdevumus(self.user["id"])
        self.update_list()

    def update_list(self):
        self.task_listbox.delete(0, tk.END)

        self.display_tasks = [
            u for u in self.uzdevumi
            if not (self.hide_done.get() and u["pabeigts"])
        ]

        self.display_tasks.sort(key=lambda u: (
            u["atgadinajums"] is None,
            u["atgadinajums"] or datetime.max
        ))

        for u in self.display_tasks:
            mark = "✔ " if u["pabeigts"] else "☐ "
            text = u["teksts"]
            reminder_text = ""

            if u["atgadinajums"] and not u["pabeigts"]:
                delta = u["atgadinajums"] - datetime.now()
                hours_left = delta.total_seconds() / 3600
                if hours_left > 0:
                    reminder_text = f" ({hours_left:.1f}h līdz termiņam)"
                else:
                    reminder_text = " (jāizpilda!)"

            if self.user["loma"] == "admin" and "lietotajs" in u:
                display = f"{mark}[{u['lietotajs']}] {text}{reminder_text}"
            else:
                display = mark + text + reminder_text

            self.task_listbox.insert(tk.END, display)

    def add_task(self):
        text = self.task_entry.get().strip()
        reminder_text = self.reminder_entry.get().strip()

        if not text:
            messagebox.showwarning("Kļūda", "Uzdevums nevar būt tukšs.")
            return

        reminder_time = None
        if reminder_text and "Atgādinājums" not in reminder_text:
            try:
                hours = float(reminder_text)
                reminder_time = datetime.now() + timedelta(hours=hours)
            except:
                pass

        pievienot_uzdevumu(self.user["id"], text, reminder_time)
        self.task_entry.delete(0, tk.END)
        self.load_tasks()

    def toggle_done(self):
        try:
            i = self.task_listbox.curselection()[0]
            u = self.display_tasks[i]
            atjaunot_statusu(u["id"], not u["pabeigts"])
            self.load_tasks()
        except:
            messagebox.showwarning("Kļūda", "Lūdzu, atlasiet uzdevumu.")

    def delete_task(self):
        try:
            i = self.task_listbox.curselection()[0]
            dzest_uzdevumu(self.display_tasks[i]["id"])
            self.load_tasks()
        except:
            messagebox.showwarning("Kļūda", "Lūdzu, atlasiet uzdevumu.")

    def check_reminders(self):
        now = datetime.now()
        for u in self.uzdevumi:
            if u["atgadinajums"] and not u["pabeigts"] and now >= u["atgadinajums"]:
                messagebox.showinfo("Atgādinājums", u["teksts"])
        self.root.after(60000, self.check_reminders)

    def refresh_list(self):
        self.load_tasks()
        self.root.after(60000, self.refresh_list)
