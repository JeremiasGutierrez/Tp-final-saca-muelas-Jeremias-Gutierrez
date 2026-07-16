import tkinter as tk
from tkinter import ttk
import clases

from interfaz_paciente import InterfazPaciente
from interfaz_odontologo import InterfazOdontologo
from interfaz_turno import InterfazTurno
from interfaz_listado import InterfazListado

class MiAplicacion:

    def __init__(self, root):
        self.root = root
        self.root.title("Saca muelas")
        self.root.geometry("600x800")  
        
        # Inicializamos la lógica de la clínica (con base de datos)
        self.miClinica = clases.Clinica()

        # Creamos el contenedor de pestañas (Notebook)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Creamos los marcos (frames) para cada pestaña
        self.pestania_pacientes = ttk.Frame(self.notebook)
        self.pestania_odontologos = ttk.Frame(self.notebook)
        self.pestania_turnos = ttk.Frame(self.notebook)
        self.pestania_listados = ttk.Frame(self.notebook)

        # Añadimos los marcos al notebook
        self.notebook.add(self.pestania_pacientes, text="Pacientes")
        self.notebook.add(self.pestania_odontologos, text="Odontólogos")
        self.notebook.add(self.pestania_turnos, text="Turnos")
        self.notebook.add(self.pestania_listados, text="Listados")

        # Inicializamos las interfaces de cada pestaña, pasándoles su frame y la clínica
        self.ui_paciente = InterfazPaciente(self.pestania_pacientes, self.miClinica)
        self.ui_odontologo = InterfazOdontologo(self.pestania_odontologos, self.miClinica)
        self.ui_turno = InterfazTurno(self.pestania_turnos, self.miClinica)
        self.ui_listado = InterfazListado(self.pestania_listados, self.miClinica)
