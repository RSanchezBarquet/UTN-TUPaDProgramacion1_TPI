import csv
import os

NOMBRE_ARCHIVO = "datos_paises.csv"

# LECTURA DE CSV

def obtenerDatosPaises():
    paises = []

    # si no existe, crearlo con encabezado
    if not os.path.exists(NOMBRE_ARCHIVO):
        with open(NOMBRE_ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=["nombre", "poblacion", "superficie", "continente"])
            escritor.writeheader()
        return paises

    # si existe, leerlo
    with open(NOMBRE_ARCHIVO, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            paises.append({
                "nombre": fila["nombre"],
                "poblacion": int(fila["poblacion"]),
                "superficie": int(fila["superficie"]),
                "continente": fila["continente"]
            })
    return paises


# GUARDAR

def guardar_todos(paises):
    with open(NOMBRE_ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["nombre", "poblacion", "superficie", "continente"])
        escritor.writeheader()
        escritor.writerows(paises)

def guardar_uno(pais):
    with open(NOMBRE_ARCHIVO, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["nombre", "poblacion", "superficie", "continente"])
        escritor.writerow(pais)


# VALIDACIONES

def validar_numero_positivo(texto):
    return texto.isdigit()

def existe_pais(nombre):
    paises = obtenerDatosPaises()
    for pais in paises:
        if pais["nombre"].lower() == nombre.lower().strip():
            return pais
    return None
 

# AGREGAR

def agregar_pais():
    print("\n--- Agregar país ---")
    nombre = input("Nombre: ").strip()

    if existe_pais(nombre):
        print("El país ya existe.")
        return

    poblacion = input("Población: ").strip()
    if not validar_numero_positivo(poblacion):
        print("Población inválida.")
        return

    superficie = input("Superficie: ").strip()
    if not validar_numero_positivo(superficie):
        print("Superficie inválida.")
        return

    continente = input("Continente: ").strip()

    pais = {
        "nombre": nombre,
        "poblacion": int(poblacion),
        "superficie": int(superficie),
        "continente": continente
    }

    guardar_uno(pais)
    print("País agregado con éxito.")

# ACTUALIZAR

def actualizar_pais():
    print("\n--- Actualizar país ---")
    nombre = input("Nombre del país a actualizar: ").strip()

    paises = obtenerDatosPaises()
    pais = None

    for p in paises:
        if p["nombre"].lower() == nombre.lower():
            pais = p
            break

    if pais is None:
        print("País no encontrado.")
        return

    print("Enter para no modificar")
    nueva_poblacion = input("Nueva población: ").strip()
    nueva_superficie = input("Nueva superficie: ").strip()

    if nueva_poblacion:
        if not validar_numero_positivo(nueva_poblacion):
            print("Población inválida.")
            return
        pais["poblacion"] = int(nueva_poblacion)

    if nueva_superficie:
        if not validar_numero_positivo(nueva_superficie):
            print("Superficie inválida.")
            return
        pais["superficie"] = int(nueva_superficie)

    guardar_todos(paises)
    print("País actualizado.")


# BUSCAR

def buscar_pais():
    print("\n--- Buscar país ---")
    termino = input("Ingrese el nombre o parte del nombre del país: ").strip().lower()

    paises = obtenerDatosPaises()
    encontrados = []

    for pais in paises:
        if termino in pais["nombre"].lower():
            encontrados.append(pais)

    if not encontrados:
        print("No se encontraron países.")
        return

    print(f"\nSe encontraron {len(encontrados)} país(es):")
    for pais in encontrados:
        print(f"Nombre: {pais['nombre']}, Población: {pais['poblacion']}, Superficie: {pais['superficie']}, Continente: {pais['continente']}")


# FILTRAR

def filtrar():
    print("\n--- Filtrar países ---")
    continente = input("Continente (enter para omitir): ").strip().lower()
    poblacion_min = input("Población mínima (enter para omitir): ").strip()
    poblacion_max = input("Población máxima (enter para omitir): ").strip()
    superficie_min = input("Superficie mínima (enter para omitir): ").strip()
    superficie_max = input("Superficie máxima (enter para omitir): ").strip()

    paises = obtenerDatosPaises()
    filtrados = []

    for pais in paises:
        if continente and pais["continente"].lower() != continente:
            continue
        if poblacion_min and pais["poblacion"] < int(poblacion_min):
            continue
        if poblacion_max and pais["poblacion"] > int(poblacion_max):
            continue
        if superficie_min and pais["superficie"] < int(superficie_min):
            continue
        if superficie_max and pais["superficie"] > int(superficie_max):
            continue
        filtrados.append(pais)

    if not filtrados:
        print("No se encontraron países con los filtros aplicados.")
        return

    print(f"\nSe encontraron {len(filtrados)} país(es):")
    for pais in filtrados:
        print(f"Nombre: {pais['nombre']}, Población: {pais['poblacion']}, Superficie: {pais['superficie']}, Continente: {pais['continente']}")


# ORDENAR Y MOSTRAR

# claves para ordenar

def clave_nombre(pais):
    return pais["nombre"].lower()

def clave_poblacion(pais):
    return pais["poblacion"]

def clave_superficie(pais):
    return pais["superficie"]


# funciones de ordenamiento

def ordenar_por_nombre(paises):
    paises.sort(key=clave_nombre)

def ordenar_por_poblacion(paises):
    paises.sort(key=clave_poblacion)

def ordenar_por_superficie(paises):
    paises.sort(key=clave_superficie)

def ordenar_mostar():
    print("\n--- Ordenar y mostrar países ---")
    criterio = input("Criterio (nombre/poblacion/superficie): ").strip().lower()
    orden = input("Orden (asc/desc): ").strip().lower()

    paises = obtenerDatosPaises()

    if criterio not in ["nombre", "poblacion", "superficie"]:
        print("Criterio inválido.")
        return

    # Ordenamiento ascendente por defecto
    if criterio == "nombre":
        ordenar_por_nombre(paises)
    elif criterio == "poblacion":
        ordenar_por_poblacion(paises)
    elif criterio == "superficie":
        ordenar_por_superficie(paises)

    # Si pidió descendente, invertimos
    if orden == "desc":
        paises.reverse()

    print("\nPaíses ordenados:\n")
    for pais in paises:
        print(f"{pais['nombre']} - Pob: {pais['poblacion']} - Sup: {pais['superficie']} - Cont: {pais['continente']}")



# ESTADISTICAS

def estadisticas():
    print("\n--- Estadísticas ---")

    paises = obtenerDatosPaises()
    if not paises:
        print("No hay datos cargados.")
        return

    mayor = paises[0]
    menor = paises[0]

    total_poblacion = 0
    total_superficie = 0

    continentes = {}

    for pais in paises:
        if pais["poblacion"] > mayor["poblacion"]:
            mayor = pais
        if pais["poblacion"] < menor["poblacion"]:
            menor = pais

        total_poblacion += pais["poblacion"]
        total_superficie += pais["superficie"]

        cont = pais["continente"]
        if cont not in continentes:
            continentes[cont] = 0
        continentes[cont] += 1

    print(f"País con mayor población: {mayor['nombre']} ({mayor['poblacion']})")
    print(f"País con menor población: {menor['nombre']} ({menor['poblacion']})")
    print(f"Promedio de población: {total_poblacion / len(paises):.2f}")
    print(f"Promedio de superficie: {total_superficie / len(paises):.2f}")

    print("\nCantidad de países por continente:")
    for cont, cant in continentes.items():
        print(f"{cont}: {cant}")


# MENÚ PRINCIPAL

def guardar():
    print("Datos guardados.")

def mostrar_menu():
    while True:
        print("\n" + "*"*40)
        print("1. Agregar país")
        print("2. Actualizar país")
        print("3. Buscar país")
        print("4. Filtrar")
        print("5. Ordenar y mostrar")
        print("6. Estadísticas")
        print("7. Guardar")
        print("0. Salir")
        print("*"*40)

        opcion = input("Ingrese opción: ").strip()

        match opcion:
            case "1": agregar_pais()
            case "2": actualizar_pais()
            case "3": buscar_pais()
            case "4": filtrar()
            case "5": ordenar_mostar()
            case "6": estadisticas()
            case "7": guardar()
            case "0":
                print("Adiós :)")
                break
            case _:
                print("Opción inválida.")

mostrar_menu()
