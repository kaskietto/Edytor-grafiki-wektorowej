import tkinter as tk
from tkinter import filedialog

from ui.toolbar import Toolbar
from ui.canvas_view import CanvasView
from core.document import Document
from tools.draw_tools import TwoPointShapeTool
from tools.select_tool import SelectionTool
from shapes.primitives import RectangleShape, LineShape
from io_manager.json_handler import save_document, load_document

#przepisane przez ai bo nie chce mi sie nowych rzeczy implemetowac
class VectorEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Edytor Wektorowy")

        # Inicjalizacja modelu dokumentu
        self.document = Document()

        # Górny pasek menu (Plik -> Otwórz / Zapisz)
        self._setup_menu()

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

        # Skróty klawiszowe
        self.root.bind("<Control-s>", lambda event: self.save_file())
        self.root.bind("<Control-o>", lambda event: self.load_file())

        # Domyślne narzędzie na start
        self.set_tool("rectangle")

    def _setup_menu(self):
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Otwórz... (Ctrl+O)", command=self.load_file)
        file_menu.add_command(label="Zapisz jako... (Ctrl+S)", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Zakończ", command=self.root.quit)

        menu_bar.add_cascade(label="Plik", menu=file_menu)
        self.root.config(menu=menu_bar)

    def set_tool(self, tool_name):
        tool = self.tools.get(tool_name)
        self.canvas_view.set_tool(tool)
        print(f"Zmieniono narzędzie na: {tool_name}")

    def save_file(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("Projekt JSON", "*.json")]
        )
        if filepath:
            save_document(self.document, filepath)

    def load_file(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Projekt JSON", "*.json")]
        )
        if filepath:
            load_document(self.document, self.canvas_view, filepath)