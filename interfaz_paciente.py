import tkinter as tk
from tkinter import ttk, messagebox

class InterfazPaciente:
    def __init__(self, frame, clinica):
        self.frame = frame
        self.miClinica = clinica
        self.setup_ui()
        
    def setup_ui(self):
        ttk.Label(self.frame,text="DNI:").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        self.txt_dni=ttk.Entry(self.frame)
        self.txt_dni.grid(row=0,column=1,padx=10,pady=10)
        
        ttk.Label(self.frame, text="Nombre Paciente:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.txt_nombre = ttk.Entry(self.frame)
        self.txt_nombre.grid(row=1, column=1, padx=10, pady=10)
        
        ttk.Label(self.frame,text="Apellido:").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        self.txt_apellido=ttk.Entry(self.frame)
        self.txt_apellido.grid(row=2,column=1,padx=10,pady=10)
        
        ttk.Label(self.frame,text="Telefono").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        self.txt_tel=ttk.Entry(self.frame)
        self.txt_tel.grid(row=3,column=1,padx=10,pady=10,sticky="w")
        
        ttk.Label(self.frame,text="Email").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        self.txt_email=ttk.Entry(self.frame)
        self.txt_email.grid(row=4,column=1,padx=10,pady=10,sticky="w")
        
        ttk.Label(self.frame,text="Direccion").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        self.txt_direccion=ttk.Entry(self.frame)
        self.txt_direccion.grid(row=5,column=1,padx=10,pady=10,sticky="w")
        
        ttk.Label(self.frame,text="Nac (DD/MM/YYYY):").grid(row=7,column=0,padx=10,pady=10,sticky="w")
        self.txt_nac=tk.Entry(self.frame)
        self.txt_nac.grid(row=7,column=1,padx=10,pady=10,sticky="w")
        
        self.btn_guardar = ttk.Button(self.frame, text="Guardar Paciente", command=self.guardar_usuario)
        self.btn_guardar.grid(row=9, column=0, columnspan=2, pady=20)
        
        ttk.Label(self.frame,text="DNI (Buscar / Modificar / Eliminar):").grid(row=10,column=0,padx=10,pady=10,sticky="w")
        self.txt_dniBuscar=tk.Entry(self.frame)
        self.txt_dniBuscar.grid(row=10,column=1,padx=10,pady=10,sticky="w")
        
        self.btn_buscar=ttk.Button(self.frame, text="Buscar", command=self.buscarPaciente)
        self.btn_buscar.grid(row=11,column=0,padx=10,pady=5)
        
        self.btn_modificar=ttk.Button(self.frame, text="Modificar", command=self.modificarPaciente)
        self.btn_modificar.grid(row=11,column=1,padx=10,pady=5)
        
        self.btn_eliminar=ttk.Button(self.frame, text="Eliminar", command=self.eliminarPaciente)
        self.btn_eliminar.grid(row=11,column=2,padx=10,pady=5)
        
    def guardar_usuario(self):
        dni=self.txt_dni.get()
        nombre = self.txt_nombre.get()
        apellido=self.txt_apellido.get()
        telefono=self.txt_tel.get()
        email=self.txt_email.get()
        direccion=self.txt_direccion.get()
        fechaNacimiento=self.txt_nac.get()
        if dni.strip()  == "":
            messagebox.showwarning("Atención", "Por favor, escribe un nombre.")
        else:
            self.miClinica.registrarPaciente(
                dni=dni,
                nombre=nombre,
                apellido=apellido,
                telefono=telefono,
                email=email,
                direccion=direccion,
                fechaNacimiento=fechaNacimiento
            )
            messagebox.showinfo("Exito!!!",f"Paciente {nombre} guardado con exito!")

    def buscarPaciente(self):
        # Obtenemos el DNI ingresado
        dni_a_buscar=self.txt_dniBuscar.get()
        
        # Buscamos en la clinica
        pacienteEncontrado=self.miClinica.buscarPaciente(dni_a_buscar)
        if pacienteEncontrado:
            messagebox.showinfo("Resultado",f"Paciente {pacienteEncontrado.nombreCompleto}")
        else:
            messagebox.showwarning("Resultado","No encontrado")
    
    def modificarPaciente(self):
        # Obtenemos el DNI a buscar y los nuevos datos
        dni_a_buscar = self.txt_dniBuscar.get()
        
        nuevo_nombre = self.txt_nombre.get()
        nuevo_apellido = self.txt_apellido.get()
        nuevo_telefono = self.txt_tel.get()
        nuevo_email = self.txt_email.get()
        nueva_direccion = self.txt_direccion.get()
        nuevo_nac = self.txt_nac.get()
        
        # Modificamos usando el metodo de la clinica
        exito = self.miClinica.modificarPaciente(
            dni=dni_a_buscar,
            nuevo_nombre=nuevo_nombre,
            nuevo_apellido=nuevo_apellido,
            nuevo_telefono=nuevo_telefono,
            nuevo_direccion=nueva_direccion,
            nuevo_nac=nuevo_nac,
            nuevo_email=nuevo_email
        )
        
        if exito:
            messagebox.showinfo("Éxito", "¡Paciente modificado correctamente!")
        else:
            messagebox.showwarning("Error", "No se encontró el paciente para modificar.")
    
    def eliminarPaciente(self):
        # Obtenemos DNI
        dni_a_buscar = self.txt_dniBuscar.get() 
        
        # Intentamos eliminar
        exito = self.miClinica.eliminarPaciente(dni_a_buscar)
        
        if exito:
            messagebox.showinfo("Éxito", "¡Paciente eliminado del sistema!")
        else:
            messagebox.showwarning("Error", "No se encontró el paciente para eliminar.")
