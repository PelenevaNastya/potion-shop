import settings

class Cauldron:
    def __init__(self):
        # Список добавленных ингредиентов
        self.ingredients = []

        # Начальная температура котла
        self.temperature = settings.START_TEMP

        # Начальный цвет жидкости
        self.color = settings.GRAY

        # Название приготовленного зелья
        self.potion_name = None

        # Счётчик времени для нагревания
        self.elapsed_time = 0

        # Стартовый множитель скорости
        self.heat_multiplier = 1.0

    def add_ingredient(self, ingredient):
        # Добавляем ингредиент в список
        self.ingredients.append(ingredient)

        # Ищем рецепт сначала в обычных, а затем в сложных рецептах
        recipe_key = tuple(sorted(self.ingredients))
        recipe = settings.RECIPES.get(recipe_key) or settings.HARD_RECIPES.get(recipe_key)

        if recipe:
            self.potion_name = recipe["name"]
            self.color = recipe["color"]
        else:
            self.potion_name = "Коричневая смесь"
            self.color = settings.BROWN

    def update(self, dt=1):
        self.elapsed_time += dt

        while self.elapsed_time >= 1:
            self.temperature = min(
                self.temperature + settings.TEMP_STEP * self.heat_multiplier,
                settings.MAX_TEMP
            )
            self.elapsed_time -= 1
    def cool(self, amount=20):
        """Остужает котёл при нажатии на кнопку."""
        self.temperature = max(settings.START_TEMP, self.temperature - amount)

    def clear(self):
        """Очищает котёл после выдачи или выброса зелья."""
        self.ingredients = []
        self.potion_name = None
        self.color = settings.GRAY
        self.temperature = settings.START_TEMP
        self.elapsed_time = 0
        
    def increase_difficulty(self, step=0.15, max_mult=2.5):
     """Ускоряет нагрев котла после каждого выполненного заказа до предела."""
     self.heat_multiplier = min(max_mult, self.heat_multiplier + step)

    def reset_ingredients(self, cool_amount=15):
     """Очищает ингредиенты после сдачи заказа и слегка остужает котёл."""
     self.ingredients = []
     self.potion_name = None
     self.color = settings.GRAY
     self.elapsed_time = 0
     self.temperature = max(settings.START_TEMP, self.temperature - cool_amount)
        
    def reset_ingredients(self, cool_amount=15):
        """Очищает только ингредиенты после выдачи зелья и слегка остужает котёл."""
        self.ingredients = []
        self.potion_name = None
        self.color = settings.GRAY
        self.elapsed_time = 0
        self.temperature = max(settings.START_TEMP, self.temperature - cool_amount)

