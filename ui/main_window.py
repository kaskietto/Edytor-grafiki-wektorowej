import tkinter as tk
from ui.toolbar import Toolbar
from ui.canvas_view import CanvasView
from core.document import Document
from tools.draw_tools import TwoPointShapeTool
from shapes.primitives import RectangleShape, LineShape
from tools.select_tool import SelectionTool

class VectorEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Edytor Wektorowy")

        # Inicjalizacja modelu dokumentu
        self.document = Document()

        # Lewy panel z przyciskami
        self.toolbar = Toolbar(self.root, on_tool_select=self.set_tool)
        self.toolbar.pack(side=tk.LEFT, fill=tk.Y)

        # Główny obszar roboczy
        self.canvas_view = CanvasView(self.root)
        self.canvas_view.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Słownik dostępnych narzędzi
        self.tools = {
            "rectangle": TwoPointShapeTool(self.canvas_view, self.document, RectangleShape),
            "line": TwoPointShapeTool(self.canvas_view, self.document, LineShape),
            "selection": SelectionTool(self.canvas_view, self.document),
        }

        # Domyślne narzędzie na start
        self.set_tool("rectangle")

    def set_tool(self, tool_name):
        tool = self.tools.get(tool_name)
        self.canvas_view.set_tool(tool)
        print(f"Zmieniono narzędzie na: {tool_name}")