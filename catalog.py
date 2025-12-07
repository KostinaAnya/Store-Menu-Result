from product import Product
import json
from tkinter import messagebox

# Класс каталога товаров
class Catalog:
    # Инициализация каталога товаров по данным из указнного файла
    def __init__(self, filename: str) -> None:
        self.products = []
        self.filename = filename
        self.load_products()
    
    # Загрузка товаров из файлда
    def load_products(self) -> None:
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item in data:
                    self.products.append(Product(**item))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить товары: {str(e)}")
    
    # Функция возвращения списка уникальных категорий товаров
    def get_categories(self) -> list:
        categories_dict = {}
        for product in self.products:
            categories_dict[product.category] = True
        return list(categories_dict.keys())
    
    # Функция возвращения всех товаров заданной категории
    def get_products_by_category(self, category: str) -> list:
        return [product for product in self.products if product.category == category]
