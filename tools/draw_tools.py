# tutaj będę definiowane narzędzie do rysowania na początku będą to te podstawowe 
from tools.base_tool import BaseTool
#to jest klasa ktora w zasadzie bierze dwa punkty aby sama siebie narysować 
class TwoPointShapeTool(BaseTool):
    def __init__(self, canvas, document, shape_class):
        super().__init__(canvas, document)
        self.shape_class = shape_class  # Np. RectangleShape albo LineShape
        self.start_x = None
        self.start_y = None
        self.preview_id = None
    #tutaj prosta definicja po prostu początek tego gdzie dajemy pewno beda z tego jakieś problemy
    def on_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
    #tutaj znowu po prostu przeciagniecie czyli rysowanie danej figury 
    def on_drag(self, event):
        if self.preview_id:
            self.canvas.delete(self.preview_id)

        # Używamy samej figury do narysowania szarego podglądu
        preview_shape = self.shape_class(
            [(self.start_x, self.start_y), (event.x, event.y)],
            stroke_color="gray"
        )
        self.preview_id = preview_shape.draw(self.canvas)
    #i tutaj jak zostanie wypuszczona to ma sie narysowac i zapisać apreview ma przestac istniejc poniewawz tylko pomaga sie pokazac
    def on_release(self, event):
        if self.preview_id:
            self.canvas.delete(self.preview_id)
            self.preview_id = None

        shape = self.shape_class([(self.start_x, self.start_y), (event.x, event.y)])
        shape.draw(self.canvas)
        self.document.add_shape(shape)