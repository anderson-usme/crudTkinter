#pip install mysql-connector-python
import mysql.connector


class Cconexion:
    def conexionBaseDatos():
        try:
            Conexion = mysql.connector.connect(user="root", password="", host="localhost", database="clientesdb",port="3306")

            print("Conexion exitosa")

            return Conexion
                                               

        except mysql.connector.Error as error:
            print("Error al conectar a la base de datos: {}", (error))
            
            return Conexion
        
    conexionBaseDatos()
