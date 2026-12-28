class ProductError(Exception):
    pass

class StockError(Exception):
    pass

class Product:
    def __init__(self, name, price, quantity, ptype):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.type = ptype

    def to_dict(self):
        return self.__dict__
