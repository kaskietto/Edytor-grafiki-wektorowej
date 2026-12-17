# Edytor Wektorowy (Python + Tkinter)

Aplikacja desktopowa do tworzenia i edycji grafiki wektorowej, zbudowana w oparciu o architekturę modularną (MVC) oraz programowanie obiektowe.

## Funkcje
- Rysowanie podstawowych figur wektorowych (prostokąt, linia) z podglądem na żywo.
- Przechowywanie obiektów w modelu dokumentu (`Document`).
- Modularny podział na warstwy: interfejs (`ui`), narzędzia (`tools`), figury (`shapes`) i logikę (`core`).

## Uruchomienie i testy

### Wymagania
- Python 3.10+
- `tkinter` (wbudowany w Pythona; na Linuxie w razie potrzeby: `sudo apt install python3-tk`)
- `pytest` (do uruchomienia testów)

### Instalacja narzędzi testowych
```bash
pip install pytest
```

### Uruchomienie aplikacji
```bash
python3 main.py
```

### Uruchomienie testów jednostkowych
```bash
pytest -v
```

## Diagram klas

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +str id
        +int canvas_id
        +str stroke_color
        +str fill_color
        +int stroke_width
        +draw(canvas)*
        +move(dx, dy)*
    }

    class RectangleShape {
        +float x1
        +float y1
        +float x2
        +float y2
        +draw(canvas)
        +move(dx, dy)
    }

    class LineShape {
        +float x1
        +float y1
        +float x2
        +float y2
        +draw(canvas)
        +move(dx, dy)
    }

    class Document {
        +list shapes
        +add_shape(shape)
        +remove_shape(shape)
        +get_shape_by_canvas_id(canvas_id)
    }

    class BaseTool {
        <<abstract>>
        +canvas
        +document
        +on_press(event)*
        +on_drag(event)*
        +on_release(event)*
    }

    class TwoPointShapeTool {
        +shape_class
        +on_press(event)
        +on_drag(event)
        +on_release(event)
    }

    Shape <|-- RectangleShape
    Shape <|-- LineShape
    Document "1" o-- "*" Shape
    BaseTool <|-- TwoPointShapeTool
    TwoPointShapeTool --> Document
```

## Mapa koncepcji obiektowych

| Koncepcja OOP | Klasy i pliki | Uzasadnienie |
| :--- | :--- | :--- |
| **Abstrakcja** | `Shape` (`shapes/base_shape.py`), `BaseTool` (`tools/base_tool.py`) | Wymuszenie wspólnego interfejsu (`draw`, `move`, `on_press` itd.) za pomocą modułu `abc`, dzięki czemu reszta aplikacji nie musi znać szczegółów implementacji konkretnych figur. |
| **Dziedziczenie** | `RectangleShape`, `LineShape` (`shapes/primitives.py`) dziedziczące po `Shape` | Współdzielenie wspólnych atrybutów (ID, kolory, grubość linii) bez powielania kodu w każdej nowej figurze. |
| **Polimorfizm / Strategia** | `TwoPointShapeTool` (`tools/draw_tools.py`), `CanvasView` (`ui/canvas_view.py`) | `CanvasView` wywołuje te same metody (`on_press`, `on_drag`, `on_release`) niezależnie od aktywnego narzędzia, a `TwoPointShapeTool` obsługuje dowolną figurę dwupunktową przekazaną jako parametr. |
| **Kompozycja / Agregacja** | `VectorEditor` (`ui/main_window.py`), `Document` (`core/document.py`) | Główne okno składa się z niezależnych komponentów (`Toolbar`, `CanvasView`, `Document`), a dokument przechowuje kolekcję obiektów `Shape`. |

## Rejestr użycia LLM
- **Narzędzie:** Gemini
- **Zakres użycia:** Konsultacja architektury projektu (podział na pakiety MVC), pomoc w refaktoryzacji narzędzi rysowania do jednej klasy `TwoPointShapeTool`, wygenerowanie szablonu testów jednostkowych `pytest`, konfiguracji GitHub Actions oraz diagramu Mermaid.
- **Wkład własny:** Implementacja, integracja modułów, debugowanie oraz rozbudowa logiki aplikacji.