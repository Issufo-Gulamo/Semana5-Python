# Autor: Issufo Gulamo

class Vehicle:
    """
    Classe base para representar um veículo.
    """
    def __init__(self, name):
        self.name = name

    def move(self):
        """
        Método que será sobrescrito pelas subclasses.
        """
        raise NotImplementedError("Subclasse deve implementar o método 'move'")

class Car(Vehicle):
    """
    Subclasse de Veículo que representa um carro.
    """
    def move(self):
        return "Dirigindo ??"

class Plane(Vehicle):
    """
    Subclasse de Veículo que representa um avião.
    """
    def move(self):
        return "Voando ??"

class Boat(Vehicle):
    """
    Subclasse de Veículo que representa um barco.
    """
    def move(self):
        return "Navegando ??"

# Função para demonstrar o polimorfismo
def perform_movement(vehicle):
    print(f"O {vehicle.name} está {vehicle.move()}")

# Exemplo de uso:
if __name__ == "__main__":
    my_car = Car("Ford Mustang")
    my_plane = Plane("Boeing 747")
    my_boat = Boat("Speedboat")

    perform_movement(my_car)
    perform_movement(my_plane)
    perform_movement(my_boat)