# Класс товара (продукта) с его основными характеристиками
class Product:
    # Инициализация товара по заданным параметрам
    def __init__(self, id: int, name: str, price: float, category: str, description: str, picture: str) -> None: 
        self.id = id
        self.name = name
        self.price = price
        self.category = category
        self.description = description
        self.picture = picture

