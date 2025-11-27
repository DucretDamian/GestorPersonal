import sqlite3

class BaseDatos:
    def __init__(self):
        self.establecerConexion() 
        self.crearTablas()
    def crearTablas(self):
        # Ejecuta los comandos SQL desde un archivo de texto
        # self.cursor.execute("")
        pass
    def cerrarConexion(self):
        # Cierra la conexion a la base de datos
        self.conexion.close()
    def establecerConexion(self):
        # Establece la conexion a la base de datos
        self.conexion = sqlite3.connect(
            database = "BasePersonal.db")
        self.cursor = self.conexion.cursor()
        