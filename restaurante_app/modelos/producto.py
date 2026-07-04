class Producto:
    
    def __init__(self, nombre: str, precio: float, disponibilidad: bool):
        self.nombre = nombre
        self.__precio = 0.0
        self.cambiar_precio(precio)
        self.disponibilidad = disponibilidad

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("\nError: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponibilidad else "No disponible"
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Estado: {estado}")