import random
import pygame
import sys
import settings
import save_manager
from cauldron import Cauldron
from customer import Customer
from ui import GameUI

pygame.init()
screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT), pygame.SCALED|pygame.RESIZABLE)
pygame.display.set_caption(settings.TITLE)
clock = pygame.time.Clock()

# Загружаем сохранение монет и покупок
save = save_manager.load_save()
score = save["coins"]

# Собираем активные рецепты (базовые + сложные, если куплены в магазине)
active_recipes = settings.RECIPES.copy()
if save["hard_mode"]:
    active_recipes.update(settings.HARD_RECIPES)

wait_time = settings.CUSTOMER_WAIT_TIME

cauldron = Cauldron()
customer = Customer(active_recipes, wait_time)
ui = GameUI(settings.WIDTH, settings.HEIGHT)
current_visitor = random.choice(ui.visitors)
game_over = False  # Флаг окончания игры при перегреве
font_over_large = pygame.font.SysFont("arial", 32, bold=True)
font_over_medium = pygame.font.SysFont("arial", 24, bold=True)
font_over_small = pygame.font.SysFont("arial", 18)
running = True
game_over = False
in_menu = True
in_shop = False
paused = False
book_open = False

def reset_game():
    global current_visitor, game_over, paused, book_open
    active_recipes = settings.RECIPES.copy()
    if save["hard_mode"]:
        active_recipes.update(settings.HARD_RECIPES)
    customer.recipes = active_recipes
    customer.max_patience = settings.CUSTOMER_WAIT_TIME

    cauldron.clear()
    cauldron.heat_multiplier = 1.0
    customer.generate_new_order()
    current_visitor = random.choice(ui.visitors)
    game_over = False
    paused = False
    book_open = False
    
while running:
    dt = clock.tick(settings.FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Главное меню
        if in_menu:
            menu_action = ui.handle_menu_click(event)
            if menu_action == "START":
                reset_game()
                in_menu = False
            elif menu_action == "SHOP":
                in_menu = False
                in_shop = True
            elif menu_action == "EXIT":
                running = False
            continue
            
        # Магазин
        if in_shop:
            shop_action = ui.handle_shop_click(event)
            if shop_action == "BACK":
                in_shop = False
                in_menu = True
            elif shop_action == "BUY":
                item = settings.SHOP_ITEMS[ui.shop_index]
                if item["id"] == "treats":
                    if save["treats_count"] < 5 and save["coins"] >= item["price"]:
                        save["coins"] -= item["price"]
                        score = save["coins"]
                        save["treats_count"] += 1
                        save_manager.save_data(save)
                elif item["id"] in save["unlocked"]:
                    if item["type"] == "cauldron":
                        save["equipped_cauldron"] = item["id"]
                    elif item["type"] == "painting":
                        save["equipped_painting"] = item["id"]
                    save_manager.save_data(save)
                elif save["coins"] >= item["price"]:
                    save["coins"] -= item["price"]
                    score = save["coins"]
                    save["unlocked"].append(item["id"])
                    if item["type"] == "cauldron":
                        save["equipped_cauldron"] = item["id"]
                    elif item["type"] == "painting":
                        save["equipped_painting"] = item["id"]
                    elif item["id"] == "hard_mode":
                        save["hard_mode"] = True
                    save_manager.save_data(save)
            continue
        # Включение/выключение паузы по клавише Esc
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not game_over:
            paused = not paused
            continue

        # Кнопки внутри меню паузы
        if paused:
            pause_action = ui.handle_pause_click(event)
            if pause_action == "RESUME":
                paused = False
            elif pause_action == "RESTART":
                reset_game()
            elif pause_action == "MENU":
                paused = False
                in_menu = True
            continue

        # Если открыта книга рецептов
        if book_open:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                book_open = False
                continue
            if ui.handle_book_click(event, save["hard_mode"]) == "CLOSE_BOOK":
                book_open = False
            continue

        # Если игра окончена — ждём нажатия Пробела или клика для рестарта
        if game_over:
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE) or (
                event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
            ):
                reset_game()
            continue

        # Обычное управление во время игры
        action = ui.handle_click(event)
        if action == "PAUSE":
            paused = True
        if action == "ADD_RED" and len(cauldron.ingredients) < 3:
            cauldron.add_ingredient("red")
        elif action == "ADD_BLUE" and len(cauldron.ingredients) < 3:
            cauldron.add_ingredient("blue")
        elif action == "ADD_YELLOW" and len(cauldron.ingredients) < 3:
            cauldron.add_ingredient("yellow")
        elif action == "STIR":
            cauldron.cool()
        elif action == "CLEAR":
            cauldron.clear()
        elif action == "GIVE_TREAT":
            if customer.is_active and save["treats_count"] > 0:
                save["treats_count"] -= 1
                customer.current_patience += 10
                save_manager.save_data(save)
        elif action == "SERVE":
            if customer.check_potion(cauldron.ingredients):
                reward = 20 if save["hard_mode"] else 10
                score += reward
                save["coins"] = score
                save_manager.save_data(save)

                customer.generate_new_order()
                current_visitor = random.choice(ui.visitors)
                cauldron.increase_difficulty()
                cauldron.reset_ingredients(15)
            else:
                cauldron.clear()
        elif action == "OPEN_BOOK":
            ui.book_page = 0
            book_open = True

    # Если открыто главное меню — рисуем только его
    if in_menu:
        ui.draw_menu(screen)
        pygame.display.flip()
        continue

    if in_shop:
        ui.draw_shop(screen, save)
        pygame.display.flip()
        continue

    # Обновляем таймеры, только пока нет паузы и проигрыша
    if not paused and not game_over and not book_open:
        cauldron.update(dt)

        if cauldron.temperature >= settings.MAX_TEMP:
            game_over = True  # Котёл перегрелся — игра окончена!

        if customer.update(dt):
            customer.generate_new_order()
            current_visitor = random.choice(ui.visitors)
    # Отрисовка фона лавки
    screen.blit(ui.bg_shop, (0, 0))

    # 1. Полностью закрашиваем все три старых цветных квадрата на полке цветом стены
    wall_color = ui.bg_shop.get_at((55, 90))
    pygame.draw.rect(screen, wall_color, (58, 56, 225, 58))

    # 2. Ставим увеличенные колбы (36x36) ровно на места старых квадратов
    screen.blit(ui.shelf_flasks["red"], (68, 74))
    screen.blit(ui.shelf_flasks["blue"], (138, 74))
    screen.blit(ui.shelf_flasks["yellow"], (208, 74))

    # 3. Вешаем выбранную картину на стену
    current_painting = ui.paintings.get(save["equipped_painting"], ui.wall_painting)
    screen.blit(current_painting, (130, 195))
    

    # Посетитель ровно на уровне стола (Y = 225)
    if customer.is_active:
        screen.blit(current_visitor, (500, 225))

    # Тарелка с печеньем на прилавке
    ui.draw_treats_plate(screen, save["treats_count"])

    # Котёл выбранного цвета
    cauldron_surf = ui.img_cauldron.copy()
    for item in settings.SHOP_ITEMS:
        if item["id"] == save["equipped_cauldron"] and item["color"]:
            cauldron_surf.fill(item["color"], special_flags=pygame.BLEND_RGBA_MULT)
    screen.blit(cauldron_surf, (240, 240))

    # 3. Перекрашиваем спрайт liquid.png в цвет текущего зелья и рисуем поверх котла
    colored_liquid = ui.img_liquid.copy()
    colored_liquid.fill(cauldron.color, special_flags=pygame.BLEND_RGBA_MULT)
    screen.blit(colored_liquid, (240, 240))

    # Готовим данные заказа для карточки клиента
    order_info = None
    if customer.is_active:
        order_info = {
            "name": customer.order_data["name"],
            "color": customer.order_data["color"],
            "time_left": customer.current_patience
        }

    ui.draw_hud(screen, score, cauldron.temperature, order_info)
    if paused:
        ui.draw_pause(screen)

    if book_open:
        ui.draw_recipe_book(screen, save["hard_mode"])

    # Экран окончания игры при перегреве
    if game_over:
        overlay = pygame.Surface((settings.WIDTH, settings.HEIGHT), pygame.SRCALPHA)
        overlay.fill((20, 0, 0, 200))
        screen.blit(overlay, (0, 0))

        title_txt = font_over_large.render("ПЕРЕГРЕВ! КОТЁЛ ВЗОРВАЛСЯ!", True, (255, 80, 80))
        score_txt = font_over_medium.render(f"Заработано монет: {score}", True, settings.WHITE)
        restart_txt = font_over_small.render("Нажмите ПРОБЕЛ или кликните мышью, чтобы начать заново", True, (220, 220, 220))

        screen.blit(title_txt, (settings.WIDTH // 2 - title_txt.get_width() // 2, 210))
        screen.blit(score_txt, (settings.WIDTH // 2 - score_txt.get_width() // 2, 270))
        screen.blit(restart_txt, (settings.WIDTH // 2 - restart_txt.get_width() // 2, 330))

    pygame.display.flip()

pygame.quit()
sys.exit()
