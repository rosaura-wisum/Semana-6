from modelos.producto import Producto

class Bebida(Producto):
    
    def __init__(self, nombre: str, precio: float, disponibilidad: bool, volumen: int):
        super().__init__(nombre, precio, disponibilidad)
        self.volumen = volumen # en ml

    def mostrar_informacion(self):
        print("\n--- BEBIDA ---")
        super().mostrar_informacion()
        print(f"Volumen: {self.volumen} ml")