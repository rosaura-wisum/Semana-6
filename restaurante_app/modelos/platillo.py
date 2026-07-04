from modelos.producto import Producto

class Platillo(Producto):
  
    def __init__(self, nombre: str, precio: float, disponibilidad: bool, tiempo_preparacion: int):
        super().__init__(nombre, precio, disponibilidad)
        self.tiempo_preparacion = tiempo_preparacion # en minutos

    def mostrar_informacion(self):
        print("\n--- PLATILLO ---")
        super().mostrar_informacion()
        print(f"Tiempo de preparación: {self.tiempo_preparacion} min")