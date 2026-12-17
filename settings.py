# --- 1. НАСТРОЙКИ ОКНА ---
WIDTH = 800
HEIGHT = 600
FPS = 60
TITLE = "Алхимическая лавка"

# --- 2. ЦВЕТА (RGB) ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (70, 70, 70)

# Цвета ингредиентов (капель)
RED = (220, 50, 50)       # Красный ингредиент (например, огонь)
BLUE = (50, 120, 230)     # Синий ингредиент (вода)
YELLOW = (240, 210, 40)   # Желтый ингредиент (свет)
GREEN = (50, 190, 80)     # Зеленый ингредиент (природа)

# Цвета готовых зелий
PURPLE = (150, 50, 220)   # Красный + Синий
ORANGE = (255, 130, 20)   # Красный + Желтый
CYAN = (40, 210, 210)     # Синий + Зеленый
BROWN = (110, 70, 40)     # Цвет испорченного зелья (если ингредиенты не сочетаются)

# --- 3. НАСТРОЙКИ КОТЛА (Для Разработчика 2) ---
START_TEMP = 20           # Начальная температура в котле
MAX_TEMP = 100            # Температура перегрева (взрыва/порчи)
TEMP_STEP = 5             # На сколько градусов растет температура каждую секунду

# --- 4. НАСТРОЙКИ ПОКУПАТЕЛЕЙ (Для Разработчика 3) ---
CUSTOMER_WAIT_TIME = 30   # Сколько секунд покупатель ждет заказ

# --- 5. СЛОВАРЬ РЕЦЕПТОВ ---
# Ключи: отсортированный кортеж названий ингредиентов
# Значения: словарь с названием зелья и его цветом
RECIPES = {
    # 3 базовых цвета (без смешивания)
    ("red",): {
        "name": "Красное зелье",
        "color": RED
    },
    ("blue",): {
        "name": "Синее зелье",
        "color": BLUE
    },
    ("yellow",): {
        "name": "Жёлтое зелье",
        "color": YELLOW
    },
    # 4 цвета при смешивании
    ("blue", "red"): {
        "name": "Фиолетовое зелье",
        "color": PURPLE
    },
    ("red", "yellow"): {
        "name": "Оранжевое зелье",
        "color": ORANGE
    },
    ("blue", "yellow"): {
        "name": "Зелёное зелье",
        "color": GREEN
    },
    ("blue", "red", "yellow"): {
        "name": "Коричневое зелье",
        "color": BROWN
    }
}

# Каталог товаров магазина
SHOP_ITEMS = [
    # Картины на стену
    {"id": "painting_default", "name": "Картина: Базовая", "price": 0, "type": "painting", "file": "assets/pixel-art-64x64_8.png"},
    {"id": "painting_sp0", "name": "Картина: Эскиз №1", "price": 67, "type": "painting", "file": "assets/spritepaint.png"},
    {"id": "painting_sp1", "name": "Картина: Эскиз №2", "price": 300, "type": "painting", "file": "assets/spritepaint (1).png"},
    {"id": "painting_sp2", "name": "Картина: Эскиз №3", "price": 500, "type": "painting", "file": "assets/spritepaint (2).png"},
    {"id": "painting_sp3", "name": "Картина: Эскиз №4", "price": 5000, "type": "painting", "file": "assets/spritepaint (3).png"},
    {"id": "painting_sp4", "name": "Картина: Эскиз №5", "price": 10000, "type": "painting", "file": "assets/spritepaint (4).png"},
    {"id": "painting_squirrel", "name": "Картина: Белочка", "price": 15000, "type": "painting", "file": "assets/tsundere_squirrel.png"},
    {"id": "painting_photo", "name": "Картина: Особая", "price": 20000, "type": "painting", "file": "assets/IMG_bc9b0b91-4c36-4a19-b34c-3648c1673a91.jpg"},

    # Цвета котла
    {"id": "cauldron_default", "name": "Котёл: Чугунный", "price": 0, "type": "cauldron", "color": None},
    {"id": "cauldron_gold", "name": "Котёл: Золотой", "price": 7000, "type": "cauldron", "color": (255, 215, 70)},
    {"id": "cauldron_emerald", "name": "Котёл: Изумрудный", "price": 7100, "type": "cauldron", "color": (80, 230, 140)},
    {"id": "cauldron_ruby", "name": "Котёл: Рубиновый", "price": 7200, "type": "cauldron", "color": (245, 90, 110)},

    # Игровые улучшения и усложнения
    {"id": "treats", "name": "Печенье (+10 сек)", "price": 50, "type": "consumable"},
    {"id": "hard_mode", "name": "Сложные заказы (x2)", "price": 1000, "type": "upgrade"},

]

# Сложные рецепты (открываются при покупке усложнения)
HARD_RECIPES = {
    ("blue", "red", "red"): {"name": "Рубиновый эликсир", "color": (180, 20, 60)},
    ("blue", "blue", "yellow"): {"name": "Морской нектар", "color": (30, 180, 210)},
}
