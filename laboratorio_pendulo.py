#Hola, Soy Gian Karlo Manrique Erazo, ya rehice todo el codigo, fue algo demorado y me trasnoche un poco, pero bueno, aqui esta, disculpe los pocos comentarios, tengo sueño, disculpe profe.
import csv
import math
import statistics

#Configuración y datos globales
mediciones = []  # Lista de tuplas (L, T)
ARCHIVO_CSV = "datos_pendulo.csv"


#Funciones auxiliares
def pedir_positivo(mensaje):
    """Solicita un número real positivo y valida la entrada."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("Error: el valor debe ser un número positivo mayor que cero.")
        except ValueError:
            print("Error: entrada inválida. Debes ingresar un número.")


def calcular_g(longitud, periodo):
    """Calcula g = 4 * pi^2 * L / T^2."""
    return (4 * (math.pi ** 2) * longitud) / (periodo ** 2)


def obtener_lista_g():
    """Devuelve una lista con el valor de g para cada medición."""
    return [calcular_g(longitud, periodo) for longitud, periodo in mediciones]


#Opciones del menú
def agregar_medicion():
    """Opción 1: Agrega una tupla (L, T) a mediciones."""
    longitud = pedir_positivo("Longitud L (m): ")
    periodo = pedir_positivo("Periodo T (s): ")
    mediciones.append((longitud, periodo))
    print("Medicion agregada correctamente.")


def mostrar_tabla():
    """Opción 2: Muestra la tabla de mediciones y g con 4 decimales."""
    if not mediciones:
        print("No hay mediciones registradas.")
        return

    print("\n" + "-" * 52)
    print(f"{'No.':<5} {'L (m)':<12} {'T (s)':<12} {'g (m/s^2)':<14}")
    print("-" * 52)
    for i, (longitud, periodo) in enumerate(mediciones, start=1):
        g = calcular_g(longitud, periodo)
        print(f"{i:<5} {longitud:<12.4f} {periodo:<12.4f} {g:<14.4f}")
    print("-" * 52)


def calcular_g_promedio():
    """Opción 3: Calcula media, desviación estándar muestral e incertidumbre."""
    if len(mediciones) < 2:
        print("Se requieren al menos 2 mediciones para calcular el promedio y la incertidumbre.")
        return

    valores_g = obtener_lista_g()
    n = len(valores_g)
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)
    incertidumbre = desviacion / math.sqrt(n)

    print(f"\nNumero de mediciones: {n}")
    print(f"g promedio: {media:.4f} m/s^2")
    print(f"Desviacion estandar: {desviacion:.4f} m/s^2")
    print(f"Incertidumbre estandar: {incertidumbre:.4f} m/s^2")
    print(f"Resultado: g = {media:.4f} +/- {incertidumbre:.4f} m/s^2")


def ajuste_lineal():
    """Opción 4: Regresión lineal por mínimos cuadrados para T^2 = mL + b."""
    if len(mediciones) < 2:
        print("Se requieren al menos 2 mediciones para realizar el ajuste lineal.")
        return

    valores_l = [longitud for longitud, _ in mediciones]
    valores_t2 = [periodo ** 2 for _, periodo in mediciones]

    l_prom = statistics.mean(valores_l)
    t2_prom = statistics.mean(valores_t2)

    numerador = sum((l - l_prom) * (t2 - t2_prom) for l, t2 in zip(valores_l, valores_t2))
    denominador = sum((l - l_prom) ** 2 for l in valores_l)

    if abs(denominador) < 1e-12:
        print("No se puede realizar el ajuste lineal porque todas las longitudes L son iguales.")
        return

    pendiente = numerador / denominador
    intercepto = t2_prom - pendiente * l_prom

    signo = "+" if intercepto >= 0 else "-"
    print(f"\nEcuacion ajustada: T^2 = {pendiente:.4f} * L {signo} {abs(intercepto):.4f}")

    if abs(pendiente) < 1e-12:
        print("La pendiente es practicamente cero; no se puede estimar g.")
        return

    # De T^2 = (4*pi^2 / g) * L se despeja g = 4*pi^2 / m
    g_ajuste = (4 * (math.pi ** 2)) / pendiente
    print(f"Valor estimado de g (por ajuste): {g_ajuste:.4f} m/s^2")


def detectar_outliers():
    """Opción 5: Detecta mediciones con |z| > 2."""
    if len(mediciones) < 3:
        print("Se requieren al menos 3 mediciones para detectar posibles outliers.")
        return

    valores_g = obtener_lista_g()
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)

    if abs(desviacion) < 1e-12:
        print("No hay outliers: todos los valores de g son prácticamente iguales.")
        return

    outliers = []
    for i, ((longitud, periodo), g) in enumerate(zip(mediciones, valores_g), start=1):
        z = (g - media) / desviacion
        if abs(z) > 2:
            outliers.append((i, longitud, periodo, g, z))

    if not outliers:
        print("No se detectaron posibles outliers (ninguna medición tiene |z| > 2).")
        return

    print("\nPosibles outliers detectados (|z| > 2):")
    print("-" * 64)
    print(f"{'No.':<5} {'L (m)':<12} {'T (s)':<12} {'g (m/s^2)':<14} {'z':<10}")
    print("-" * 64)
    for num, longitud, periodo, g, z in outliers:
        print(f"{num:<5} {longitud:<12.4f} {periodo:<12.4f} {g:<14.4f} {z:<10.4f}")
    print("-" * 64)


def guardar_csv():
    """Opción 6: Guarda las mediciones en datos_pendulo.csv."""
    if not mediciones:
        print("No hay mediciones para guardar.")
        return

    try:
        # newline="" evita filas en blanco adicionales en Windows
        with open(ARCHIVO_CSV, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["L_m", "T_s"])
            for longitud, periodo in mediciones:
                escritor.writerow([longitud, periodo])
        print(f"Se guardaron {len(mediciones)} mediciones en '{ARCHIVO_CSV}'.")
    except OSError as error:
        print(f"Error al guardar el archivo CSV: {error}")


def cargar_csv():
    """Opción 7: Carga y valida mediciones desde datos_pendulo.csv."""
    # Lista temporal para no perder los datos actuales si el archivo tiene errores
    nuevas_mediciones = []

    try:
        with open(ARCHIVO_CSV, mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            encabezado = next(lector, None)

            if encabezado != ["L_m", "T_s"]:
                print("Error: el archivo CSV no tiene los encabezados esperados ('L_m', 'T_s').")
                return

            for num_fila, fila in enumerate(lector, start=2):
                if len(fila) != 2:
                    print(f"Error en la fila {num_fila}: formato de columnas inválido.")
                    return
                longitud = float(fila[0])
                periodo = float(fila[1])
                if longitud <= 0 or periodo <= 0:
                    print(f"Error en la fila {num_fila}: L y T deben ser números positivos.")
                    return
                nuevas_mediciones.append((longitud, periodo))

        mediciones.clear()
        mediciones.extend(nuevas_mediciones)
        print(f"Se cargaron {len(mediciones)} mediciones desde '{ARCHIVO_CSV}'.")

    except FileNotFoundError:
        print(f"Error: el archivo '{ARCHIVO_CSV}' no existe.")
    except ValueError:
        print("Error: el archivo CSV contiene datos no numéricos o inválidos.")
    except OSError as error:
        print(f"Error al leer el archivo CSV: {error}")


# --- Menú principal ---
def mostrar_menu():
    """Imprime el menú en consola."""
    print("\n===== LABORATORIO VIRTUAL DEL PENDULO =====")
    print("1. Agregar medicion")
    print("2. Mostrar tabla de datos")
    print("3. Calcular g promedio e incertidumbre")
    print("4. Ajuste lineal T^2 vs L")
    print("5. Detectar posibles outliers")
    print("6. Guardar datos en CSV")
    print("7. Cargar datos desde CSV")
    print("8. Salir")


def main():
    """Ciclo principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            agregar_medicion()
        elif opcion == "2":
            mostrar_tabla()
        elif opcion == "3":
            calcular_g_promedio()
        elif opcion == "4":
            ajuste_lineal()
        elif opcion == "5":
            detectar_outliers()
        elif opcion == "6":
            guardar_csv()
        elif opcion == "7":
            cargar_csv()
        elif opcion == "8":
            print("Saliendo del laboratorio virtual...")
            break
        else:
            print("Opción no válida. Elige un número del 1 al 8.")


if __name__ == "__main__":
    main()
#Listo, profe, creo que ya, el codigo deberia funcionar bien, segun yo cumpli lo que usted pidio.