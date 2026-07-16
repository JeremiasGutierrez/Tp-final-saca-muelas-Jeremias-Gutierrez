import tkinter as tk
from tkinter import ttk, messagebox

class InterfazTurno:
    def __init__(self, frame, clinica):
        self.frame = frame
        self.miClinica = clinica
        self.setup_ui()
        
    def setup_ui(self):
        ttk.Label(self.frame, text="DNI Paciente:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.txt_turno_dni_paciente = tk.Entry(self.frame)
        self.txt_turno_dni_paciente.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(self.frame, text="DNI Odontólogo:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.txt_turno_dni_odontologo = tk.Entry(self.frame)
        self.txt_turno_dni_odontologo.grid(row=1, column=1, padx=10, pady=10)

        ttk.Label(self.frame, text="Fecha (DD/MM/YYYY):").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.txt_turno_fecha = tk.Entry(self.frame)
        self.txt_turno_fecha.grid(row=2, column=1, padx=10, pady=10)

        ttk.Label(self.frame, text="Hora (HH:MM):").grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.txt_turno_hora = tk.Entry(self.frame)
        self.txt_turno_hora.grid(row=3, column=1, padx=10, pady=10)

        ttk.Label(self.frame, text="Diagnóstico:").grid(row=4, column=0, padx=10, pady=10, sticky="w")
        self.txt_turno_diagnostico = tk.Entry(self.frame)
        self.txt_turno_diagnostico.grid(row=4, column=1, padx=10, pady=10)

        self.btn_agendar_turno = ttk.Button(self.frame, text="Agendar Turno", command=self.agendarTurno)
        self.btn_agendar_turno.grid(row=5, column=0, columnspan=2, pady=20)

    def agendarTurno(self):
        # Obtenemos datos de los entry
        dni_paciente = self.txt_turno_dni_paciente.get()
        dni_odontologo = self.txt_turno_dni_odontologo.get()
        fecha = self.txt_turno_fecha.get()
        hora = self.txt_turno_hora.get()
        diagnostico = self.txt_turno_diagnostico.get()

        # Validamos que no esten vacios
        if not dni_paciente.strip() or not dni_odontologo.strip() or not fecha.strip() or not hora.strip() or not diagnostico.strip():
            messagebox.showwarning("Advertencia", "Por favor, complete todos los campos.")
            return

        # Buscamos el odontologo
        odontologo = self.miClinica.buscarOdontologo(dni_odontologo)
        if not odontologo:
            messagebox.showwarning("Error", "No se encontró el odontólogo.")
            return

        try:
            exito = self.miClinica.agendarTurno(
                dni=dni_paciente,
                odontologo=odontologo,
                fecha=fecha,
                hora=hora,
                diagnostico=diagnostico
            )
            if exito:
                messagebox.showinfo("Éxito", "¡Turno agendado correctamente!")
            else:
                messagebox.showwarning("Error", "No se pudo agendar el turno. Verifique que el paciente exista, tenga teléfono y que la fecha no sea domingo.")
        except ValueError:
            messagebox.showwarning("Error", "Formato de fecha inválido. Use DD/MM/YYYY.")
