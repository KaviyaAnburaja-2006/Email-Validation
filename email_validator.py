import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import re
from collections import Counter
import matplotlib.pyplot as plt

# ================= EMAIL UTILITIES =================
def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    return re.match(pattern, email) is not None

def email_strength(email):
    if len(email) < 10:
        return "Weak"
    elif len(email) < 18:
        return "Medium"
    return "Strong"

def mask_email(email):
    try:
        name, domain = email.split("@")
        return name[:2] + "****@" + domain
    except:
        return email


# ================= MAIN APP =================
class EmailValidatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Email Validator Pro")
        self.geometry("800x560")
        self.resizable(False, False)
        self.configure(bg="black")

        self.valid_emails = []
        self.invalid_emails = []

        container = tk.Frame(self, bg="black")
        container.pack(fill="both", expand=True)

        self.frames = {}
        for Page in (HomePage, SinglePage, BulkPage, FilePage, ResultPage, StatsPage):
            frame = Page(container, self)
            self.frames[Page.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomePage")

    def show_frame(self, name):
        frame = self.frames[name]
        frame.tkraise()
        if hasattr(frame, "refresh"):
            frame.refresh()


# ================= HOME =================
class HomePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")

        card = tk.Frame(self, bg="#1E1E1E", bd=2, relief="ridge")
        card.place(relx=0.5, rely=0.5, anchor="center", width=500, height=380)

        tk.Label(card, text="Email Validator Pro",
                 font=("Segoe UI", 22, "bold"),
                 bg="#1E1E1E", fg="white").pack(pady=25)

        ttk.Button(card, text="Single Email Validation",
                   command=lambda: app.show_frame("SinglePage")).pack(pady=6)
        ttk.Button(card, text="Bulk Validation",
                   command=lambda: app.show_frame("BulkPage")).pack(pady=6)
        ttk.Button(card, text="Upload Email File",
                   command=lambda: app.show_frame("FilePage")).pack(pady=6)
        ttk.Button(card, text="Statistics & Analysis",
                   command=lambda: app.show_frame("StatsPage")).pack(pady=6)


# ================= SINGLE EMAIL =================
class SinglePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")
        self.app = app

        card = tk.Frame(self, bg="#1E1E1E", bd=2, relief="ridge")
        card.place(relx=0.5, rely=0.5, anchor="center", width=520, height=350)

        tk.Label(card, text="Single Email Validation",
                 font=("Segoe UI", 16),
                 bg="#1E1E1E", fg="white").pack(pady=20)

        self.entry = tk.Entry(card, width=42)
        self.entry.pack(pady=10)
        self.entry.bind("<KeyRelease>", self.check_email)

        self.result = tk.Label(card, font=("Segoe UI", 12),
                               bg="#1E1E1E", fg="white")
        self.result.pack(pady=10)

        ttk.Button(card, text="Back",
                   command=lambda: app.show_frame("HomePage")).pack(pady=10)

    def check_email(self, e=None):
        email = self.entry.get().strip()
        self.app.valid_emails.clear()
        self.app.invalid_emails.clear()

        if not email:
            self.result.config(text="")
            return

        if is_valid_email(email):
            strength = email_strength(email)
            self.result.config(
                text=f"✔ Valid Email\nStrength: {strength}",
                fg="lightgreen"
            )
            self.app.valid_emails.append(email)
        else:
            self.result.config(text="✘ Invalid Email", fg="red")
            self.app.invalid_emails.append(email)


# ================= BULK =================
class BulkPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")
        self.app = app

        tk.Label(self, text="Bulk Email Validation",
                 font=("Segoe UI", 16),
                 bg="black", fg="white").pack(pady=10)

        self.text = tk.Text(self, width=80, height=14,
                            bg="#1E1E1E", fg="white",
                            insertbackground="white")
        self.text.pack(pady=10)

        ttk.Button(self, text="Validate",
                   command=self.validate).pack(pady=5)
        ttk.Button(self, text="Back",
                   command=lambda: app.show_frame("HomePage")).pack()

    def validate(self):
        emails = set(self.text.get("1.0", tk.END).splitlines())
        self.app.valid_emails.clear()
        self.app.invalid_emails.clear()

        for e in emails:
            e = e.strip()
            if not e:
                continue
            if is_valid_email(e):
                self.app.valid_emails.append(e)
            else:
                self.app.invalid_emails.append(e)

        self.app.show_frame("ResultPage")


# ================= FILE UPLOAD =================
class FilePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")
        self.app = app

        tk.Label(self, text="Upload Email File",
                 font=("Segoe UI", 16),
                 bg="black", fg="white").pack(pady=20)

        ttk.Button(self, text="Choose File",
                   command=self.upload).pack(pady=10)
        ttk.Button(self, text="Back",
                   command=lambda: app.show_frame("HomePage")).pack()

    def upload(self):
        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("CSV Files", "*.csv")]
        )
        if not path:
            return

        self.app.valid_emails.clear()
        self.app.invalid_emails.clear()

        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                email = line.strip()
                if is_valid_email(email):
                    self.app.valid_emails.append(email)
                else:
                    self.app.invalid_emails.append(email)

        self.app.show_frame("ResultPage")


# ================= RESULTS =================
class ResultPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")
        self.app = app

        tk.Label(self, text="Validation Results",
                 font=("Segoe UI", 16),
                 bg="black", fg="white").pack(pady=10)

        self.box = tk.Text(self, width=90, height=14,
                           bg="#1E1E1E", fg="white",
                           insertbackground="white")
        self.box.pack()

        ttk.Button(self, text="Export Results",
                   command=self.export).pack(pady=5)
        ttk.Button(self, text="Back Home",
                   command=lambda: app.show_frame("HomePage")).pack()

    def refresh(self):
        self.box.delete("1.0", tk.END)

        self.box.insert(tk.END, "VALID EMAILS\n")
        for e in self.app.valid_emails:
            self.box.insert(tk.END, f"✔ {mask_email(e)}\n")

        self.box.insert(tk.END, "\nINVALID EMAILS\n")
        for e in self.app.invalid_emails:
            self.box.insert(tk.END, f"✘ {e}\n")

    def export(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if not path:
            return
        with open(path, "w") as f:
            f.write("\n".join(self.app.valid_emails))
        messagebox.showinfo("Export", "Results exported successfully")


# ================= STATS =================
class StatsPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="black")
        self.app = app

        self.label = tk.Label(self, font=("Segoe UI", 14),
                              bg="black", fg="white")
        self.label.pack(pady=20)

        ttk.Button(self, text="Show Domain Chart",
                   command=self.chart).pack(pady=5)
        ttk.Button(self, text="Back",
                   command=lambda: app.show_frame("HomePage")).pack()

    def refresh(self):
        v = len(self.app.valid_emails)
        i = len(self.app.invalid_emails)
        self.label.config(text=f"Valid Emails: {v}\nInvalid Emails: {i}")

    def chart(self):
        domains = [e.split("@")[1] for e in self.app.valid_emails]
        if not domains:
            messagebox.showinfo("Chart", "No valid emails")
            return

        data = Counter(domains)
        plt.bar(data.keys(), data.values())
        plt.title("Domain Distribution")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


# ================= RUN =================
if __name__ == "__main__":
    EmailValidatorApp().mainloop()