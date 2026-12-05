# Mesa de Partes Digital para Ayuda Humanitaria

Proyecto académico del Grupo 03 — Universidad Privada del Norte (UPN).
Curso: Fundamentos de Programación.

## Descripción

Prototipo en Python para registrar, consultar y ordenar solicitudes de ayuda humanitaria ante emergencias. Utiliza archivos CSV para conservar los registros y permite exportarlos a Excel.

## Requisitos

- Python 3 o Google Colab.
- Biblioteca openpyxl para exportar a Excel.
- Las bibliotecas csv y os están incluidas en Python.

## Ejecución en Google Colab

1. Abrir https://colab.research.google.com/ y crear un cuaderno.
2. Copiar el contenido de [mesa_partes.py](mesa_partes.py) en una celda de código.
3. Si hace falta, instalar openpyxl en otra celda con `!pip install openpyxl`.
4. Ejecutar la celda del programa y seleccionar una opción del menú.

## Ejecución local

Descargar el archivo mesa_partes.py y abrir una terminal en su carpeta:

```bash
python -m pip install openpyxl
python mesa_partes.py
```

## Menú principal

1. Registrar solicitud.
2. Mostrar solicitudes por prioridad.
3. Buscar solicitud por código.
4. Descargar archivo CSV.
5. Descargar archivo Excel.
6. Salir.

## Cálculo de prioridad

Puntaje = número de personas damnificadas × factor de emergencia.

| Emergencia | Factor |
| --- | --- |
| Baja | 1 |
| Media | 2 |
| Alta | 3 |

Ejemplo simulado: 20 damnificados con emergencia alta obtienen 60 puntos.

## Archivos generados

- solicitudes.csv: almacenamiento de solicitudes.
- solicitudes.xlsx: reporte generado mediante la opción 5.

En Colab, descargar los archivos antes de finalizar la sesión para conservarlos. En ejecución local se guardan en el directorio de trabajo.

## Alcance y privacidad

Esta es la versión inicial del prototipo académico. La regla de prioridad es demostrativa y no sustituye los protocolos oficiales ni la evaluación de personal competente. Utilizar únicamente datos ficticios para las demostraciones y no publicar registros personales en el repositorio.
