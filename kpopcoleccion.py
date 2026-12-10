
import os
import struct

ARCHIVO_TXT = "coleccion_kpop.txt"
ARCHIVO_BIN = "coleccion_kpop.bin"

FORMATO = "<iiii"
TAMANO = struct.calcsize(FORMATO)

def crear_archivos():
    try:
        with open(ARCHIVO_TXT, "a", encoding="utf-8"):
            pass

        with open(ARCHIVO_BIN, "ab"):
            pass

        print("Archivos preparados correctamente.")

        
        if os.path.getsize(ARCHIVO_TXT) == 0 and os.path.getsize(ARCHIVO_BIN) == 0:
            integrantes = [
                ("Karina", "aespa", 2020, 95, 90, 98),
                ("Chaewon", "LE SSERAFIM", 2022, 92, 88, 95),
                ("Eunchae", "LE SSERAFIM", 2022, 89, 85, 91),
                ("Kazuha", "LE SSERAFIM", 2022, 91, 87, 93),
                ("Lisa", "BLACKPINK", 2016, 99, 98, 99),
                ("Jennie", "BLACKPINK", 2016, 98, 96, 98),
                ("Rose", "BLACKPINK", 2016, 96, 94, 97),
                ("Jisoo", "BLACKPINK", 2016, 94, 92, 96),
                ("Minju", "ILLIT", 2024, 88, 84, 90),
                ("Iroha", "ILLIT", 2024, 90, 86, 92),
                ("Wonhee", "ILLIT", 2024, 91, 89, 94)
            ]

            for i, integrante in enumerate(integrantes, 1):
                nombre, grupo, anio, poder, popularidad, rareza = integrante

                with open(ARCHIVO_TXT, "a", encoding="utf-8") as archivo:
                    archivo.write(f"{i}|{nombre}|{grupo}|{anio}\n")

                guardar_binario(i, poder, popularidad, rareza)

            print("Colección inicial de K-POP agregada.")

    except OSError as e:
        print("Error al crear los archivos:", e)


def guardar_binario(id, poder, popularidad, rareza):
    try:
        with open(ARCHIVO_BIN, "ab") as archivo:
            datos = struct.pack(FORMATO, id, poder, popularidad, rareza)
            archivo.write(datos)

    except (OSError, struct.error) as e:
        print("Error al guardar datos binarios:", e)


def agregar_elemento():
    try:
        print("\n--- AGREGAR INTEGRANTE ---")

        nombre = input("Nombre: ").strip()
        grupo = input("Grupo: ").strip()

        if not nombre or not grupo:
            raise ValueError("El nombre y el grupo no pueden estar vacíos.")

        anio = int(input("Año de debut del grupo: "))
        poder = int(input("Nivel de poder (1-100): "))
        popularidad = int(input("Popularidad (1-100): "))
        rareza = int(input("Rareza (1-100): "))

        if not (1900 <= anio <= 2100):
            raise ValueError("El año no es válido.")

        if not all(1 <= x <= 100 for x in [poder, popularidad, rareza]):
            raise ValueError("Las estadísticas deben estar entre 1 y 100.")

        elementos = leer_elementos()
        id = max([e[0] for e in elementos], default=0) + 1

        with open(ARCHIVO_TXT, "a", encoding="utf-8") as archivo:
            archivo.write(f"{id}|{nombre}|{grupo}|{anio}\n")

        guardar_binario(id, poder, popularidad, rareza)

        print("\n¡Integrante agregado correctamente!")

    except ValueError as e:
        print("Error en los datos:", e)

    except OSError as e:
        print("Error al trabajar con los archivos:", e)

    finally:
        print("Proceso de registro finalizado.")


def leer_elementos():
    elementos = []

    try:
        with open(ARCHIVO_TXT, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if len(datos) == 4:
                    elementos.append((
                        int(datos[0]),
                        datos[1],
                        datos[2],
                        int(datos[3])
                    ))

    except FileNotFoundError:
        print("El archivo de texto no existe.")

    except (ValueError, OSError) as e:
        print("Error al leer el archivo:", e)

    return elementos


def mostrar_coleccion():
    print("\n--- MI COLECCIÓN K-POP ---")

    elementos = leer_elementos()

    if not elementos:
        print("La colección está vacía.")
        return

    for id, nombre, grupo, anio in elementos:
        print(f"\nID: {id}")
        print(f"Nombre: {nombre}")
        print(f"Grupo: {grupo}")
        print(f"Año de debut: {anio}")


def buscar_elemento():
    try:
        nombre = input("\nNombre que deseas buscar: ").strip()

        if not nombre:
            raise ValueError("Debes escribir un nombre.")

        elementos = leer_elementos()
        encontrado = False

        for id, nombre_archivo, grupo, anio in elementos:
            if nombre_archivo.lower() == nombre.lower():
                print("\n¡Integrante encontrado!")
                print("ID:", id)
                print("Nombre:", nombre_archivo)
                print("Grupo:", grupo)
                print("Año de debut:", anio)
                encontrado = True

        if not encontrado:
            print("No se encontró ese integrante.")

    except ValueError as e:
        print("Error:", e)


def mostrar_binario():
    print("\n--- ESTADÍSTICAS BINARIAS ---")

    try:
        elementos = leer_elementos()

        with open(ARCHIVO_BIN, "rb") as archivo:
            while True:
                datos = archivo.read(TAMANO)

                if not datos:
                    break

                if len(datos) != TAMANO:
                    print("Advertencia: registro binario incompleto.")
                    break

                id, poder, popularidad, rareza = struct.unpack(FORMATO, datos)

                integrante = next(
                    (e for e in elementos if e[0] == id),
                    None
                )

                if integrante:
                    print(f"\nIntegrante: {integrante[1]}")
                    print(f"Grupo: {integrante[2]}")
                    print(f"Nivel de poder: {poder}")
                    print(f"Popularidad: {popularidad}")
                    print(f"Rareza: {rareza}")

    except FileNotFoundError:
        print("No se encontró el archivo binario.")

    except (OSError, struct.error) as e:
        print("Error al leer los datos binarios:", e)


def menu():
    crear_archivos()

    while True:
        print("\n===== MI COLECCIÓN DIGITAL K-POP =====")
        print("1. Agregar integrante")
        print("2. Mostrar colección completa")
        print("3. Buscar integrante por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        try:
            opcion = input("\nSelecciona una opción: ").strip()

            if opcion == "1":
                agregar_elemento()

            elif opcion == "2":
                mostrar_coleccion()

            elif opcion == "3":
                buscar_elemento()

            elif opcion == "4":
                mostrar_binario()

            elif opcion == "5":
                print("¡Gracias por utilizar la colección K-POP!")
                break

            else:
                print("Opción no válida. Intenta nuevamente.")

        except (ValueError, OSError) as e:
            print("Ocurrió un error:", e)


if __name__ == "__main__":
    menu()
