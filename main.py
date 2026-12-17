import tkinter as tk
from ui.main_window import VectorEditor

def main():
    root = tk.Tk()
    root.geometry("800x600")
    app = VectorEditor(root)
    root.mainloop()

if __name__ == "__main__":
    main()