from conexion import *

class cclientes: 
    def ingresarClientes(nombre,apellidos,sexo):
        try:
            cone = Cconexion.conexionBaseDatos()
            cursor = cone.cursor()
            sql = "INSERT INTO usuarios VALUES (null,%s,%s,%s);"
            #la variable valores tiene que ser una tupla pq no se puede modificar
            #como minima expresion es : (valor,)la coma hace que sea una tupla
            valores = (nombre,apellidos,sexo)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount,"registro insertado")

        except mysql.connector.Error as error:
            print("Error al insertar datos: {}".format(error))    