import pygame
import settings

class Button:
    """Универсальный класс для интерактивных кнопок."""
    def __init__(self, x, y, width, height, text, color, text_color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.base_color = color
        self.text_color = text_color
        self.font = pygame.font.SysFont("arial", 20, bold=True)

    def draw(self, screen, text_offset_x=0):
        # Эффект подсветки при наведении курсора мыши
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            draw_color = tuple(min(255, c + 35) for c in self.base_color)
        else:
            draw_color = self.base_color

        # Отрисовка самой кнопки и ее рамки
        pygame.draw.rect(screen, draw_color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2, border_radius=10)

        # Отрисовка текста по центру кнопки
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=(self.rect.centerx + text_offset_x, self.rect.centery))
        screen.blit(text_surf, text_rect)

    def is_clicked(self, event):
        """Возвращает True, если по кнопке нажали левой кнопкой мыши."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False

class GameUI:
    def draw_treats_plate(self, screen, treats_count):
        """Рисует тарелку на прилавке и столько печенек, сколько осталось."""
        # Тарелка (всегда на столе, чтобы игрок видел, куда докупать)
        pygame.draw.ellipse(screen, (160, 160, 175), (438, 386, 52, 16))
        pygame.draw.ellipse(screen, (225, 225, 238), (440, 384, 48, 14))

        # Координаты до 5 печенек горкой на тарелке
        cookie_positions = [
            (453, 387),
            (465, 387),
            (476, 387),
            (459, 381),
            (470, 381),
        ]
        for i in range(min(treats_count, len(cookie_positions))):
            cx, cy = cookie_positions[i]
            pygame.draw.circle(screen, (110, 60, 25), (cx, cy), 6)   # Тёмный контур
            pygame.draw.circle(screen, (195, 130, 65), (cx, cy), 5)  # Само печенье
            pygame.draw.circle(screen, (90, 45, 20), (cx - 2, cy - 1), 1)  # Шоколадная крошка
            pygame.draw.circle(screen, (90, 45, 20), (cx + 2, cy + 1), 1)

        # Маленький счётчик над тарелкой, если печенье есть
        if treats_count > 0:
            cnt_txt = self.font_medium.render(f"x{treats_count}", True, (255, 235, 170))
            screen.blit(cnt_txt, (454, 355))
            
    """Главный класс интерфейса игры 'Лавка зелий'."""
    def __init__(self, screen_width=800, screen_height=600):
        self.width = screen_width
        self.height = screen_height
        self.font_large = pygame.font.SysFont("arial", 28, bold=True)
        self.font_medium = pygame.font.SysFont("arial", 20)

        # Зона клика по тарелке с печеньем на прилавке
        self.rect_treats = pygame.Rect(435, 370, 58, 32)

        # Кнопки трех базовых ингредиентов (снизу слева)
        self.btn_red = Button(50, 480, 120, 60, "Красный", (200, 45, 45))
        self.btn_blue = Button(180, 480, 120, 60, "Синий", (45, 90, 200))
        self.btn_yellow = Button(310, 480, 120, 60, "Желтый", (210, 180, 30), (20, 20, 20))

        # Кнопки действий с котлом (снизу справа)
        self.btn_stir = Button(480, 480, 140, 60, "Остудить", (70, 160, 180))
        self.btn_serve = Button(630, 480, 140, 60, "Отдать", (50, 170, 70))
        self.btn_clear = Button(630, 410, 140, 50, "Вылить", (110, 110, 110))

        # Список всех кнопок для удобной отрисовки в цикле
        self.buttons = [
            self.btn_red, self.btn_blue, self.btn_yellow,
            self.btn_stir, self.btn_serve, self.btn_clear
        ]
        # Загрузка графики из папки assets
        self.bg_shop = pygame.transform.scale(
            pygame.image.load("assets/shop.png").convert(), (screen_width, screen_height)
        )
        self.img_cauldron = pygame.transform.scale(
            pygame.image.load("assets/cauldron.png").convert_alpha(), (220, 200)
        )
        self.img_liquid = pygame.transform.scale(
            pygame.image.load("assets/liquid.png").convert_alpha(), (220, 200)
        )

        # Колбы для кнопок ингредиентов
        self.flasks = {
            "red": pygame.transform.scale(pygame.image.load("assets/flask_red.png").convert_alpha(), (26, 26)),
            "blue": pygame.transform.scale(pygame.image.load("assets/flask_blue.png").convert_alpha(), (26, 26)),
            "yellow": pygame.transform.scale(pygame.image.load("assets/flask_yellow.png").convert_alpha(), (26, 26)),
        }
        # Колбы для полки (размер 36x36 — точно как старые цветные квадраты)
        self.shelf_flasks = {
            "red": pygame.transform.scale(pygame.image.load("assets/flask_red.png").convert_alpha(), (36, 36)),
            "blue": pygame.transform.scale(pygame.image.load("assets/flask_blue.png").convert_alpha(), (36, 36)),
            "yellow": pygame.transform.scale(pygame.image.load("assets/flask_yellow.png").convert_alpha(), (36, 36)),
        }
        
        # Картина на стену лавки
        self.wall_painting = pygame.transform.scale(
            pygame.image.load("assets/pixel-art-64x64_8.png").convert_alpha(), (115, 115)
        )


        # Спрайты посетителей разных цветов
        self.visitors = [
            pygame.transform.scale(pygame.image.load("assets/visitor_blue.png").convert_alpha(), (140, 180)),
            pygame.transform.scale(pygame.image.load("assets/visitor_green.png").convert_alpha(), (140, 180)),
            pygame.transform.scale(pygame.image.load("assets/visitor_red.png").convert_alpha(), (140, 180)),
            pygame.transform.scale(pygame.image.load("assets/visitor_yellow.png").convert_alpha(), (140, 180)),
        ]
        
        # Иконка паузы (песочные часы) в правом верхнем углу
        self.img_pause_icon = pygame.transform.scale(
            pygame.image.load("assets/hourglass_cursor-1.png").convert_alpha(), (46, 46)
        )
        self.rect_pause_icon = self.img_pause_icon.get_rect(topright=(screen_width - 18, 18))

        # Иконка книжки рецептов (слева от кнопки паузы)
        self.img_book_icon = pygame.transform.scale(
            pygame.image.load("assets/book_icon.png").convert_alpha(), (46, 46)
        )
        self.rect_book_icon = self.img_book_icon.get_rect(topright=(self.rect_pause_icon.left - 12, 18))

        # Загружаем нарисованные страницы (базовые и для сложного режима)
        self.book_size = (680, 445)
        self.base_book_pages = [
            pygame.transform.scale(pygame.image.load("assets/book_page_1.png").convert_alpha(), self.book_size),
            pygame.transform.scale(pygame.image.load("assets/book_page_2.png").convert_alpha(), self.book_size),
        ]
        self.hard_book_pages = [
            pygame.transform.scale(pygame.image.load("assets/book_hard_1.png").convert_alpha(), self.book_size),
        ]

        # Кнопки листания и закрытия книги
        self.btn_book_close = Button(screen_width // 2 - 70, 505, 140, 44, "Закрыть", (165, 55, 55))
        self.btn_book_prev = Button(120, 505, 95, 44, "< Назад", (110, 72, 42))
        self.btn_book_next = Button(screen_width - 215, 505, 95, 44, "Далее >", (110, 72, 42))
        self.book_page = 0
        
        # --- ГЛАВНОЕ МЕНЮ (старая хижина) ---
        self.menu_bg = pygame.transform.scale(
            pygame.image.load("assets/pixel_cabin_menu_bg.png").convert(),
            (screen_width, screen_height),
        )
        self.img_btn_start = pygame.image.load("assets/pixel_cabin_btn_start.png").convert_alpha()
        self.img_btn_exit = pygame.image.load("assets/pixel_cabin_btn_exit.png").convert_alpha()

        self.rect_start = self.img_btn_start.get_rect(center=(screen_width // 2, 285))
        self.rect_exit = self.img_btn_exit.get_rect(center=(screen_width // 2, 380))

        # --- МЕНЮ ПАУЗЫ ---
        self.pause_panel = pygame.image.load("assets/pixel_pause_panel.png").convert_alpha()
        self.img_btn_resume = pygame.image.load("assets/pixel_pause_btn_resume.png").convert_alpha()
        self.img_btn_restart = pygame.image.load("assets/pixel_pause_btn_restart.png").convert_alpha()
        self.img_btn_to_menu = pygame.image.load("assets/pixel_pause_btn_menu.png").convert_alpha()

        self.rect_panel = self.pause_panel.get_rect(center=(screen_width // 2, screen_height // 2))
        self.rect_resume = self.img_btn_resume.get_rect(center=(screen_width // 2, 221))
        self.rect_restart = self.img_btn_restart.get_rect(center=(screen_width // 2, 314))
        self.rect_to_menu = self.img_btn_to_menu.get_rect(center=(screen_width // 2, 407))

        # --- МАГАЗИН ---
        self.shop_bg = pygame.transform.scale(
            pygame.image.load("assets/potion_shop.png").convert(), (screen_width, screen_height)
        )

        # Загружаем все картины на стену в словарь по их id из settings.py
        self.paintings = {}
        for item in settings.SHOP_ITEMS:
            if item["type"] == "painting":
                img = pygame.image.load(item["file"]).convert_alpha()
                self.paintings[item["id"]] = pygame.transform.scale(img, (115, 115))

        # Расставляем кнопки главного меню так, чтобы между «Начать» и «Выход» встал «Магазин»
        btn_size = self.img_btn_start.get_size()
        self.img_btn_shop = pygame.transform.scale(
            pygame.image.load("assets/pixel_cabin_btn_shop-v2.png").convert_alpha(),
            btn_size
        )
        self.rect_start = self.img_btn_start.get_rect(center=(screen_width // 2, 245))
        self.rect_shop = self.img_btn_shop.get_rect(center=(screen_width // 2, 330))
        self.rect_exit = self.img_btn_exit.get_rect(center=(screen_width // 2, 415))
        
        # Кнопки управления внутри магазина
        self.btn_shop_prev = Button(170, 285, 60, 60, "<", (90, 60, 40))
        self.btn_shop_next = Button(570, 285, 60, 60, ">", (90, 60, 40))
        self.btn_shop_buy = Button(290, 405, 220, 55, "Купить", (50, 165, 70))
        self.btn_shop_back = Button(25, 25, 130, 48, "Назад", (175, 60, 60))
        self.shop_index = 0

    def handle_click(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect_pause_icon.collidepoint(event.pos):
                return "PAUSE"
            if self.rect_book_icon.collidepoint(event.pos):
                return "OPEN_BOOK"
                
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect_pause_icon.collidepoint(event.pos):
                return "PAUSE"
            if self.rect_treats.collidepoint(event.pos):
                return "GIVE_TREAT"
        """
        Проверяет нажатия на все кнопки и возвращает строковое название действия.
        Разработчик 1 будет использовать эти названия в main.py.
        """
        if self.btn_red.is_clicked(event):
            return "ADD_RED"
        if self.btn_blue.is_clicked(event):
            return "ADD_BLUE"
        if self.btn_yellow.is_clicked(event):
            return "ADD_YELLOW"
        if self.btn_stir.is_clicked(event):
            return "STIR"
        if self.btn_serve.is_clicked(event):
            return "SERVE"
        if self.btn_clear.is_clicked(event):
            return "CLEAR"
        return None

    def draw_heat_bar(self, screen, temperature, max_temp=100):
        """Отрисовка шкалы перегрева котла."""
        bar_x, bar_y = 50, 150
        bar_width, bar_height = 30, 250

        # Фон шкалы и рамка
        pygame.draw.rect(screen, (50, 50, 60), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 2)

        # Вычисление высоты заполнения
        fill_ratio = max(0, min(1, temperature / max_temp))
        fill_height = int(bar_height * fill_ratio)

        # Цвет шкалы меняется от зеленого к красному по мере нагрева
        if fill_ratio < 0.5:
            bar_color = (50, 200, 80)
        elif fill_ratio < 0.8:
            bar_color = (230, 180, 30)
        else:
            bar_color = (220, 40, 40)

        # Отрисовка заполнения снизу вверх
        fill_y = bar_y + (bar_height - fill_height)
        pygame.draw.rect(screen, bar_color, (bar_x + 2, fill_y, bar_width - 4, fill_height))

        # Подпись над шкалой
        label = self.font_medium.render("Жар", True, (255, 255, 255))
        screen.blit(label, (bar_x - 3, bar_y - 30))

    def draw_order_card(self, screen, order_name, target_color, time_left):
        """Отрисовка окна заказа посетителя (сверху по центру)."""
        card_rect = pygame.Rect(250, 20, 340, 90)
        pygame.draw.rect(screen, (45, 45, 65), card_rect, border_radius=12)
        pygame.draw.rect(screen, (200, 200, 220), card_rect, 2, border_radius=12)

        # Образец цвета нужного зелья (кружок в карточке)
        pygame.draw.circle(screen, target_color, (295, 65), 25)
        pygame.draw.circle(screen, (255, 255, 255), (295, 65), 25, 2)

        # Текст заказа и таймер ожидания
        order_font = pygame.font.SysFont("arial", 18, bold=True)
        title_surf = order_font.render(f"Заказ: {order_name}", True, (255, 255, 255))
        timer_surf = self.font_medium.render(f"Осталось: {int(time_left)} сек", True, (255, 200, 100))

        screen.blit(title_surf, (335, 35))
        screen.blit(timer_surf, (335, 65))

    def draw_hud(self, screen, score, temperature, order_data=None):
        """Главная функция отрисовки всего интерфейса за один вызов."""
        # 1. Отрисовка всех кнопок и иконок колб
        self.btn_red.draw(screen, text_offset_x=11)
        self.btn_blue.draw(screen, text_offset_x=11)
        self.btn_yellow.draw(screen, text_offset_x=11)
        self.btn_stir.draw(screen)
        self.btn_serve.draw(screen)
        self.btn_clear.draw(screen)
        screen.blit(self.flasks["red"], (self.btn_red.rect.x + 4, self.btn_red.rect.y + 4))
        screen.blit(self.flasks["blue"], (self.btn_blue.rect.x + 4, self.btn_blue.rect.y + 4))
        screen.blit(self.flasks["yellow"], (self.btn_yellow.rect.x + 4, self.btn_yellow.rect.y + 4))

        # 2. Отрисовка счета (сверху слева)
        score_surf = self.font_large.render(f"Монеты: {score}", True, (255, 215, 0))
        screen.blit(score_surf, (30, 30))

        screen.blit(self.img_pause_icon, self.rect_pause_icon)

        screen.blit(self.img_book_icon, self.rect_book_icon)

        # 3. Отрисовка шкалы температуры
        self.draw_heat_bar(screen, temperature)

        # 4. Отрисовка карточки заказа (если посетитель пришел)
        if order_data:
            self.draw_order_card(
                screen,
                order_data["name"],
                order_data["color"],
                order_data["time_left"]
            )
    def handle_menu_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect_start.collidepoint(event.pos):
                return "START"
            if self.rect_shop.collidepoint(event.pos):
                return "SHOP"
            if self.rect_exit.collidepoint(event.pos):
                return "EXIT"
        return None

    def draw_menu(self, screen):
        screen.blit(self.menu_bg, (0, 0))
        screen.blit(self.img_btn_start, self.rect_start)
        screen.blit(self.img_btn_shop, self.rect_shop)
        screen.blit(self.img_btn_exit, self.rect_exit)

    def handle_pause_click(self, event):
        """Проверяет клики в меню паузы."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect_resume.collidepoint(event.pos):
                return "RESUME"
            if self.rect_restart.collidepoint(event.pos):
                return "RESTART"
            if self.rect_to_menu.collidepoint(event.pos):
                return "MENU"
        return None

    def draw_pause(self, screen):
        """Отрисовка меню паузы поверх затемнённого экрана игры."""
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((15, 8, 4, 155))
        screen.blit(overlay, (0, 0))

        screen.blit(self.pause_panel, self.rect_panel)
        screen.blit(self.img_btn_resume, self.rect_resume)
        screen.blit(self.img_btn_restart, self.rect_restart)
        screen.blit(self.img_btn_to_menu, self.rect_to_menu)

    def handle_shop_click(self, event):
        """Обрабатывает нажатия кнопок в магазине."""
        if self.btn_shop_back.is_clicked(event):
            return "BACK"
        if self.btn_shop_prev.is_clicked(event):
            self.shop_index = (self.shop_index - 1) % len(settings.SHOP_ITEMS)
        if self.btn_shop_next.is_clicked(event):
            self.shop_index = (self.shop_index + 1) % len(settings.SHOP_ITEMS)
        if self.btn_shop_buy.is_clicked(event):
            return "BUY"
        return None

    def draw_shop(self, screen, save_data):
        """Отрисовывает витрину магазина с товарами."""
        screen.blit(self.shop_bg, (0, 0))
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((20, 12, 8, 125))
        screen.blit(overlay, (0, 0))

        self.btn_shop_back.draw(screen)
        self.btn_shop_prev.draw(screen)
        self.btn_shop_next.draw(screen)

        # Баланс монет в правом верхнем углу
        coins_box = pygame.Rect(580, 25, 195, 48)
        pygame.draw.rect(screen, (45, 30, 20), coins_box, border_radius=10)
        pygame.draw.rect(screen, (210, 175, 110), coins_box, 2, border_radius=10)
        coins_txt = self.font_medium.render(f"Монеты: {save_data['coins']}", True, (255, 215, 80))
        screen.blit(coins_txt, coins_txt.get_rect(center=coins_box.center))

        # Центральная карточка товара
        card = pygame.Rect(245, 145, 310, 240)
        pygame.draw.rect(screen, (45, 30, 20), card, border_radius=14)
        pygame.draw.rect(screen, (210, 175, 110), card, 3, border_radius=14)

        item = settings.SHOP_ITEMS[self.shop_index]
        name_txt = self.font_medium.render(item["name"], True, (255, 240, 200))
        screen.blit(name_txt, name_txt.get_rect(center=(400, 180)))

        # Превью текущего товара по центру карточки
        if item["type"] == "painting":
            preview = pygame.transform.scale(self.paintings[item["id"]], (110, 110))
            screen.blit(preview, preview.get_rect(center=(400, 265)))
        elif item["type"] == "cauldron":
            c_preview = pygame.transform.scale(self.img_cauldron, (120, 110))
            if item["color"]:
                c_preview.fill(item["color"], special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(c_preview, c_preview.get_rect(center=(400, 265)))
        else:
            # Внутри draw_shop в блоке else (описание товара):
            if item["id"] == "treats":
                count = save_data.get("treats_count", 0)
                desc = f"+10 сек гостю (В тарелке: {count}/5)"
            else:
                desc = "Новые зелья и x2 монет!"
            desc_txt = self.font_medium.render(desc, True, (180, 230, 180))
            screen.blit(desc_txt, desc_txt.get_rect(center=(400, 265)))

        # Определяем надпись и цвет кнопки покупки
        is_unlocked = item["id"] in save_data["unlocked"]
        is_equipped = (
            save_data["equipped_cauldron"] == item["id"]
            or save_data["equipped_painting"] == item["id"]
            or (item["id"] == "hard_mode" and save_data["hard_mode"])
        )

        if item["id"] == "treats":
            count = save_data.get("treats_count", 0)
            if count >= 5:
                self.btn_shop_buy.text = "Максимум (5/5)"
                self.btn_shop_buy.base_color = (90, 90, 100)
            else:
                self.btn_shop_buy.text = f"Купить ({item['price']})"
                self.btn_shop_buy.base_color = (50, 165, 70) if save_data["coins"] >= item["price"] else (130, 55, 55)
        elif is_equipped:
            self.btn_shop_buy.text = "Выбрано"
            self.btn_shop_buy.base_color = (90, 90, 100)
        elif is_unlocked:
            self.btn_shop_buy.text = "Выбрать"
            self.btn_shop_buy.base_color = (60, 140, 190)
        else:
            self.btn_shop_buy.text = f"Купить ({item['price']})"
            self.btn_shop_buy.base_color = (50, 165, 70) if save_data["coins"] >= item["price"] else (130, 55, 55)

        self.btn_shop_buy.draw(screen)
        
    def _get_active_book_pages(self, has_hard_mode):
        """Собирает список доступных страниц (базовые + сложные, если куплены)."""
        pages = list(self.base_book_pages)
        if has_hard_mode:
            pages.extend(self.hard_book_pages)
        return pages

    def handle_book_click(self, event, has_hard_mode=False):
        """Обрабатывает клики внутри открытой книги рецептов."""
        if self.btn_book_close.is_clicked(event):
            return "CLOSE_BOOK"

        pages = self._get_active_book_pages(has_hard_mode)
        if self.btn_book_prev.is_clicked(event) and self.book_page > 0:
            self.book_page -= 1
        if self.btn_book_next.is_clicked(event) and self.book_page < len(pages) - 1:
            self.book_page += 1
        return None

    def draw_recipe_book(self, screen, has_hard_mode=False):
        """Отрисовывает открытую страницу книги рецептов поверх экрана."""
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((15, 8, 4, 170))
        screen.blit(overlay, (0, 0))

        pages = self._get_active_book_pages(has_hard_mode)
        self.book_page = min(self.book_page, len(pages) - 1)
        screen.blit(pages[self.book_page], (60, 45))

        self.btn_book_close.draw(screen)
        if self.book_page > 0:
            self.btn_book_prev.draw(screen)
        if self.book_page < len(pages) - 1:
            self.btn_book_next.draw(screen)
