nombre_del_archivo = "hola.txt"

try:

    with open(nombre_del_archivo, 'r', encoding='utf-8') as file:
        print(f'El texto del fichero: {nombre_del_archivo}')

        for line in file:
            print(line.strip())

except FileNotFoundError:
    print(f"No se encontro el nombre del archivo {nombre_del_archivo}")

except Exception as e:
    print(e)