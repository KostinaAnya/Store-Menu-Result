from catalog import Catalog

# Класс корзина покупок
class Cart:
    # Инициализация пустой корзины
    def __init__(self) -> None:
        self.items = {}  # {product_id: quantity}
    
    # Добавление товаров в корзину
    def add_item(self, product_id: int, quantity=1) -> None:
        self.items[product_id] = self.items.get(product_id, 0) + quantity
    
    # Удаление товаров из корзины
    def remove_item(self, product_id: int, quantity=1) -> None:
        if product_id in self.items:
            self.items[product_id] -= quantity
            if self.items[product_id] <= 0:
                del self.items[product_id]
    
    # Вычислкние общей стоимости товаров в корзине
    def get_total_price(self, catalog: Catalog) -> float:
        total = 0
        for product_id, quantity in self.items.items():
            product = next((p for p in catalog.products if p.id == product_id), None)
            if product:
                total += product.price * quantity
        return total
    
    # Очистка корзины
    def clear(self) -> None:
        self.items = {}
