class TresEnRaya:
    def _init_(self):
        # Creamos la matriz 3x3 llena de espacios vacíos
        self.tablero = [[" " for _ in range(3)] for _ in range(3)]

    def mostrar_tablero(self):
        for fila in self.tablero:
            print("|".join(fila))
            print("-" * 5)

# Prueba rápida
juego = TresEnRaya()
juego.mostrar_tablero()