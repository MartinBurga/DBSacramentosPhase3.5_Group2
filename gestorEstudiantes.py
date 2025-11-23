import pyodbc
import json
import os

class GestorEstudiantes:
    def __init__(self):
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            config_path = os.path.join(base_dir, 'config.json')

            with open(config_path, 'r') as archivo_config:
                config = json.load(archivo_config)

            name_server = config['server']
            database = config['database']
            username = config['user']
            password = config['password']
            controlador_odbc = config['odbc_driver']

            self.connection_string = (
                f"DRIVER={{{controlador_odbc}}};"
                f"SERVER={name_server};"
                f"DATABASE={database};"
                f"UID={username};"
                f"PWD={password}"
            )

            self.conexion = pyodbc.connect(self.connection_string)
            print("Conexión establecida correctamente.\n")

        except Exception as e:
            print("Error al conectar a SQL Server:\n", e)

    #   CONSULTAR REGISTROS
    def consultar(self):
        try:
            cursor = self.conexion.cursor()

            sql = """
                SELECT idCatequizando, nombre, apellido, cedula,
                       fechaNacimiento, detalles, idNivel
                FROM Catequizando
            """

            cursor.execute(sql)
            rows = cursor.fetchall()

            print("\n\tLISTADO DE CATEQUIZANDOS:\n")
            for r in rows:
                print(f"{r.idCatequizando} | {r.nombre} {r.apellido} | {r.cedula} | "
                      f"{r.fechaNacimiento} | {r.detalles} | Nivel={r.idNivel}")

            print("\nConsulta realizada correctamente.\n")

        except Exception as e:
            print("\nError al consultar registros:\n", e)

    #   INSERTAR REGISTRO
    def insertar(self):
        try:
            cursor = self.conexion.cursor()

            sql = """
                INSERT INTO Catequizando
                (nombre, apellido, cedula, fechaNacimiento, detalles, idNivel)
                VALUES (?, ?, ?, ?, ?, ?)
            """

            print("\n\tINSERTAR NUEVO CATEQUIZANDO:\n")

            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            cedula = input("Cédula (10 dígitos): ")
            fechaNacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ")
            detalles = input("Detalles (opcional): ")

            idNivel_input = input("idNivel (Enter para NULL): ")
            idNivel = int(idNivel_input) if idNivel_input.strip() != "" else None

            cursor.execute(sql, (nombre, apellido, cedula, fechaNacimiento, detalles, idNivel))
            self.conexion.commit()

            print("\nRegistro insertado correctamente.\n")

        except Exception as e:
            print("\nError al insertar registro:\n", e)

    #   ACTUALIZAR REGISTRO
    def actualizar(self):
        try:
            cursor = self.conexion.cursor()

            sql = """
                UPDATE Catequizando
                SET nombre = ?, apellido = ?, cedula = ?, fechaNacimiento = ?,
                    detalles = ?, idNivel = ?
                WHERE idCatequizando = ?
            """

            print("\n\tACTUALIZAR CATEQUIZANDO:\n")

            idC = int(input("ID del catequizando: "))

            nombre = input("Nuevo nombre: ")
            apellido = input("Nuevo apellido: ")
            cedula = input("Nueva cédula: ")
            fechaNacimiento = input("Nueva fecha (YYYY-MM-DD): ")
            detalles = input("Nuevos detalles: ")

            idNivel_input = input("Nuevo idNivel (Enter para NULL): ")
            idNivel = int(idNivel_input) if idNivel_input.strip() != "" else None

            cursor.execute(sql, (nombre, apellido, cedula, fechaNacimiento,
                                 detalles, idNivel, idC))

            self.conexion.commit()
            print("\nActualización exitosa.\n")

        except Exception as e:
            print("\nError al actualizar registro:\n", e)

    #   ELIMINAR REGISTRO
    def eliminar(self):
        try:
            cursor = self.conexion.cursor()

            sql = "DELETE FROM Catequizando WHERE idCatequizando = ?"

            print("\n\tELIMINAR CATEQUIZANDO:\n")
            idC = int(input("ID a eliminar: "))

            cursor.execute(sql, (idC,))
            self.conexion.commit()

            print("\nRegistro eliminado correctamente.\n")

        except Exception as e:
            print("\nError al eliminar registro:\n", e)

    #       MENÚ CRUD
    def ejecutar_menu(self):
        while True:
            print("\n========== SISTEMA CRUD CATEQUIZANDOS ==========")
            print("1. Insertar catequizando")
            print("2. Consultar catequizandos")
            print("3. Actualizar catequizando")
            print("4. Eliminar catequizando")
            print("5. Salir")
            print("===============================================\n")

            opcion = input("Seleccione una opción (1-5): ")

            if opcion == "1":
                self.insertar()
            elif opcion == "2":
                self.consultar()
            elif opcion == "3":
                self.actualizar()
            elif opcion == "4":
                self.eliminar()
            elif opcion == "5":
                print("Saliendo del sistema...\n")
                break
            else:
                print("\nOpción no válida.\n")

#   EJECUCIÓN PRINCIPAL
if __name__ == "__main__":
    sistema = GestorEstudiantes()
    sistema.ejecutar_menu()
