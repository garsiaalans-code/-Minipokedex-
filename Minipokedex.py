import os
import pickle

TEXT_FILE = "pokedex.txt"
BIN_FILE = "pokedex_stats.bin"


def crear_archivo_texto_si_no_existe():
    if not os.path.exists(TEXT_FILE):
        try:
            with open(TEXT_FILE, "w", encoding="utf-8") as f:
                f.write("nombre|tipo|generacion|region|calificacion\n")
        except OSError as e:
            print("Error al crear el archivo de texto:", e)


def mostrar_coleccion():
    print("\n--- Colección completa (archivo de texto) ---")
    f = None
    try:
        f = open(TEXT_FILE, "r", encoding="utf-8")
        lineas = f.readlines()
        if len(lineas) <= 1:
            print("La colección está vacía.")
            return
        
        for linea in lineas[1:]:
            linea = linea.strip()
            if not linea:
                continue
            nombre, tipo, generacion, region, calificacion = linea.split("|")
            print(
                f"- {nombre} | Tipo: {tipo} | Gen: {generacion} | "
                f"Región: {region} | Calificación: {calificacion}"
            )
    except FileNotFoundError:
        print("El archivo de texto no existe. Agrega al menos un elemento primero.")
    except ValueError as e:
        print("Error al procesar una línea del archivo:", e)
    finally:

        if f is not None:
            f.close()


def buscar_en_texto_por_nombre(nombre_busqueda):
    try:
        with open(TEXT_FILE, "r", encoding="utf-8") as f:
            next(f)
            for linea in f:
                partes = linea.strip().split("|")
                if len(partes) != 5:
                    continue
                nombre, tipo, generacion, region, calificacion = partes
                if nombre.lower() == nombre_busqueda.lower():
                    return {
                        "nombre": nombre,
                        "tipo": tipo,
                        "generacion": generacion,
                        "region": region,
                        "calificacion": calificacion,
                    }
    except FileNotFoundError:
        return None
    return None


def buscar_pokemon_por_nombre():
    print("\n--- Buscar Pokémon por nombre ---")
    nombre = input("Nombre a buscar: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    info = buscar_en_texto_por_nombre(nombre)
    if info is None:
        print(f"No se encontró '{nombre}' en el archivo de texto.")
    else:
        print("Encontrado:")
        print(f"Nombre      : {info['nombre']}")
        print(f"Tipo        : {info['tipo']}")
        print(f"Generación  : {info['generacion']}")
        print(f"Región      : {info['region']}")
        print(f"Calificación: {info['calificacion']}")

def cargar_stats_binarias():

    if not os.path.exists(BIN_FILE):
        return {}

    try:
        with open(BIN_FILE, "rb") as f:
            data = pickle.load(f)
            if not isinstance(data, dict):
                print("Formato binario inesperado, se reiniciará el archivo.")
                return {}
            return data
    except FileNotFoundError:
        print("Archivo binario no encontrado. Se creará uno nuevo al guardar.")
        return {}
    except (OSError, pickle.PickleError) as e:
        print("Error al leer archivo binario:", e)
        return {}


def guardar_stats_binarias(data):
    try:
        with open(BIN_FILE, "wb") as f:
            pickle.dump(data, f)
    except OSError as e:
        print("Error al guardar archivo binario:", e)

def mostrar_datos_binarios():
    print("\n--- Datos binarios de un Pokémon ---")
    nombre = input("Nombre del Pokémon: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    stats = cargar_stats_binarias()
    key = nombre.lower()

    if key not in stats:
        print(f"No hay datos binarios guardados para '{nombre}'.")
        return

    registro = stats[key]
    print(f"Nombre       : {registro['nombre']}")
    print(f"Nivel poder  : {registro['nivel_poder']}")
    print(f"Rareza       : {registro['rareza']}")
    print(f"Popularidad  : {registro['popularidad']}")

    info_texto = buscar_en_texto_por_nombre(nombre)
    if info_texto:
        print("\nInformación de texto asociada:")
        print(f"Tipo         : {info_texto['tipo']}")
        print(f"Generación   : {info_texto['generacion']}")
        print(f"Región       : {info_texto['region']}")
        print(f"Calificación : {info_texto['calificacion']}")
    else:
        print("No se encontró información de texto asociada (archivo .txt).")


def leer_entero_en_rango(mensaje, minimo, maximo):
   
    while True:
        cadena = input(mensaje)
        if not cadena.strip():
            print("La entrada no puede estar vacía.")
            continue
        try:
            valor = int(cadena)
            if valor < minimo or valor > maximo:
                raise ValueError(f"El valor debe estar entre {minimo} y {maximo}.")
            return valor
        except ValueError as e:
            print("Error de conversión o rango:", e)


def leer_flotante_en_rango(mensaje, minimo, maximo):
    while True:
        cadena = input(mensaje)
        if not cadena.strip():
            print("La entrada no puede estar vacía.")
            continue
        try:
            valor = float(cadena)
            if valor < minimo or valor > maximo:
                raise ValueError(f"El valor debe estar entre {minimo} y {maximo}.")
            return valor
        except ValueError as e:
            print("Error de conversión o rango:", e)

def agregar_pokemon():
    crear_archivo_texto_si_no_existe()
    print("\n--- Agregar Pokémon ---")

    nombre = input("Nombre del Pokémon: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    tipo = input("Tipo principal (fuego, agua, planta, etc.): ").strip() or "Desconocido"
    region = input("Región (Kanto, Johto, etc.): ").strip() or "Desconocida"

    generacion = leer_entero_en_rango("Generación (1-9): ", 1, 9)
    calificacion = leer_flotante_en_rango("Calificación personal (0-10): ", 0, 10)

    nivel_poder = leer_entero_en_rango("Nivel de poder (1-100): ", 1, 100)
    rareza = leer_entero_en_rango("Rareza (1-100): ", 1, 100)
    popularidad = leer_entero_en_rango("Popularidad (0-100000): ", 0, 100000)

    try:
        with open(TEXT_FILE, "a", encoding="utf-8") as f:
            f.write(f"{nombre}|{tipo}|{generacion}|{region}|{calificacion}\n")
    except OSError as e:
        print("Error al escribir en el archivo de texto:", e)
        return

    stats = cargar_stats_binarias()
    key = nombre.lower()
    stats[key] = {
        "nombre": nombre,
        "nivel_poder": nivel_poder,
        "rareza": rareza,
        "popularidad": popularidad,
    }
    guardar_stats_binarias(stats)

    print(f"\nPokémon '{nombre}' agregado correctamente.\n"
          "Recuerda que necesitas al menos 5 registros para la tarea.")


def menu():
    crear_archivo_texto_si_no_existe()

    while True:
        print("\n===== MI COLECCIÓN DIGITAL - MiniPokedex =====")
        print("1. Agregar Pokémon")
        print("2. Mostrar colección completa")
        print("3. Buscar Pokémon por nombre (texto)")
        print("4. Mostrar datos binarios de un Pokémon")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        try:
            if not opcion.strip():
                # Ejemplo de raise en el menú
                raise ValueError("La opción no puede estar vacía.")
            if opcion not in ("1", "2", "3", "4", "5"):
                raise ValueError("Opción no válida. Debe ser un número del 1 al 5.")
        except ValueError as e:
            print("Error:", e)
            continue

        if opcion == "1":
            agregar_pokemon()
        elif opcion == "2":
            mostrar_coleccion()
        elif opcion == "3":
            buscar_pokemon_por_nombre()
        elif opcion == "4":
            mostrar_datos_binarios()
        elif opcion == "5":
            print("Saliendo de la MiniPokedex. ¡Adiós!")
            break


if __name__ == "__main__":
    menu()
