import csv
import os
ARCHIVO_CSV = "solicitudes.csv"
ARCHIVO_EXCEL = "solicitudes.xlsx"
CAMPOS = [
    "Codigo",
    "Solicitante",
    "Ubicacion",
    "Recurso",
    "Cantidad",
    "Damnificados",
    "Emergencia",
    "Puntaje"
]
RECURSOS = ["Agua", "Alimentos", "Medicamentos", "Frazadas", "Otros"]
EMERGENCIAS = ["Baja", "Media", "Alta"]
VALOR_EMERGENCIA = {"Baja": 1, "Media": 2, "Alta": 3}
def cargar_solicitudes():
    """Crea el CSV si no existe y carga las solicitudes."""
    if not os.path.exists(ARCHIVO_CSV):
        with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
            escritor.writeheader()
    with open(ARCHIVO_CSV, "r", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))
def guardar_solicitudes(solicitudes):
    """Guarda las solicitudes en el CSV."""
    with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(solicitudes)
def pedir_texto(mensaje):
    """Solicita un texto y vuelve a preguntar si está vacío."""
    while True:
        respuesta = input(mensaje).strip()
        if respuesta:
            return respuesta
        print("Alerta: la respuesta no puede estar vacía.")
def pedir_numero(mensaje):
    """Solicita un número entero mayor que cero."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero > 0:
                return numero
            print("Alerta: escribe un número mayor que cero.")
        except ValueError:
            print("Alerta: escribe un número entero válido.")
def elegir_opcion(opciones, mensaje):
    """Muestra opciones numeradas y devuelve la elegida."""
    for numero, opcion in enumerate(opciones, start=1):
        print(f"{numero}. {opcion}")
    while True:
        try:
            numero = int(input(mensaje))
            if 1 <= numero <= len(opciones):
                return opciones[numero - 1]
            print(f"Alerta: elige un número del 1 al {len(opciones)}.")
        except ValueError:
            print("Alerta: escribe un número válido.")
def registrar_solicitud(solicitudes):
    """Registra una solicitud y calcula su prioridad."""
    print("\n--- Registrar solicitud de ayuda ---")
    solicitante = pedir_texto("Nombre del solicitante: ")
    ubicacion = pedir_texto("Ubicación afectada: ")
    print("\nRecurso solicitado:")
    recurso = elegir_opcion(RECURSOS, "Elige el recurso: ")
    cantidad = pedir_numero("Cantidad solicitada: ")
    damnificados = pedir_numero("Personas damnificadas: ")
    print("\nNivel de emergencia:")
    emergencia = elegir_opcion(EMERGENCIAS, "Elige la emergencia: ")
    codigo = f"SOL-{len(solicitudes) + 1:04d}"
    puntaje = damnificados * VALOR_EMERGENCIA[emergencia]
    solicitud = {
        "Codigo": codigo,
        "Solicitante": solicitante,
        "Ubicacion": ubicacion,
        "Recurso": recurso,
        "Cantidad": cantidad,
        "Damnificados": damnificados,
        "Emergencia": emergencia,
        "Puntaje": puntaje
    }
    solicitudes.append(solicitud)
    guardar_solicitudes(solicitudes)
    print(f"\nSolicitud registrada con el código {codigo}.")
    print(f"Puntaje de prioridad: {puntaje}")
def mostrar_solicitudes(solicitudes):
    """Muestra las solicitudes de mayor a menor prioridad."""
    if not solicitudes:
        print("\nNo hay solicitudes registradas.")
        return
    ordenadas = sorted(
        solicitudes,
        key=lambda solicitud: int(solicitud["Puntaje"]),
        reverse=True
    )
    print("\n--- Solicitudes por prioridad ---")
    for solicitud in ordenadas:
        print("------------------------------")
        print(f"Código: {solicitud['Codigo']}")
        print(f"Solicitante: {solicitud['Solicitante']}")
        print(f"Ubicación: {solicitud['Ubicacion']}")
        print(
            f"Recurso: {solicitud['Recurso']} "
            f"(cantidad: {solicitud['Cantidad']})"
        )
        print(f"Damnificados: {solicitud['Damnificados']}")
        print(f"Emergencia: {solicitud['Emergencia']}")
        print(f"Puntaje: {solicitud['Puntaje']}")
def buscar_solicitud(solicitudes):
    """Busca una solicitud por su código."""
    codigo = input("Escribe el código, por ejemplo SOL-0001: ")
    codigo = codigo.strip().upper()
    for solicitud in solicitudes:
        if solicitud["Codigo"].upper() == codigo:
            print("\nSolicitud encontrada:")
            for campo in CAMPOS:
                print(f"{campo}: {solicitud[campo]}")
            return
    print("Alerta: no se encontró una solicitud con ese código.")
def descargar_archivo(nombre):
    """Descarga un archivo desde Google Colab."""
    try:
        from google.colab import files
        files.download(nombre)
    except ImportError:
        print("El archivo está guardado en:")
        print(os.path.abspath(nombre))
def descargar_csv(solicitudes):
    """Guarda y descarga el archivo CSV."""
    guardar_solicitudes(solicitudes)
    descargar_archivo(ARCHIVO_CSV)
def descargar_excel(solicitudes):
    """Crea y descarga el archivo Excel."""
    try:
        from openpyxl import Workbook
    except ImportError:
        print("Falta la librería openpyxl.")
        print("En Google Colab, ejecuta: !pip install openpyxl")
        return
    libro = Workbook()
    hoja = libro.active
    hoja.title = "Solicitudes"
    hoja.append(CAMPOS)
    for solicitud in solicitudes:
        hoja.append([solicitud[campo] for campo in CAMPOS])
    hoja.freeze_panes = "A2"
    libro.save(ARCHIVO_EXCEL)
    descargar_archivo(ARCHIVO_EXCEL)
def iniciar_programa():
    """Muestra el menú principal del sistema."""
    solicitudes = cargar_solicitudes()
    while True:
        print("\n=== SISTEMA DE AYUDA HUMANITARIA ===")
        print("1. Registrar solicitud")
        print("2. Mostrar solicitudes por prioridad")
        print("3. Buscar solicitud")
        print("4. Descargar archivo CSV")
        print("5. Descargar archivo Excel")
        print("6. Salir")
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            registrar_solicitud(solicitudes)
        elif opcion == "2":
            mostrar_solicitudes(solicitudes)
        elif opcion == "3":
            buscar_solicitud(solicitudes)
        elif opcion == "4":
            descargar_csv(solicitudes)
        elif opcion == "5":
            descargar_excel(solicitudes)
        elif opcion == "6":
            print("Programa finalizado.")
            break
        else:
            print("Alerta: elige una opción del 1 al 6.")
iniciar_programa()
