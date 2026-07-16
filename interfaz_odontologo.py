import tkinter as tk
from tkinter import ttk, messagebox

class InterfazOdontologo:
    def __init__(self, frame, clinica):
        self.frame = frame
        self.miClinica = clinica
        self.setup_ui()
        
    def setup_ui(self):
        ttk.Label(self.frame, text="Dni:").grid(row=0, column=0, padx=10, pady=10)
        self.txt_dni_odontologo=tk.Entry(self.frame)
        self.txt_dni_odontologo.grid(row=0,column=1,padx=10,pady=10)
        
        ttk.Label(self.frame, text="Nombre:").grid(row=1, column=0, padx=10, pady=10)
        self.txt_nombre_odontologo=tk.Entry(self.frame)
        self.txt_nombre_odontologo.grid(row=1,column=1,padx=10,pady=10)
        
        ttk.Label(self.frame, text="Apellido:").grid(row=2, column=0, padx=10, pady=10)
        self.txt_apellido_odontologo=tk.Entry(self.frame)
        self.txt_apellido_odontologo.grid(row=2,column=1,padx=10,pady=10)

        self.btn_accion = ttk.Button(self.frame, text="Crear Odontólogo", command=self.crearOdontologo)
        self.btn_accion.grid(row=3, column=0, columnspan=2, pady=10)

        ttk.Label(self.frame,text="DNI (Buscar / Modificar / Eliminar):").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        self.txt_dniBuscar_odontologo=tk.Entry(self.frame)
        self.txt_dniBuscar_odontologo.grid(row=4,column=1,padx=10,pady=10,sticky="w")
        
        self.btn_buscar_odontologo=ttk.Button(self.frame, text="Buscar", command=self.buscarOdontologo)
        self.btn_buscar_odontologo.grid(row=5,column=0,padx=10,pady=5)
        
        self.btn_modificar_odontologo=ttk.Button(self.frame, text="Modificar", command=self.modificarOdontologo)
        self.btn_modificar_odontologo.grid(row=5,column=1,padx=10,pady=5)
        
        self.btn_eliminar_odontologo=ttk.Button(self.frame, text="Eliminar", command=self.eliminarOdontologo)
        self.btn_eliminar_odontologo.grid(row=5,column=2,padx=10,pady=5)

    def crearOdontologo(self):
        # Obtenemos los datos del odontologo
        dni=self.txt_dni_odontologo.get()
        nombre=self.txt_nombre_odontologo.get()
        apellido=self.txt_apellido_odontologo.get()
        
        # Validamos que el DNI no este vacio
        if dni.strip()=="":
            messagebox.showwarning("Advertencia","Ingrese un DNI")
        else:
            self.miClinica.crearOdontologo(dni=dni, nombre=nombre, apellido=apellido)
            messagebox.showinfo("EXITO!",f"Odontologo {nombre} creado con exito!")

    def buscarOdontologo(self):
        dni_a_buscar=self.txt_dniBuscar_odontologo.get()
        odontologoEncontrado=self.miClinica.buscarOdontologo(dni_a_buscar)
        if odontologoEncontrado:
            messagebox.showinfo("Resultado",f"Odontólogo {odontologoEncontrado.nombreCompleto}")
        else:
            messagebox.showwarning("Resultado","No encontrado")
    
    def modificarOdontologo(self):
        dni_a_buscar = self.txt_dniBuscar_odontologo.get()
        nuevo_nombre = self.txt_nombre_odontologo.get()
        nuevo_apellido = self.txt_apellido_odontologo.get()
        
        exito = self.miClinica.modificarOdontologo(dni=dni_a_buscar, nuevo_nombre=nuevo_nombre, nuevo_apellido=nuevo_apellido)
        
        if exito:
            messagebox.showinfo("Éxito", "¡Odontólogo modificado correctamente!")
        else:
            messagebox.showwarning("Error", "No se encontró el odontólogo para modificar.")
    
    def eliminarOdontologo(self):
        dni_a_buscar = self.txt_dniBuscar_odontologo.get() 
        exito = self.miClinica.eliminarOdontologo(dni_a_buscar)
        
        if exito:
            messagebox.showinfo("Éxito", "¡Odontólogo eliminado del sistema!")
        else:
            messagebox.showwarning("Error", "No se encontró el odontólogo para eliminar.")
