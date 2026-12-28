from shapes.base_shape import Shape
#dodawanie podstaowowych kształtów takich jak prostokąt i linia reszta moze potem nie jest to trudne jest to opisane 
# w dokumentacji tkintera jak oval itp
# ai pomogło generalnie co mam w tym zrobic i pokazało pierwsza klase


#kilka updatow teraz generalnie sie zmienilo bo uswiadomilem sobie ze ai jest troche glupie jak robi sie po kolei i nie daje 
# sie wszystkiego zrobic na raz wiec teraz usuwam w jaki sposob sa wybierane punkty bo kazdy ma miec punkty wiec to krotka
#i teraz jest uniwersalne metody ktore jak dziala generalnie teraz dziala to najprosciej bierzemy z punktow x1 i y1 i x2 i y2 i to jest to co potrzebujemy do rysowania prostokata i linii i elipsy wiec teraz jest to uniwersalne
# i robimy to samo co poprzedni i w zasadzie tyle nie robie jakieś uniwersalnej formuly poniewaz moze bedzie troche inne \
# forma ich rysowania to nadal kazde ma indiwidualne draw ale move zmienilem na razie na po prostu zmienienie points i ich 
# po prostu narysowanie

class RectangleShape(Shape):
    def draw(self, canvas):
        [(x1, y1), (x2, y2)] = self.points
        self.canvas_id = canvas.create_rectangle(
            x1, y1, x2, y2,
            outline=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id
    #zapisze to tylko raz ta metoda jest zazwyczaj dobra dla orginalnej ktora jest zapisana przez ai ale napewno jest lepsze co ja
    #bym zrobil ale czasem dla podmietow ktore maja inne trzeba zamienic
    def update_style(self, canvas):
        super().update_style(canvas)


class LineShape(Shape):
    def draw(self, canvas):
        (x1, y1), (x2, y2) = self.points
        self.canvas_id = canvas.create_line(
            (x1, y1), (x2, y2),
            fill=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id
    
    def update_style(self, canvas):
        if self.canvas_id is not None:
            canvas.itemconfig(
                self.canvas_id,
                fill=self.stroke_color,
                width=self.stroke_width
            )


class EllipseShape(Shape):
    def draw(self, canvas):
        (x1, y1), (x2, y2) = self.points
        self.canvas_id = canvas.create_oval(
            (x1, y1), (x2, y2),
            outline=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id
    def update_style(self, canvas):
        super().update_style(canvas)
    