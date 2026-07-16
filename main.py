import tkinter as tk
from interfaz import MiAplicacion

if __name__ == "__main__":
    ventana = tk.Tk()
    app = MiAplicacion(ventana)
    ventana.mainloop()