def leer_archivo(nombre_archivo):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"Error: el archivo '{nombre_archivo}' no existe.")
        return None


def procesar_datos(lineas):
    total_partidas = 0
    jugadores = set()
    suma_puntajes_global = 0

    # Dictionnaire : somme totale des points par joueur
    puntos_acumulados = {}

    for linea in lineas:
        partes = linea.strip().split(";")

        if len(partes) != 4:
            continue

        nickname, nivel, puntaje, minutos = partes

        try:
            puntaje = int(puntaje)
        except ValueError:
            continue

        total_partidas += 1
        jugadores.add(nickname)
        suma_puntajes_global += puntaje

        # Accumuler le total des points du joueur
        if nickname not in puntos_acumulados:
            puntos_acumulados[nickname] = puntaje
        else:
            puntos_acumulados[nickname] += puntaje

    media = suma_puntajes_global / total_partidas if total_partidas > 0 else 0

    return total_partidas, len(jugadores), media, puntos_acumulados


def generar_archivos(total, jugadores, media, puntos_acumulados):

    # -------------------------------
    # FICHERO resumen_general.txt
    # -------------------------------
    with open("resumen_general.txt", "w", encoding="utf-8") as f:
        f.write("RESUMEN GENERAL SYNAPSE GAME\n")
        f.write("----------------------------\n")
        f.write(f"Total de partidas: {total}\n")
        f.write(f"Total de jugadores distintos: {jugadores}\n")
        f.write(f"Puntuación media global: {media}\n")

    # -------------------------------
    # FICHERO ranking_jugadores.txt
    # -------------------------------
    ranking = sorted(
        puntos_acumulados.items(),
        key=lambda x: x[1],
        reverse=True
    )

    with open("ranking_jugadores.txt", "w", encoding="utf-8") as f:
        f.write("RANKING DE JUGADORES\n")
        f.write("--------------------\n")
        pos = 1

        for nickname, total_puntos in ranking:
            f.write(
                f"{pos}) {nickname} - suma de puntos total : {total_puntos} puntos\n"
            )
            pos += 1


def main():
    archivo = input("Por favor, ingrese el nombre del archivo a analizar: ")

    lineas = leer_archivo(archivo)
    if lineas is None:
        return

    total, n_jugadores, media, puntos_acumulados = procesar_datos(lineas)

    generar_archivos(total, n_jugadores, media, puntos_acumulados)

    print("\nResultado:")
    print(f"Total de partidas: {total}")
    print(f"Total de jugadores distintos: {n_jugadores}")
    print(f"Puntuación media global: {media}")

    print("\nGenerando txt...")
    print("Archivo 'resumen_general.txt' generado correctamente.")
    print("Archivo 'ranking_jugadores.txt' generado correctamente.")


if __name__ == "__main__":
    main()
