import tkinter as tk
from tkinter import ttk

class InterfazListado:
    def __init__(self, frame, clinica):
        self.frame = frame
        self.miClinica = clinica
        self.setup_ui()
        
    def setup_ui(self):
        self.btn_actualizar_listados = ttk.Button(self.frame, text="Actualizar Listados", command=self.actualizarListados)
        self.btn_actualizar_listados.pack(pady=10)

        self.txt_listados = tk.Text(self.frame, wrap="word", width=70, height=35)
        self.txt_listados.pack(padx=10, pady=10, fill="both", expand=True)

    def actualizarListados(self):
        self.txt_listados.delete("1.0", tk.END)
        
        self.txt_listados.insert(tk.END, "=== PACIENTES ===\n")
        if not self.miClinica.pacientes:
            self.txt_listados.insert(tk.END, "No hay pacientes registrados.\n")
        else:
            for p in self.miClinica.pacientes:
                self.txt_listados.insert(tk.END, f"DNI: {p.dni} - Nombre: {p.nombreCompleto} - Tel: {p.telefono}\n")
                
        self.txt_listados.insert(tk.END, "\n=== ODONTÓLOGOS ===\n")
        if not self.miClinica.odontologos:
            self.txt_listados.insert(tk.END, "No hay odontólogos registrados.\n")
        else:
            for o in self.miClinica.odontologos:
                self.txt_listados.insert(tk.END, f"DNI: {o.dni} - Nombre: {o.nombreCompleto}\n")
                
        self.txt_listados.insert(tk.END, "\n=== TURNOS ===\n")
        if not self.miClinica.turnos:
            self.txt_listados.insert(tk.END, "No hay turnos registrados.\n")
        else:
            for t in self.miClinica.turnos:
                self.txt_listados.insert(tk.END, f"Fecha: {t.fecha} {t.hora} | Paciente: {t.paciente.nombreCompleto} | Odontólogo: {t.odontologo.nombreCompleto} | Diagnóstico: {t.diagnostico}\n")
