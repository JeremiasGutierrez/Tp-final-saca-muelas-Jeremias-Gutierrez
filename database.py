import sqlite3
import os
from clases import Paciente, Odontologo, Turno

DB_PATH = os.path.join(os.path.dirname(__file__), "clinica.db")


def conectar():
    """Devuelve una conexión a la base de datos."""
    return sqlite3.connect(DB_PATH)


def crear_tablas():
    """Crea las tablas si no existen. Se llama al iniciar el programa."""
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            dni             TEXT PRIMARY KEY,
            nombre          TEXT NOT NULL,
            apellido        TEXT NOT NULL,
            telefono        TEXT NOT NULL,
            direccion       TEXT NOT NULL,
            fechaNacimiento TEXT NOT NULL,
            email           TEXT,
            obraSocial      TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS odontologos (
            dni      TEXT PRIMARY KEY,
            nombre   TEXT NOT NULL,
            apellido TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS turnos (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            paciente_dni    TEXT NOT NULL,
            odontologo_dni  TEXT NOT NULL,
            fecha           TEXT NOT NULL,
            hora            TEXT NOT NULL,
            tratamiento     TEXT NOT NULL,
            FOREIGN KEY (paciente_dni)   REFERENCES pacientes(dni),
            FOREIGN KEY (odontologo_dni) REFERENCES odontologos(dni)
        )
    """)

    con.commit()
    con.close()



def guardar_paciente(p: Paciente):
    """Inserta o reemplaza un paciente en la base de datos."""
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO pacientes
            (dni, nombre, apellido, telefono, direccion, fechaNacimiento, email, obraSocial)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (p.dni, p.nombre, p.apellido, p.telefono,
          p.direccion, p.fechaNacimiento, p.email, p.obraSocial))
    con.commit()
    con.close()


def cargar_pacientes():
    """Devuelve una lista de objetos Paciente desde la base de datos."""
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT dni, nombre, apellido, telefono, direccion, fechaNacimiento, email, obraSocial FROM pacientes")
    filas = cur.fetchall()
    con.close()
    return [Paciente(dni=f[0], nombre=f[1], apellido=f[2], telefono=f[3],
                     direccion=f[4], fechaNacimiento=f[5], email=f[6], obraSocial=f[7])
            for f in filas]


def eliminar_paciente(dni: str):
    """Elimina un paciente por DNI."""
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM pacientes WHERE dni = ?", (dni,))
    con.commit()
    con.close()



def guardar_odontologo(o: Odontologo):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO odontologos (dni, nombre, apellido)
        VALUES (?, ?, ?)
    """, (o.dni, o.nombre, o.apellido))
    con.commit()
    con.close()


def cargar_odontologos():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT dni, nombre, apellido FROM odontologos")
    filas = cur.fetchall()
    con.close()
    return [Odontologo(dni=f[0], nombre=f[1], apellido=f[2]) for f in filas]


def eliminar_odontologo(dni: str):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM odontologos WHERE dni = ?", (dni,))
    con.commit()
    con.close()



def guardar_turno(paciente_dni: str, odontologo_dni: str,
                  fecha: str, hora: str, tratamiento: str):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO turnos (paciente_dni, odontologo_dni, fecha, hora, tratamiento)
        VALUES (?, ?, ?, ?, ?)
    """, (paciente_dni, odontologo_dni, fecha, hora, tratamiento))
    con.commit()
    con.close()


def cargar_turnos():
    """Devuelve los turnos como lista de diccionarios."""
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        SELECT t.id, p.nombre || ' ' || p.apellido, o.nombre || ' ' || o.apellido,
               t.fecha, t.hora, t.tratamiento
        FROM turnos t
        JOIN pacientes   p ON t.paciente_dni   = p.dni
        JOIN odontologos o ON t.odontologo_dni = o.dni
    """)
    filas = cur.fetchall()
    con.close()
    return [{"id": f[0], "paciente": f[1], "odontologo": f[2],
             "fecha": f[3], "hora": f[4], "tratamiento": f[5]}
            for f in filas]


def eliminar_turno(turno_id: int):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM turnos WHERE id = ?", (turno_id,))
    con.commit()
    con.close()
