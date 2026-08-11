from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    stock: int

    def available(self):
        return self.stock > 0

product = Product("Developer Keyboard", 89.99, 12)

print(product.available())
