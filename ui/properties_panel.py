import tkinter as tk
from tkinter import colorchooser

#to ai napisało 
class PropertiesPanel(tk.Frame):
    def __init__(self, parent, on_style_change):
        super().__init__(parent, padx=10, pady=10, bg="#f0f0f0")
        self.on_style_change = on_style_change

        # Zapamiętane ustawienia
        self.stroke_color = "black"
        self.fill_color = ""
        self.stroke_width = 2

        tk.Label(self, text="Właściwości", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(pady=(0, 10))

        tk.Button(self, text="Kolor linii", command=self.pick_stroke_color).pack(fill=tk.X, pady=2)
        tk.Button(self, text="Kolor wypełnienia", command=self.pick_fill_color).pack(fill=tk.X, pady=2)

        tk.Label(self, text="Grubość:", bg="#f0f0f0").pack(pady=(10, 0))
        self.width_var = tk.IntVar(value=self.stroke_width)
        tk.Spinbox(
            self, from_=1, to=20, textvariable=self.width_var,
            command=self.change_width, width=5
        ).pack(pady=2)
    #te sam napisałem 
    def pick_stroke_color(self):
        color = colorchooser.askcolor(title="Wybierz kolor linii")[1]
        if color:
            self.stroke_color = color
            self.on_style_change()

    def pick_fill_color(self):
        color = colorchooser.askcolor(title="Wybierz kolor wypełnienia")[1]
        if color:
            self.fill_color = color
            self.on_style_change()

    def change_width(self):
        self.stroke_width = self.width_var.get()
        self.on_style_change()

        