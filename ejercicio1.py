def validar_titulo(titulo):
    if len(titulo.strip()) < 2:
        return False
    return True

def validar_segundos(segundos):
    if segundos > 0:
        return True
    return False

def validar_reproducciones(reproducciones):
    if reproducciones >= 0:
        return True
    return False

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar canción")
    print("2. Buscar canción")
    print("3. Eliminar canción")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Elige una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Opción no válida. Debe ser entre 1 y 6.")
        except:
            print("Error: Ingresa un número entero válido.")
            opcion = 0
    return opcion

def actualizar_favoritas(playlist):
    for cancion in playlist:
        if cancion["reproducciones"] >= 100:
            cancion["favorita"] = True
        else:
            cancion["favorita"] = False

def mostrar_canciones(playlist):
    if len(playlist) == 0:
        print("\nLa playlist está vacía.")
        return

    actualizar_favoritas(playlist)
    print("\n=== LISTA DE CANCIONES ===")
    for cancion in playlist:
        if cancion["favorita"] == True:
            estado = "FAVORITA"
        else:
            estado = "NO FAVORITA"
        print(f"Titulo: {cancion['titulo']}")
        print(f"Duración (seg): {cancion['segundos']}")
        print(f"Reproducciones: {cancion['reproducciones']}")
        print(f"Favorita: {estado}")
        print("--------------------------------------------")

def buscar_cancion(playlist, titulo_buscado):
    for indice in range(len(playlist)):
        if playlist[indice]["titulo"] == titulo_buscado:
            return indice
    return -1

def eliminar_cancion(playlist):
    if len(playlist) == 0:
        print("\nLa playlist está vacía, no hay nada que eliminar.")
        return

    titulo = input("Ingresa el titulo de la canción a eliminar: ")
    pos = buscar_cancion(playlist, titulo)

    if pos != -1:
        playlist.pop(pos)
        print(f"La canción '{titulo}' fue eliminada de la playlist.")
    else:
        print(f"La canción '{titulo}' no se encuentra en la playlist.")

def agregar_cancion(playlist):
    titulo = input("Titulo de la canción: ")
    if not validar_titulo(titulo):
        print("Error: El titulo debe tener al menos 2 caracteres y no estar vacío.")
        return

    try:
        segundos = int(input("Duración en segundos: "))
    except:
        print("Error: Los minutos deben ser un número entero.")
        return

    if not validar_segundos(segundos):
        print("Error: La canción debe durar al menos mas de 0 segundos.")
        return

    try:
        reproducciones = int(input("Cantidad de reproducciones: "))
    except:
        print("Error: Las reproducciones deben ser un número entero.")
        return

    if not validar_reproducciones(reproducciones):
        print("Error: Las reproducciones deben ser mayores a 0.")
        return

    cancion = {
        "titulo": titulo.strip(),
        "segundos": segundos,
        "reproducciones": reproducciones,
        "favorita": False
    }
    playlist.append(cancion)
    print(f"Canción '{cancion['titulo']}' agregada con éxito.")

playlist = []
opcion = 0

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    match opcion:
        case 1:
            agregar_cancion(playlist)
        case 2:
            if len(playlist) == 0:
                print("\nLa playlist está vacía.")
            else:
                titulo = input("Ingresa el titulo de la canción a buscar: ")
                pos = buscar_cancion(playlist, titulo)
                if pos != -1:
                    c = playlist[pos]
                    estado = "FAVORITA" if c["favorita"] else "NO FAVORITA"
                    print(f"\nEncontrada en la posición {pos + 1}:")
                    print(f"Titulo: {c['titulo']} | Segundos: {c['segundos']} | Reproducciones: {c['reproducciones']} | Estado: {estado}")
                else:
                    print(f"La canción '{titulo}' no se encuentra en la playlist.")
        case 3:
            if len(playlist) == 0:
                print("\nLa playlist está vacía.")
            else:
                titulo = input("Ingresa el nombre de la canción a eliminar: ")
                pos = eliminar_cancion(playlist, titulo)
                if pos != -1:
                    c = playlist[pos]
                    estado = "POPULAR" if c["popular"] else "NO FAVORITA"
                    print(f"Titulo: {c['titulo']}")
                else:
                    print(f"La canción '{titulo}' no se encuentra registrada.")
        case 4:
             actualizar_favoritas(playlist)
             print("\nEstado de favorito" \
             " actualizado.")
        case 5:
            actualizar_favoritas(playlist)
            mostrar_canciones(playlist)
            print(f"Titulo: {c['titulo']} | Segundos: {c['segundos']} | Reproducciones: {c['reproducciones']} | Estado: {estado}")
        case 6:
            print("Gracias por usar el sistema. Vuelva Pronto")