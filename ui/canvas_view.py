import tkinter as tk

class CanvasView(tk.Canvas):
    def __init__(self, parent):
        super().__init__(parent, bg="white")
        self.current_tool = None

        # Bindowanie zdarzeń myszy
        self.bind("<ButtonPress-1>", self.handle_press)
        self.bind("<B1-Motion>", self.handle_drag)
        self.bind("<ButtonRelease-1>", self.handle_release)

    def set_tool(self, tool):
        self.current_tool = tool

    def handle_press(self, event):
        if self.current_tool and hasattr(self.current_tool, "on_press"):
            self.current_tool.on_press(event)

    def handle_drag(self, event):
        if self.current_tool and hasattr(self.current_tool, "on_drag"):
            self.current_tool.on_drag(event)

    def handle_release(self, event):
        if self.current_tool and hasattr(self.current_tool, "on_release"):
            self.current_tool.on_release(event)