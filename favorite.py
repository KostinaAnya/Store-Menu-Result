# Класс списка избранных товаров
class Favorites:
    # Инициализация пустого списка избранных товаров
    def __init__(self) -> None:
        self.items = set()
    
    # Добавление товара в список избранных
    def add_item(self, product_id: int) -> None:
        self.items.add(product_id)
    
    # Удаление товара из списка избранных
    def remove_item(self, product_id: int) -> None:
        self.items.discard(product_id)
    
    # Проверка находится ли товар в списке избранных
    def is_favorite(self, product_id: int) -> bool:
        return product_id in self.items