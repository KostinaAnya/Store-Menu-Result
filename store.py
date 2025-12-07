from catalog import Catalog
from cart import Cart
from favorite import Favorites
from tkinter import messagebox
from tkinter import *
from PIL import Image, ImageTk
import json

# Основной класс меню
class Menu:
    # Инициализация оконного приложения и компонентов
    def __init__(self, root) -> None:
        self.root = root
        self.root.title("Интернет-магазин")
        self.root.geometry("800x600")
        
        self.catalog = Catalog("products.json")
        self.cart = Cart()
        self.favorites = Favorites()
        
        self.create_main_menu()
    
    # Функция создания самого меню с кнопками
    def create_main_menu(self) -> None:
        self.clear_window()
        
        Label(self.root, text="Главное меню", font=("Arial", 16)).pack(pady=20)
        
        Button(self.root, text="Каталог товаров", command=self.show_catalog,
               width=20, height=2).pack(pady=10)
        Button(self.root, text="Корзина", command=self.show_cart,
               width=20, height=2).pack(pady=10)
        Button(self.root, text="Избранное", command=self.show_favorites,
               width=20, height=2).pack(pady=10)
        Button(self.root, text="Выход", command=self.root.quit,
               width=20, height=2).pack(pady=10)
    
    # Функция отображения каталога товаров с фильтрацией пао категориям
    def show_catalog(self, category=None) -> None:
        self.clear_window()
    
        Button(self.root, text="← Назад", command=self.create_main_menu).pack(anchor=NW, padx=10, pady=10)

        # Выбор категории
        categories = self.catalog.get_categories()
        self.selected_category = StringVar()

        # Если передана категория и она существует, используем ее
        if category and category in categories:
            self.selected_category.set(category)
        else:
            # Иначе используем первую категорию
            self.selected_category.set(categories[0])

        OptionMenu(self.root, self.selected_category, *categories, 
                  command=self.on_category_change).pack(pady=10)

        self.products_frame = Frame(self.root)
        self.products_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.current_page = 0
        self.products_per_page = 5

        self.display_products()
    
    # Функция обработки смены категории товаров
    def on_category_change(self, *args) -> None:
        self.current_page = 0
        self.display_products()
    
    # Отобрасжение товаров текущей категории
    def display_products(self) -> None:
        for widget in self.products_frame.winfo_children():
            widget.destroy()
        
        # Получение товаров выбранной категории
        products = self.catalog.get_products_by_category(self.selected_category.get())
        
        start_idx = self.current_page * self.products_per_page
        end_idx = start_idx + self.products_per_page
        page_products = products[start_idx:end_idx]
        
        # Отображение товаров
        for product in page_products:
            product_frame = Frame(self.products_frame, bd=1, relief=SOLID, padx=5, pady=5)
            product_frame.pack(fill=X, pady=5)
            
            # Загрузка изображения
            try:
                img = Image.open(product.picture)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = Label(product_frame, image=photo)
                img_label.image = photo
                img_label.pack(side=LEFT, padx=5)
            except Exception as e:
                Label(product_frame, text="Нет\nизобр.", width=6).pack(side=LEFT, padx=5)
            
            # Информация о товаре
            info_frame = Frame(product_frame)
            info_frame.pack(side=LEFT, fill=BOTH, expand=True)
            
            Label(info_frame, text=product.name, font=("Arial", 10, "bold")).pack(anchor=W)
            Label(info_frame, text=f"Цена: {product.price:.2f} руб.").pack(anchor=W)
            
            # Звездочка избранного
            star_text = "★" if self.favorites.is_favorite(product.id) else "☆"
            star_btn = Button(product_frame, text=star_text, width=2,
                             command=lambda p=product: self.toggle_favorite(p))
            star_btn.pack(side=RIGHT, padx=5)
            
            # Кнопка подробного просмотра
            Button(product_frame, text="Подробнее", 
                  command=lambda p=product: self.show_product_details(p)).pack(side=RIGHT, padx=5)
        
        pagination_frame = Frame(self.products_frame)
        pagination_frame.pack(pady=10)
        
        if self.current_page > 0:
            Button(pagination_frame, text="← Назад", 
                  command=self.prev_page).pack(side=LEFT, padx=5)
        
        if end_idx < len(products):
            Button(pagination_frame, text="Вперед →", 
                  command=self.next_page).pack(side=LEFT, padx=5)
        
        Label(pagination_frame, 
              text=f"Страница {self.current_page + 1}/{(len(products)-1)//self.products_per_page + 1}").pack(side=LEFT, padx=10)
    
    # Функция перехода на предыдущую страницу
    def prev_page(self):
        self.current_page -= 1
        self.display_products()
    
    # Функция перехода на следующую страницу
    def next_page(self):
        self.current_page += 1
        self.display_products()
    
    # Функция показывает детальную информацию о товаре
    def show_product_details(self, product):
        self.clear_window()
    
        current_category = self.selected_category.get() if hasattr(self, 'selected_category') else None
    
        Button(self.root, text="← Назад", 
          command=lambda cat=current_category: self.show_catalog(cat)).pack(anchor=NW, padx=10, pady=10)

        # Основная информация
        main_frame = Frame(self.root)
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # Изображение
        try:
            img = Image.open(product.picture)
            img = img.resize((200, 200), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            img_label = Label(main_frame, image=photo)
            img_label.image = photo
            img_label.pack(pady=10)
        except:
            Label(main_frame, text="Изображение недоступно").pack(pady=10)

        Label(main_frame, text=product.name, font=("Arial", 14, "bold")).pack(pady=5)
        Label(main_frame, text=f"Цена: {product.price:.2f} руб.", font=("Arial", 12)).pack(pady=5)
        Label(main_frame, text=f"Категория: {product.category}").pack(pady=5)

        # Описание
        desc_frame = Frame(main_frame)
        desc_frame.pack(fill=X, pady=10)
        Label(desc_frame, text="Описание:", font=("Arial", 10, "bold")).pack(anchor=W)
        Label(desc_frame, text=product.description, wraplength=400, justify=LEFT).pack(anchor=W)

        # Кнопки действий
        action_frame = Frame(main_frame)
        action_frame.pack(pady=20)

        Button(action_frame, text="Добавить в корзину", 
              command=lambda: self.add_to_cart(product)).pack(side=LEFT, padx=5)

        # Создаем кнопку для избранного
        star_text = "Удалить из избранного" if self.favorites.is_favorite(product.id) else "Добавить в избранное"
        fav_button = Button(action_frame, text=star_text)
        fav_button.config(command=lambda p=product, b=fav_button: self.toggle_favorite_in_details(p, b))
        fav_button.pack(side=LEFT, padx=5)
    
    # Функция добавления товара в корзину
    def add_to_cart(self, product):
        self.cart.add_item(product.id)
        messagebox.showinfo("Успех", f"{product.name} добавлен в корзину!")
    
    # Функция добавления/удаления товара из избранного
    def toggle_favorite(self, product):
        if self.favorites.is_favorite(product.id):
            self.favorites.remove_item(product.id)
        else:
            self.favorites.add_item(product.id)

        if hasattr(self, 'products_frame'):
            try:
                self.products_frame.winfo_exists()
                self.display_products()
            except:
                pass
    
    # Функция для переключения избранного

    def toggle_favorite_in_details(self, product, button):
        if self.favorites.is_favorite(product.id):
            self.favorites.remove_item(product.id)
            button.config(text="Добавить в избранное")
        else:
            self.favorites.add_item(product.id)
            button.config(text="Удалить из избранного")

    # Функция отображения товаров в корзине
    def show_cart(self) -> None:
        self.clear_window()
        
        Button(self.root, text="← Назад", command=self.create_main_menu).pack(anchor=NW, padx=10, pady=10)
        
        if not self.cart.items:
            Label(self.root, text="Корзина пуста", font=("Arial", 14)).pack(pady=50)
            return
        
        cart_frame = Frame(self.root)
        cart_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        total_price = 0
        
        for product_id, quantity in self.cart.items.items():
            product = next((p for p in self.catalog.products if p.id == product_id), None)
            if not product:
                continue
                
            item_frame = Frame(cart_frame, bd=1, relief=SOLID, padx=5, pady=5)
            item_frame.pack(fill=X, pady=5)
            
            # Изображение
            try:
                img = Image.open(product.picture)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = Label(item_frame, image=photo)
                img_label.image = photo
                img_label.pack(side=LEFT, padx=5)
            except:
                Label(item_frame, text="Нет\nизобр.", width=6).pack(side=LEFT, padx=5)
            
            # Информация
            info_frame = Frame(item_frame)
            info_frame.pack(side=LEFT, fill=BOTH, expand=True)
            
            Label(info_frame, text=product.name, font=("Arial", 10, "bold")).pack(anchor=W)
            Label(info_frame, text=f"Цена: {product.price:.2f} руб.").pack(anchor=W)
            
            # Управление количеством
            quantity_frame = Frame(item_frame)
            quantity_frame.pack(side=RIGHT, padx=5)
            
            Button(quantity_frame, text="-", width=2,
                  command=lambda pid=product_id: self.update_cart_quantity(pid, -1)).pack(side=LEFT)
            Label(quantity_frame, text=str(quantity), width=3).pack(side=LEFT)
            Button(quantity_frame, text="+", width=2,
                  command=lambda pid=product_id: self.update_cart_quantity(pid, 1)).pack(side=LEFT)
            
            Button(item_frame, text="Удалить", 
                  command=lambda pid=product_id: self.remove_from_cart(pid)).pack(side=RIGHT, padx=5)
            
            total_price += product.price * quantity
        
        # Общая стоимость
        total_frame = Frame(cart_frame)
        total_frame.pack(fill=X, pady=10)
        Label(total_frame, text=f"Общая стоимость: {total_price:.2f} руб.", 
              font=("Arial", 12, "bold")).pack(side=LEFT)
        
        Button(total_frame, text="Оформить заказ", 
              command=self.checkout).pack(side=RIGHT, padx=5)
    
    # Функция изменения количество товаров в корзине
    def update_cart_quantity(self, product_id, delta) -> None:
        if delta > 0:
            self.cart.add_item(product_id)
        else:
            self.cart.remove_item(product_id)
        self.show_cart()
    
    # Функция удаления товаров из корзины
    def remove_from_cart(self, product_id) -> None:
        self.cart.items.pop(product_id, None)
        self.show_cart()
    
    # Функция оформления заказа
    def checkout(self) -> None:
        try:
            receipt_data = {
                "items": [],
                "total": self.cart.get_total_price(self.catalog)
            }
            
            for product_id, quantity in self.cart.items.items():
                product = next((p for p in self.catalog.products if p.id == product_id), None)
                if product:
                    receipt_data["items"].append({
                        "name": product.name,
                        "price": product.price,
                        "quantity": quantity,
                        "subtotal": product.price * quantity
                    })
            
            with open("чек_заказа.json", "w", encoding="utf-8") as f:
                json.dump(receipt_data, f, ensure_ascii=False, indent=2)
            
            self.cart.clear()
            messagebox.showinfo("Успех", "Заказ оформлен! Чек сохранен в файл 'чек_заказа.json'")
            self.create_main_menu()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось оформить заказ: {str(e)}")
    
    # Функция отображения списка избранных товасров
    def show_favorites(self) -> None:
        self.clear_window()
        
        Button(self.root, text="← Назад", command=self.create_main_menu).pack(anchor=NW, padx=10, pady=10)
        
        if not self.favorites.items:
            Label(self.root, text="В избранном пока ничего нет", font=("Arial", 14)).pack(pady=50)
            return
        
        fav_frame = Frame(self.root)
        fav_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        for product_id in self.favorites.items:
            product = next((p for p in self.catalog.products if p.id == product_id), None)
            if not product:
                continue
                
            product_frame = Frame(fav_frame, bd=1, relief=SOLID, padx=5, pady=5)
            product_frame.pack(fill=X, pady=5)
            
            # Изображение
            try:
                img = Image.open(product.picture)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = Label(product_frame, image=photo)
                img_label.image = photo
                img_label.pack(side=LEFT, padx=5)
            except:
                Label(product_frame, text="Нет\nизобр.", width=6).pack(side=LEFT, padx=5)
            
            # Информация
            info_frame = Frame(product_frame)
            info_frame.pack(side=LEFT, fill=BOTH, expand=True)
            
            Label(info_frame, text=product.name, font=("Arial", 10, "bold")).pack(anchor=W)
            Label(info_frame, text=f"Цена: {product.price:.2f} руб.").pack(anchor=W)
            
            # Кнопки действий
            action_frame = Frame(product_frame)
            action_frame.pack(side=RIGHT, padx=5)
            
            Button(action_frame, text="Удалить", 
                  command=lambda pid=product_id: self.remove_from_favorites(pid)).pack(side=LEFT, padx=2)
            Button(action_frame, text="В корзину", 
                  command=lambda p=product: self.add_to_cart(p)).pack(side=LEFT, padx=2)
    
    # Функция удаления товара из списка избранных
    def remove_from_favorites(self, product_id) -> None:
        self.favorites.remove_item(product_id)
        self.show_favorites()
    
    # Функция очищения виджетов с основного окна
    def clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()