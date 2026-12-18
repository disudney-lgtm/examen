def menu():
 print("\n=========== ferreteria tecnotools======")
 print("1 registrar herramienta")
 print("2 consultar herramientas")
 print("3 buscar herramienta")
 print("4 modificar herramienta")
 print("5 salir")
def programa_principal():
 while True:
  menu()
def leer_opcion():
    """Solicita y valida una opcion numerica del menu (1 a 6)."""
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe ingresar un número entero")
def unidades_categoria(herramientas, bodega, categoria):
    """Muestra el total de unidades disponibles para una categoria."""
    total = 0
    for codigo, datos in herramientas.items():
        if datos[1].strip().lower() == categoria.strip().lower():
            if codigo in bodega:
                total += bodega[codigo][1]
    print("El total de unidades disponibles es:", total)
def busqueda_precio(herramientas, bodega, p_min, p_max):
    """Muestra herramientas con stock y precio dentro del rango."""
    resultados = []
    for codigo, datos_bodega in bodega.items():
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if codigo in herramientas and p_min <= precio <= p_max and unidades != 0:
            nombre = herramientas[codigo][0]
            resultados.append(nombre + "--" + codigo)
    resultados.sort(key=lambda elemento: elemento.split("--")[0].lower())
    if resultados:
        print("Las herramientas encontradas son:", resultados)
    else:
        print("No hay herramientas en ese rango de precios.")
def buscar_codigo(diccionario, codigo):
    """Retorna True si el codigo existe en el diccionario."""
    for clave in diccionario:
        if clave.upper() == codigo.upper():
            return True
    return False
def actualizar_precio(bodega, codigo, nuevo_precio):
    """Actualiza el precio si el codigo existe y retorna un booleano."""
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False
# Funciones de validacion: reciben un dato y retornan True o False.

def validar_codigo(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_nombre(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_categoria(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_subcategoria(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_marca(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_pais_origen(dato):
    return isinstance(dato, str) and dato.strip() != ""
def validar_es_electrica(dato):
    return isinstance(dato, str) and dato.strip().lower() in ("s", "n")
def validar_precio(dato):
    return type(dato) is int and dato > 0


def validar_unidades(dato):
    return type(dato) is int and dato >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria,
                        subcategoria, marca, pais_origen, es_electrica,
                        precio, unidades):
    """Agrega la herramienta a ambos diccionarios si el codigo no existe."""
    if buscar_codigo(herramientas, codigo) or buscar_codigo(bodega, codigo):
        return False

    herramientas[codigo] = [
        nombre.strip(),
        categoria.strip(),
        subcategoria.strip(),
        marca.strip(),
        pais_origen.strip(),
        es_electrica
    ]

    bodega[codigo] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    """Elimina el codigo de ambos diccionarios y retorna un booleano."""
    if buscar_codigo(herramientas, codigo) and buscar_codigo(bodega, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def programa_principal():
    # Los dos diccionarios se crean en el programa principal.
    herramientas = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]
    }

    bodega = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4]
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ").strip()
            if categoria == "":
                print("La categoría no puede estar vacía.")
            else:
                unidades_categoria(herramientas, bodega, categoria)

        elif opcion == 2:
            # La validacion de ambos precios se realiza en el programa principal.
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue

                if p_min < 0 or p_max < 0 or p_min > p_max:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    continue

                break

            busqueda_precio(herramientas, bodega, p_min, p_max)

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código de la herramienta: ").strip().upper()

                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        print("El precio debe ser un número entero mayor que cero.")
                    except ValueError:
                        print("Debe ingresar un número entero.")

                actualizado = actualizar_precio(bodega, codigo, nuevo_precio)

                if actualizado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                while True:
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if continuar in ("s", "n"):
                        break
                    print("Ingrese s o n.")

                if continuar == "n":
                    break

        elif opcion == 4:
            # Se solicitan todos los datos antes de registrar.
            codigo = input("Ingrese código: ").strip().upper()
            nombre = input("Ingrese nombre: ").strip()
            categoria = input("Ingrese categoría: ").strip()
            subcategoria = input("Ingrese subcategoría: ").strip()
            marca = input("Ingrese marca: ").strip()
            pais_origen = input("Ingrese país de origen: ").strip()
            es_electrica_texto = input("¿Es eléctrica? (s/n): ").strip()

            try:
                precio = int(input("Ingrese precio: "))
                unidades = int(input("Ingrese unidades: "))
            except ValueError:
                print("El precio y las unidades deben ser números enteros.")
                continue

            # Cada campo se valida de forma independiente.
            datos_validos = True

            if not validar_codigo(codigo):
                print("El código no puede estar vacío.")
                datos_validos = False
            if not validar_nombre(nombre):
                print("El nombre no puede estar vacío.")
                datos_validos = False
            if not validar_categoria(categoria):
                print("La categoría no puede estar vacía.")
                datos_validos = False
            if not validar_subcategoria(subcategoria):
                print("La subcategoría no puede estar vacía.")
                datos_validos = False
            if not validar_marca(marca):
                print("La marca no puede estar vacía.")
                datos_validos = False
            if not validar_pais_origen(pais_origen):
                print("El país de origen no puede estar vacío.")
                datos_validos = False
            if not validar_es_electrica(es_electrica_texto):
                print("Debe ingresar s o n para indicar si es eléctrica.")
                datos_validos = False
            if not validar_precio(precio):
                print("El precio debe ser un número entero mayor que cero.")
                datos_validos = False
            if not validar_unidades(unidades):
                print("Las unidades deben ser un número entero mayor o igual a cero.")
                datos_validos = False

            if datos_validos:
                es_electrica = es_electrica_texto.strip().lower() == "s"

                agregado = agregar_herramienta(
                    herramientas, bodega, codigo, nombre, categoria,
                    subcategoria, marca, pais_origen, es_electrica,
                    precio, unidades
                )

                if agregado:
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            eliminada = eliminar_herramienta(herramientas, bodega, codigo)

            if eliminada:
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    programa_principal()







