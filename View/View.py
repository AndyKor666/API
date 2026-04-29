import tkinter as tk
from tkinter import ttk

class CurrencyView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Currency Converter")
        self.geometry("320x360")
        self.configure(bg="#f5f5f5")  # Light gray background

        self.main_font = ("Segoe UI", 10)
        self.header_font = ("Segoe UI", 12, "bold")

        self._build_ui()

    def _build_ui(self):
        container = tk.Frame(self, bg="#f5f5f5", padx=20, pady=20)
        container.pack(expand=True, fill="both")

        tk.Label(container, text="Amount in UAH:", font=self.main_font,
                 bg="#f5f5f5", fg="#333333").pack(anchor="w", pady=(0, 5))

        self.amount_entry = tk.Entry(self, font=("Segoe UI", 12), relief="flat", bd=1)
        self.amount_entry.pack(pady=(0, 15), ipady=3, padx=20, fill="x")

        tk.Label(container, text="Target Currency:", font=self.main_font,
                 bg="#f5f5f5", fg="#333333").pack(anchor="w", pady=(0, 5))

        self.currency_var = tk.StringVar(value="USD")
        self.combo = ttk.Combobox(self, textvariable=self.currency_var, values=["USD", "EUR"], state="readonly")
        self.combo.pack(pady=(0, 20), padx=20, fill="x")

        self.convert_btn = tk.Button(self, text="Convert", font=self.header_font,
                                     bg="#e1e1e1", fg="#000000", relief="groove",
                                     activebackground="#d1d1d1", cursor="hand2")
        self.convert_btn.pack(pady=10, padx=20, fill="x", ipady=5)

        self.result_label = tk.Label(self, text="Result will appear here", font=self.main_font,
                                     bg="#f5f5f5", fg="#666666")
        self.result_label.pack(pady=20)

    def update_result(self, text, color="#333333"):
        self.result_label.config(text=text, fg=color)