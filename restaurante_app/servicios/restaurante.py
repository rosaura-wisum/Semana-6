class Restaurante:
    
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"\nProducto '{producto.nombre}' registrado correctamente.")

    def mostrar_menu(self):
        if not self.productos:
            print("\nEl menú está vacío por el momento.")
            return
            
        print("\n================ MENÚ DEL RESTAURANTE ================")
        for prod in self.productos:
            # Polimorfismo en acción
            prod.mostrar_informacion()
        print("======================================================")