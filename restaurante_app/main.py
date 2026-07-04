from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def registrar_platillo(restaurante):
    print("\n--- Registrar Nuevo Platillo ---")
    nombre = input("Nombre del platillo: ")
    try:
        precio = float(input("Precio: "))
        tiempo = int(input("Tiempo de preparación (minutos): "))

        # Por defecto los creamos como disponibles
        nuevo_platillo = Platillo(nombre, precio, True, tiempo)
        restaurante.agregar_producto(nuevo_platillo)
    except ValueError:
        print("Error: Entrada no válida. Asegúrese de ingresar números correctos.")

def registrar_bebida(restaurante):
    print("\n--- Registrar Nueva Bebida ---")
    nombre = input("Nombre de la bebida: ")
    try:
        precio = float(input("Precio: "))
        volumen = int(input("Volumen (ml): "))
        nuevo_bebida = Bebida(nombre, precio, True, volumen)
        restaurante.agregar_producto(nuevo_bebida)
    except ValueError:
        print("Error: Entrada no válida. Asegúrese de ingresar números correctos.")

def main():
    mi_restaurante = Restaurante()
    
    # Insertamos unos productos iniciales como ejemplo predeterminado
    platillo1 = Platillo("Seco de Pollo", 4.50, True, 25)
    bebida1 = Bebida("Jugo de Guayaba", 1.50, True, 350)
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(bebida1)

    while True:
        print("\n--- SISTEMA DE GESTIÓN DE RESTAURANTE ---")
        print("1. Registrar Platillo")
        print("2. Registrar Bebida")
        print("3. Mostrar Menú Completo")
        print("4. Probar Validación de Precio Encapsulado")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_platillo(mi_restaurante)
            
        elif opcion == "2":
            registrar_bebida(mi_restaurante)
            
        elif opcion == "3":
            mi_restaurante.mostrar_menu()
            
        elif opcion == "4":
            print("\n--- Probando Validación (Intentando asignar precio de -5.00) ---")
            platillo_prueba = Platillo("Platillo Prueba", 5.00, True, 10)
            platillo_prueba.cambiar_precio(-5.00)
            
        elif opcion == "5":
            print("\nGracias por utilizar el sistema.")
            break
            
        else:
            print("\nOpción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()
    

   