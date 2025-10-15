from conexionBD import ConexionBD

class RegistroBD:
    
    def __init__(self,host,port,user,password,database):
        #se le pasan los parametros a la base de datos
        self.conexion_obj = ConexionBD(host,port,user,password,database) 

    def getRegistros(self):

        sql = """SELECT Nombre, Apellidos, Telefono, Estatura, Edad, Genero,id_paciente FROM informacion ORDER BY id_paciente DESC;"""
        conexion = None
        cursor = None
        resultados = []

        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor(dictionary = True) #se crea el cursor
            cursor.execute(sql) #ejecutar el comando, en este caso la consulta
            for fila in cursor:
                resultados.append(fila)

        finally:
            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conexion:
                try:
                    conexion.close()
                except Exception:
                    pass
        return resultados
    
    def buscarUsuarios(self, dato_busqueda: str):
        sql = """
            SELECT id_paciente, Nombre, Apellidos, Telefono, Estatura, Edad, Genero
            FROM informacion
            WHERE Nombre LIKE %s OR Apellidos LIKE %s OR id_paciente = %s
            ORDER BY id_paciente;
        """
        nombre_apellido = f"%{dato_busqueda}%"
        #print(f"nombre_apellido: {nombre_apellido}")
        resultados = []
        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor(dictionary=True)

            # Intenta convertir a entero si es posible
            try:
                id_valor = int(dato_busqueda)
            except ValueError:
                id_valor = -1  # Valor que no existe en la tabla

            cursor.execute(sql, (nombre_apellido, nombre_apellido, id_valor))
            for fila in cursor:
                resultados.append(fila)
        finally:
            if cursor:
                try: cursor.close()
                except: pass
            if conexion:
                try: conexion.close()
                except: pass
        #print(f"Lista de resultados: {resultados}")
        return resultados
            
            