import tkinter as tk
from database import init_db
from ui_login import LoginWindow
from ui_tasks import TodoApp
from auth import izveidot_lietotaju

def main():
    init_db()
    izveidot_lietotaju("admin", "admin123", "admin")

    login_root = tk.Tk()
    login_root.title("Pieteikšanās")
    login_app = LoginWindow(login_root)
    login_root.mainloop()

    if not login_app.user:
        return

    root = tk.Tk()
    TodoApp(root, login_app.user)
    root.mainloop()

if __name__ == "__main__":
    main()
