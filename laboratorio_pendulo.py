#Hola, soy Gian Karlo Manrique con mi codigo que se me olvido subirlo bien, asi que ahora aqui esta, esta es la vercion MK1.
import math

# Lista global donde se almacenan las mediciones como tuplas (L, T)
mediciones = []


def pedir_positivo(mensaje):
    """Solicita un número real positivo al usuario y valida la entrada."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("Error: el valor debe ser un número positivo mayor que cero.")
        except ValueError:
            print("Error: entrada inválida. Debes ingresar un número.")


def calcular_g(longitud, periodo):
    """Calcula la aceleración de la gravedad g = 4 * pi^2 * L / T^2."""
    return (4 * (math.pi ** 2) * longitud) / (periodo ** 2)


def agregar_medicion():
    """Opción 1: Solicita L y T, valida y guarda la tupla (L, T) en mediciones."""
    longitud = pedir_positivo("Longitud L (m): ")
    periodo = pedir_positivo("Periodo T (s): ")
    mediciones.append((longitud, periodo))
    print("Medición agregada correctamente.")


def mostrar_tabla():
    """Opción 2: Muestra la tabla de mediciones y el valor de g calculado."""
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
    """Opción 3: Pendiente de implementar en la versión final."""
    # TODO: Calcular media, desviación estándar muestral e incertidumbre
    print("Opción en desarrollo.")


def ajuste_lineal():
    """Opción 4: Pendiente de implementar en la versión final."""
    # TODO: Implementar regresión lineal T^2 = mL + b
    print("Opción en desarrollo.")


def detectar_outliers():
    """Opción 5: Pendiente de implementar en la versión final."""
    # TODO: Detectar mediciones con |z| > 2
    print("Opción en desarrollo.")


def guardar_csv():
    """Opción 6: Pendiente de implementar en la versión final."""
    # TODO: Guardar mediciones en datos_pendulo.csv
    print("Opción en desarrollo.")


def cargar_csv():
    """Opción 7: Pendiente de implementar en la versión final."""
    # TODO: Cargar mediciones desde datos_pendulo.csv
    print("Opción en desarrollo.")


def mostrar_menu():
    """Imprime el menú principal en consola."""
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
#Y pues ya, esta es la vercion MK1, vere que hago para mejorarla.