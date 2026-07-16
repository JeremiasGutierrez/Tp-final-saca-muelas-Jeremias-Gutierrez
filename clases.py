from datetime import date, time
from typing import List
import sqlite3

class Clinica:
    def __init__(self):
        self.pacientes: List['Paciente'] = []
        self.odontologos:List['Odontologo']=[]
        self.turnos:List['Turno']=[]
        self.conexion = sqlite3.connect("clinica.db")
        self.crear_tablas()
        self.cargar_datos()

    def crear_tablas(self):
        cursor = self.conexion.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS pacientes (
            dni TEXT PRIMARY KEY, nombre TEXT, apellido TEXT, telefono TEXT, 
            direccion TEXT, fechaNacimiento TEXT, email TEXT)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS odontologos (
            dni TEXT PRIMARY KEY, nombre TEXT, apellido TEXT)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS turnos (
            fecha TEXT, hora TEXT, diagnostico TEXT)''')
        self.conexion.commit()

    def cargar_datos(self):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM pacientes")
        for fila in cursor.fetchall():
            self.pacientes.append(Paciente(*fila))
        
        cursor.execute("SELECT * FROM odontologos")
        for fila in cursor.fetchall():
            self.odontologos.append(Odontologo(*fila))
        
        # Opcional: cargar turnos
        cursor.execute("SELECT * FROM turnos")
        for fila in cursor.fetchall():
            paciente = self.buscarPaciente(fila[1])
            odontologo = self.buscarOdontologo(fila[2])
            if paciente and odontologo:
                self.turnos.append(Turno(paciente, odontologo, fila[3], fila[4], fila[5]))

    def registrarPaciente(self, dni, nombre, apellido, telefono, direccion, fechaNacimiento, email=None):
        # Creamos el paciente en memoria
        nuevo = Paciente(
            dni=dni,
            nombre=nombre,
            apellido=apellido,
            telefono=telefono,
            direccion=direccion,
            fechaNacimiento=fechaNacimiento,
            email=email
        )
        self.pacientes.append(nuevo)
        
        # Guardamos en la base de datos
        try:
            cursor = self.conexion.cursor()
            cursor.execute('''INSERT INTO pacientes (dni, nombre, apellido, telefono, direccion, fechaNacimiento, email)
                              VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                           (dni, nombre, apellido, telefono, direccion, fechaNacimiento, email))
            self.conexion.commit()
        except sqlite3.Error as e:
            print(f"Error al guardar paciente: {e}")

    def buscarPaciente(self, dni) -> 'Paciente':
        for p in self.pacientes:
            if p.dni == dni:
                return p
        return None  

    def eliminarPaciente(self, dni) -> bool:
        # Buscamos el paciente
        paciente = self.buscarPaciente(dni)
        if paciente:
            # Eliminamos de la lista
            self.pacientes.remove(paciente)
            
            # Eliminamos de la base de datos
            try:
                cursor = self.conexion.cursor()
                cursor.execute("DELETE FROM pacientes WHERE dni=?", (dni,))
                self.conexion.commit()
            except sqlite3.Error as e:
                print(f"Error al eliminar paciente: {e}")
                return False
                
            return True
        return False
    
    def modificarPaciente(self,dni,nuevo_nombre,nuevo_apellido,nuevo_telefono,nuevo_direccion,nuevo_nac,nuevo_email)->bool:
        # Buscamos el paciente
        paciente=self.buscarPaciente(dni)
        if paciente:
            # Actualizamos en memoria
            paciente.nombre=nuevo_nombre
            paciente.apellido=nuevo_apellido
            paciente.telefono=nuevo_telefono
            paciente.direccion=nuevo_direccion
            paciente.fechaNacimiento=nuevo_nac
            paciente.email=nuevo_email
            
            # Actualizamos en la base de datos
            try:
                cursor = self.conexion.cursor()
                cursor.execute('''UPDATE pacientes SET nombre=?, apellido=?, telefono=?, direccion=?, fechaNacimiento=?, email=? WHERE dni=?''',
                               (nuevo_nombre, nuevo_apellido, nuevo_telefono, nuevo_direccion, nuevo_nac, nuevo_email, dni))
                self.conexion.commit()
            except sqlite3.Error as e:
                print(f"Error al modificar paciente: {e}")
                return False
                
            return True
        return False
    def buscarOdontologo(self,dni_odontologo)->'Odontologo':
        for o in self.odontologos:
            if o.dni==dni_odontologo:
                return o
        return None
    
    def crearOdontologo(self,dni,nombre,apellido):
        # Creamos odontologo en memoria
        nuevo=Odontologo(
            dni=dni,
            nombre=nombre,
            apellido=apellido
        )
        self.odontologos.append(nuevo)
        
        # Guardamos en la base de datos
        try:
            cursor = self.conexion.cursor()
            cursor.execute("INSERT INTO odontologos (dni, nombre, apellido) VALUES (?, ?, ?)", (dni, nombre, apellido))
            self.conexion.commit()
        except sqlite3.Error as e:
            print(f"Error al guardar odontologo: {e}")

    def eliminarOdontologo(self, dni) -> bool:
        # Buscamos el odontologo
        odontologo = self.buscarOdontologo(dni)
        if odontologo:
            # Eliminamos de la lista
            self.odontologos.remove(odontologo)
            
            # Eliminamos de la base de datos
            try:
                cursor = self.conexion.cursor()
                cursor.execute("DELETE FROM odontologos WHERE dni=?", (dni,))
                self.conexion.commit()
            except sqlite3.Error as e:
                print(f"Error al eliminar odontologo: {e}")
                return False
                
            return True
        return False

    def modificarOdontologo(self, dni, nuevo_nombre, nuevo_apellido) -> bool:
        # Buscamos el odontologo
        odontologo = self.buscarOdontologo(dni)
        if odontologo:
            # Actualizamos en memoria
            odontologo.nombre = nuevo_nombre
            odontologo.apellido = nuevo_apellido
            
            # Actualizamos en la base de datos
            try:
                cursor = self.conexion.cursor()
                cursor.execute("UPDATE odontologos SET nombre=?, apellido=? WHERE dni=?", (nuevo_nombre, nuevo_apellido, dni))
                self.conexion.commit()
            except sqlite3.Error as e:
                print(f"Error al modificar odontologo: {e}")
                return False
                
            return True
        return False

 
    def agendarTurno(self,dni,odontologo,fecha:str,hora:str,diagnostico:str)-> bool:
        # Validamos paciente
        paciente=self.buscarPaciente(dni)
        if not paciente:
            return False
        
        # Validamos telefono
        if not paciente.telefono:
            return False
        
        # Parseo de fecha para comprobar fin de semana
        from datetime import datetime
        fecha_obj=datetime.strptime(fecha, "%d/%m/%Y").date()
        if fecha_obj.weekday()==6:
            return False
        
        # Creamos turno en memoria
        nuevo_turno=Turno(
            paciente=paciente,
            odontologo=odontologo,
            fecha=fecha,
            hora=hora,
            diagnostico=diagnostico
        )
        self.turnos.append(nuevo_turno)
        
        # Guardamos turno en la base de datos
        try:
            cursor = self.conexion.cursor()
            cursor.execute("INSERT INTO turnos (dni_paciente, dni_odontologo, fecha, hora, diagnostico) VALUES (?, ?, ?, ?, ?)",
                           (paciente.dni, odontologo.dni, fecha, hora, diagnostico))
            self.conexion.commit()
        except sqlite3.Error as e:
            print(f"Error al agendar turno: {e}")
            return False
            
        return True

class Odontologo:
    def __init__(self,dni:str,nombre:str,apellido:str):
        self.__dni:str=dni
        self.__nombre:str=nombre
        self.__apellido:str=apellido
        
    @property
    def dni(self)->str:
        return self.__dni
    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def apellido(self) -> str:
        return self.__apellido

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        self.__nombre = nuevo_nombre

    @apellido.setter
    def apellido(self, nuevo_apellido: str):
        self.__apellido = nuevo_apellido

    @property
    def nombreCompleto(self) -> str:
        return f"{self.__nombre} {self.__apellido}"

class Paciente:
    def __init__(self, dni: str, nombre: str, apellido: str, telefono: str, direccion: str, fechaNacimiento: str, email: str = None):
        self.__dni: str = dni
        self.__nombre: str = nombre
        self.__apellido: str = apellido
        self.__telefono: str = telefono
        self.__email: str = email
        self.__direccion: str = direccion
        self.__fechaNacimiento: str = fechaNacimiento

    @property
    def dni(self) -> str:
        return self.__dni  

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def apellido(self) -> str:
        return self.__apellido

    @property
    def nombreCompleto(self) -> str:
        return f"{self.__nombre} {self.__apellido}"  

    @property
    def telefono(self) -> str:
        return self.__telefono

    @property
    def direccion(self) -> str:
        return self.__direccion

    @property
    def fechaNacimiento(self) -> str:
        return self.__fechaNacimiento

    @property
    def email(self) -> str:
        return self.__email




    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        self.__nombre = nuevo_nombre

    @apellido.setter
    def apellido(self, nuevo_apellido: str):
        self.__apellido = nuevo_apellido

    @telefono.setter
    def telefono(self, nuevo_telefono: str):
        self.__telefono = nuevo_telefono

    @direccion.setter
    def direccion(self, nueva_direccion: str):
        self.__direccion = nueva_direccion

    @fechaNacimiento.setter
    def fechaNacimiento(self, nueva_fecha: str):
        self.__fechaNacimiento = nueva_fecha

    @email.setter
    def email(self, nuevo_email: str):
        self.__email = nuevo_email



class Turno:
    def __init__(self, paciente: 'Paciente', odontologo: 'Odontologo', fecha: str, hora: str, diagnostico: str):
        self.__paciente = paciente
        self.__odontologo = odontologo
        self.__fecha = fecha
        self.__hora = hora
        self.__diagnostico = diagnostico

    @property
    def paciente(self) -> 'Paciente':
        return self.__paciente

    @property
    def odontologo(self) -> 'Odontologo':
        return self.__odontologo

    @property
    def fecha(self) -> str:
        return self.__fecha

    @property
    def hora(self) -> str:
        return self.__hora

    @property
    def diagnostico(self) -> str:
        return self.__diagnostico
