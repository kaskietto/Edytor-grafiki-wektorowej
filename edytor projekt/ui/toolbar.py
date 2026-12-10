import tkinter as tk

class Toolbar(tk.Frame):
    def __init__(self, parent, on_tool_select):
        super().__init__(parent, bg="lightgray", width=100)
        self.on_tool_select = on_tool_select
        self._create_buttons()

    def _create_buttons(self):
        tools = [
            ("Zaznacz", "selection"),
            ("Prostokąt", "rectangle"),
            ("Linia", "line"),
        ]

        for label, tool_name in tools:
            tk.Button(
                self,
                text=label,
                command=lambda name=tool_name: self.on_tool_select(name)
            ).pack(fill=tk.X, padx=5, pady=5)