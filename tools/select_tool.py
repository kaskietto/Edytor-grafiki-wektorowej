from  tools.base_tool import BaseTool 


class SelectionTool(BaseTool):
    def __init__(self, canvas, document):
        super().__init__(canvas, document)
        self.selected_shape = None
        self.is_dragging = False
        self.last_x = None
        self.last_y = None

    def _set_highlight(self, shape, highlighted):
        """Zmienia kolor zaznaczonej figury na czerwony lub przywraca oryginał."""
        if not shape or not shape.canvas_id:
            return

        color = "red" if highlighted else shape.stroke_color

        # Linia w Tkinterze używa parametru 'fill', a prostokąt/elipsa 'outline'
        if self.canvas.type(shape.canvas_id) == "line":
            self.canvas.itemconfig(shape.canvas_id, fill=color)
        else:
            self.canvas.itemconfig(shape.canvas_id, outline=color)

    def _deselect(self):
        """Odznacza aktualnie wybraną figurę."""
        if self.selected_shape:
            self._set_highlight(self.selected_shape, highlighted=False)
            self.selected_shape = None

    def on_press(self, event):
        # Najpierw odznaczamy poprzednio wybraną figurę
        self._deselect()

        # Sprawdzamy, czy pod kursorem jest jakiś obiekt na płótnie
        clicked_items = self.canvas.find_withtag("current")
        if not clicked_items:
            return

        canvas_id = clicked_items[0]
        shape = self.document.get_shape_by_canvas_id(canvas_id)

        if shape:
            self.selected_shape = shape
            self._set_highlight(shape, highlighted=True)
            self.is_dragging = True
            self.last_x = event.x
            self.last_y = event.y

    def on_drag(self, event):
        if not self.is_dragging or not self.selected_shape:
            return

        dx = event.x - self.last_x
        dy = event.y - self.last_y

        # 1. Przesunięcie wizualne na płótnie Tkintera
        self.canvas.move(self.selected_shape.canvas_id, dx, dy)
        # 2. Aktualizacja współrzędnych w naszym modelu danych
        self.selected_shape.move(dx, dy)

        self.last_x = event.x
        self.last_y = event.y

    def on_release(self, event):
        # Kończymy przeciąganie, ale figura zostaje podświetlona jako zaznaczona
        self.is_dragging = False