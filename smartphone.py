# Autor: Issufo Gulamo

class Smartphone:
    """
    Uma classe para representar um smartphone.
    """
    def __init__(self, brand, model, os):
        """
        Inicializa um novo objeto Smartphone.
        """
        self.brand = brand
        self.model = model
        self.os = os
        self.__is_on = False  # Atributo privado para encapsulamento

    def turn_on(self):
        """
        Liga o smartphone.
        """
        self.__is_on = True
        print(f"O {self.brand} {self.model} está ligado.")

    def turn_off(self):
        """
        Desliga o smartphone.
        """
        self.__is_on = False
        print(f"O {self.brand} {self.model} está desligado.")
    
    def get_status(self):
        """
        Retorna o estado atual de ligado/desligado do smartphone.
        """
        return "Ligado" if self.__is_on else "Desligado"

    def get_info(self):
        """
        Retorna as informações completas do smartphone.
        """
        return (f"Marca: {self.brand}, Modelo: {self.model}, SO: {self.os}, "
                f"Status: {self.get_status()}")

# Exemplo de uso:
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S21", "Android")
    print(phone1.get_info())
    phone1.turn_on()
    print(phone1.get_info())
    phone1.turn_off()
    print(phone1.get_info())